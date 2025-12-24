"""
Docker-based code execution service
Secure, isolated, and scalable for autonomous agents
Enhanced with custom image support and smart package handling
"""

import docker
import tempfile
import os
from pathlib import Path
import structlog
from typing import Dict, Optional, List
import time

logger = structlog.get_logger()

class DockerExecutor:
    # Image configuration
    CUSTOM_IMAGE = "jarvis-python:latest"  # Our pre-built image
    FALLBACK_IMAGE = "python:3.11-slim"    # If custom not available
    
    def __init__(self):
        """Initialize Docker client"""
        try:
            self.client = docker.from_env()
            logger.info("docker_client_initialized")
        except Exception as e:
            logger.error("docker_client_failed", error=str(e))
            self.client = None
    
    def is_available(self) -> bool:
        """Check if Docker is available"""
        if not self.client:
            return False
        try:
            self.client.ping()
            return True
        except:
            return False
    
    def get_execution_image(self) -> str:
        """Get the best available image for execution"""
        try:
            # Check if our custom image exists
            self.client.images.get(self.CUSTOM_IMAGE)
            logger.info("using_custom_image", image=self.CUSTOM_IMAGE)
            return self.CUSTOM_IMAGE
        except:
            # Fall back to base Python image
            logger.info("using_fallback_image", image=self.FALLBACK_IMAGE)
            return self.FALLBACK_IMAGE
    
    def _get_preinstalled_packages(self) -> set:
        """List of packages in our custom image"""
        return {
            'pygame', 'numpy', 'pandas', 'requests', 'beautifulsoup4',
            'pillow', 'matplotlib', 'selenium', 'flask', 'fastapi',
            'opencv-python-headless', 'scikit-learn', 'tensorflow',
            'torch', 'transformers', 'bs4', 'cv2', 'sklearn'
        }
    
    def execute_python(
        self,
        code: str,
        timeout: int = 300,  # Increased to 5 minutes for complex code
        requirements: Optional[List[str]] = None,
        max_memory: str = "512m",
        cpu_quota: int = 50000  # 50% of one CPU
    ) -> Dict:
        """
        Execute Python code in isolated Docker container with smart package handling
        
        Args:
            code: Python code to execute
            timeout: Max execution time in seconds
            requirements: List of pip packages to install
            max_memory: Memory limit (e.g., "512m", "1g")
            cpu_quota: CPU quota (100000 = 1 CPU)
        
        Returns:
            Dict with success, output, error, execution_time
        """
        if not self.is_available():
            return {
                "success": False,
                "error": "Docker is not available. Please start Docker Desktop.",
                "output": ""
            }
        
        start_time = time.time()
        container = None
        
        try:
            # Create temporary directory for code
            with tempfile.TemporaryDirectory() as temp_dir:
                # Write code to file
                code_file = Path(temp_dir) / "script.py"
                code_file.write_text(code)
                
                # Get best image (custom with pre-installed packages or base)
                image = self.get_execution_image()
                
                # Check if additional packages needed
                if requirements:
                    # Filter out already installed packages
                    installed_packages = self._get_preinstalled_packages()
                    new_packages = [
                        pkg for pkg in requirements 
                        if pkg.split('==')[0].split('>=')[0].split('<=')[0].lower() 
                        not in installed_packages
                    ]
                    
                    if new_packages:
                        logger.info(
                            "installing_additional_packages",
                            count=len(new_packages),
                            packages=new_packages
                        )
                        req_file = Path(temp_dir) / "requirements.txt"
                        req_file.write_text("\n".join(new_packages))
                        
                        command = [
                            "sh", "-c",
                            "pip install --quiet -r /app/requirements.txt && python /app/script.py"
                        ]
                    else:
                        logger.info("all_packages_preinstalled")
                        command = ["python", "/app/script.py"]
                else:
                    command = ["python", "/app/script.py"]
                
                # Run container with resource limits
                container = self.client.containers.run(
                    image=image,
                    command=command,
                    volumes={temp_dir: {'bind': '/app', 'mode': 'ro'}},
                    working_dir="/app",
                    detach=True,
                    mem_limit=max_memory,
                    cpu_quota=cpu_quota,
                    network_disabled=False,  # Allow network for pip installs
                    remove=False,  # We'll remove manually after getting logs
                    environment={
                        'SDL_VIDEODRIVER': 'dummy',  # Run pygame headless
                        'SDL_AUDIODRIVER': 'dummy',  # No audio
                        'DISPLAY': ':99'  # Dummy display
                    }
                )
                
                logger.info(
                    "container_started",
                    container_id=container.short_id,
                    image=image,
                    timeout=timeout
                )
                
                # Wait with better timeout handling
                try:
                    result = container.wait(timeout=timeout)
                    exit_code = result.get('StatusCode', -1)
                except Exception as wait_error:
                    # If wait times out, try to get logs anyway
                    logger.warning("container_wait_timeout", error=str(wait_error))
                    try:
                        logs = container.logs(stdout=True, stderr=True, tail=100).decode('utf-8')
                        return {
                            "success": False,
                            "output": logs,
                            "error": f"Container execution timed out after {timeout}s, but here's what we got:\n{logs}",
                            "execution_time": time.time() - start_time
                        }
                    except:
                        return {
                            "success": False,
                            "output": "",
                            "error": f"Container timed out after {timeout}s",
                            "execution_time": time.time() - start_time
                        }

                # Get logs (stdout + stderr)
                logs = container.logs(stdout=True, stderr=True).decode('utf-8')
                
                execution_time = time.time() - start_time
                success = exit_code == 0
                
                logger.info(
                    "container_finished",
                    container_id=container.short_id,
                    exit_code=exit_code,
                    execution_time=f"{execution_time:.2f}s"
                )
                
                return {
                    "success": success,
                    "output": logs if success else "",
                    "error": logs if not success else "",
                    "exit_code": exit_code,
                    "execution_time": execution_time,
                    "container_id": container.short_id
                }
        
        except docker.errors.ContainerError as e:
            execution_time = time.time() - start_time
            return {
                "success": False,
                "output": "",
                "error": str(e),
                "execution_time": execution_time
            }
        
        except docker.errors.APIError as e:
            return {
                "success": False,
                "output": "",
                "error": f"Docker API error: {str(e)}"
            }
        
        except Exception as e:
            execution_time = time.time() - start_time
            error_msg = str(e)
            
            if "timeout" in error_msg.lower():
                error_msg = f"Execution timed out after {timeout} seconds"
            
            logger.error(
                "container_execution_failed",
                error=error_msg,
                execution_time=f"{execution_time:.2f}s"
            )
            
            return {
                "success": False,
                "output": "",
                "error": error_msg,
                "execution_time": execution_time
            }
        
        finally:
            if container:
                try:
                    container.remove(force=True)
                    logger.debug("container_removed", container_id=container.short_id)
                except:
                    pass
    
    def execute_gui_app(
        self,
        code: str,
        timeout: int = 60,  # Reduced from 300
        requirements: Optional[List[str]] = None
    ) -> Dict:
        """
        Execute GUI applications - Simplified version
        Just runs the code and captures output
        """
        if not self.is_available():
            return {
                "success": False,
                "error": "Docker is not available.",
                "output": ""
            }
        
        return self.execute_python(
            code=code,
            timeout=timeout,
            requirements=requirements or ["pygame"]
        )
    
    def execute_multi_file_project(
        self,
        files: Dict[str, str],  # filename: content
        main_file: str,
        timeout: int = 60,
        requirements: Optional[List[str]] = None
    ) -> Dict:
        """
        Execute multi-file Python projects with smart package handling
        
        Args:
            files: Dictionary of filename to content
            main_file: Entry point script name
            timeout: Max execution time
            requirements: Additional packages needed
        
        Returns:
            Execution result dictionary
        """
        if not self.is_available():
            return {
                "success": False,
                "error": "Docker is not available.",
                "output": ""
            }
        
        start_time = time.time()
        container = None
        
        try:
            with tempfile.TemporaryDirectory() as temp_dir:
                # Write all project files
                for filename, content in files.items():
                    file_path = Path(temp_dir) / filename
                    file_path.parent.mkdir(parents=True, exist_ok=True)
                    file_path.write_text(content)
                
                # Get best image
                image = self.get_execution_image()
                
                # Handle requirements with smart filtering
                if requirements:
                    installed_packages = self._get_preinstalled_packages()
                    new_packages = [
                        pkg for pkg in requirements 
                        if pkg.split('==')[0].split('>=')[0].split('<=')[0].lower() 
                        not in installed_packages
                    ]
                    
                    if new_packages:
                        req_file = Path(temp_dir) / "requirements.txt"
                        req_file.write_text("\n".join(new_packages))
                        command = [
                            "sh", "-c",
                            f"pip install --quiet -r /app/requirements.txt && python /app/{main_file}"
                        ]
                    else:
                        command = ["python", f"/app/{main_file}"]
                else:
                    command = ["python", f"/app/{main_file}"]
                
                container = self.client.containers.run(
                    image=image,
                    command=command,
                    volumes={temp_dir: {'bind': '/app', 'mode': 'ro'}},
                    working_dir="/app",
                    detach=True,
                    mem_limit="1g",
                    remove=False,
                    environment={
                        'SDL_VIDEODRIVER': 'dummy',  # Run pygame headless
                        'SDL_AUDIODRIVER': 'dummy',  # No audio
                        'DISPLAY': ':99'  # Dummy display
                    }
                )
                
                logger.info(
                    "project_execution_started",
                    container_id=container.short_id,
                    files_count=len(files),
                    main_file=main_file,
                    image=image
                )
                
                try:
                    result = container.wait(timeout=timeout)
                    exit_code = result.get('StatusCode', -1)
                except Exception as wait_error:
                    logger.warning("project_execution_timeout", error=str(wait_error))
                    try:
                        logs = container.logs(stdout=True, stderr=True, tail=100).decode('utf-8')
                        return {
                            "success": False,
                            "output": logs,
                            "error": f"Project timed out after {timeout}s",
                            "execution_time": time.time() - start_time,
                            "files_executed": len(files)
                        }
                    except:
                        return {
                            "success": False,
                            "output": "",
                            "error": f"Project timed out after {timeout}s",
                            "execution_time": time.time() - start_time,
                            "files_executed": len(files)
                        }
                
                logs = container.logs(stdout=True, stderr=True).decode('utf-8')
                execution_time = time.time() - start_time
                success = exit_code == 0
                
                return {
                    "success": success,
                    "output": logs if success else "",
                    "error": logs if not success else "",
                    "exit_code": exit_code,
                    "execution_time": execution_time,
                    "files_executed": len(files)
                }
        
        except Exception as e:
            execution_time = time.time() - start_time
            return {
                "success": False,
                "error": str(e),
                "output": "",
                "execution_time": execution_time
            }
        
        finally:
            if container:
                try:
                    container.remove(force=True)
                except:
                    pass
    
    def list_running_containers(self) -> List[Dict]:
        """List all running Python execution containers"""
        if not self.is_available():
            return []
        
        try:
            containers = self.client.containers.list(
                filters={"ancestor": [self.CUSTOM_IMAGE, self.FALLBACK_IMAGE]}
            )
            return [
                {
                    "id": c.short_id,
                    "name": c.name,
                    "status": c.status,
                    "created": c.attrs['Created'],
                    "image": c.image.tags[0] if c.image.tags else "unknown"
                }
                for c in containers
            ]
        except:
            return []
    
    def stop_container(self, container_id: str) -> bool:
        """Stop and remove a specific container"""
        try:
            container = self.client.containers.get(container_id)
            container.stop(timeout=5)
            container.remove()
            logger.info("container_stopped", container_id=container_id)
            return True
        except Exception as e:
            logger.error("container_stop_failed", container_id=container_id, error=str(e))
            return False
    
    def build_custom_image(self, dockerfile_path: str = None) -> Dict:
        """
        Build the custom Docker image with pre-installed packages
        
        Args:
            dockerfile_path: Path to Dockerfile (optional)
        
        Returns:
            Dict with success status and details
        """
        if not self.is_available():
            return {
                "success": False,
                "error": "Docker is not available."
            }
        
        try:
            logger.info("building_custom_image", image=self.CUSTOM_IMAGE)
            
            if dockerfile_path:
                # Build from provided Dockerfile
                image, build_logs = self.client.images.build(
                    path=dockerfile_path,
                    tag=self.CUSTOM_IMAGE,
                    rm=True
                )
            else:
                # Create default Dockerfile
                dockerfile_content = """
FROM python:3.11-slim

# Install common packages
RUN pip install --no-cache-dir \
    pygame \
    numpy \
    pandas \
    requests \
    beautifulsoup4 \
    pillow \
    matplotlib \
    selenium \
    flask \
    fastapi \
    opencv-python-headless \
    scikit-learn

# Set working directory
WORKDIR /app
"""
                with tempfile.TemporaryDirectory() as temp_dir:
                    dockerfile_path = Path(temp_dir) / "Dockerfile"
                    dockerfile_path.write_text(dockerfile_content)
                    
                    image, build_logs = self.client.images.build(
                        path=temp_dir,
                        tag=self.CUSTOM_IMAGE,
                        rm=True
                    )
            
            logger.info("custom_image_built", image=self.CUSTOM_IMAGE)
            return {
                "success": True,
                "image": self.CUSTOM_IMAGE,
                "message": "Custom image built successfully"
            }
        
        except Exception as e:
            logger.error("custom_image_build_failed", error=str(e))
            return {
                "success": False,
                "error": str(e)
            }


# Singleton instance
docker_executor = DockerExecutor()