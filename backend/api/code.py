# backend/api/code.py (Updated with Docker support)
"""
Code Execution API with Docker support
Secure, isolated, and scalable for autonomous agents
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Dict
import structlog

from services.code.docker import docker_executor

logger = structlog.get_logger()
router = APIRouter()

# ============================================
# REQUEST MODELS
# ============================================
class ExecuteRequest(BaseModel):
    code: str
    timeout: Optional[int] = 300
    requirements: Optional[List[str]] = None
    use_docker: Optional[bool] = True  # Default to Docker

class ExecuteProjectRequest(BaseModel):
    files: Dict[str, str]  # filename: content
    main_file: str
    timeout: Optional[int] = 60
    requirements: Optional[List[str]] = None

class ExecuteGUIRequest(BaseModel):
    code: str
    timeout: Optional[int] = 300
    requirements: Optional[List[str]] = None

# ============================================
# EXECUTE CODE (Simple)
# ============================================
@router.post("/api/execute-direct")
async def execute_code(request: ExecuteRequest):
    """
    Execute Python code in isolated Docker container
    Automatically detects GUI apps and handles them appropriately
    """
    try:
        code = request.code.strip()
        
        if not code:
            return {
                "success": False,
                "error": "No code provided",
                "output": ""
            }
        
        # Check if Docker is requested and available
        if request.use_docker:
            if not docker_executor.is_available():
                return {
                    "success": False,
                    "error": "Docker is not available. Please start Docker Desktop.",
                    "output": "",
                    "suggestion": "Install Docker Desktop and start it, or set use_docker=false"
                }
            
            # Detect if it's a GUI application
            is_gui = any(keyword in code.lower() for keyword in [
                'pygame', 'tkinter', 'turtle', 'matplotlib.pyplot.show'
            ])
            
            if is_gui:
                logger.info("gui_app_detected", using_virtual_display=True)
                result = docker_executor.execute_gui_app(
                    code=code,
                    timeout=request.timeout,
                    requirements=request.requirements
                )
            else:
                # Regular code execution
                result = docker_executor.execute_python(
                    code=code,
                    timeout=request.timeout,
                    requirements=request.requirements
                )
            
            logger.info(
                "docker_execution_completed",
                success=result.get("success"),
                execution_time=result.get("execution_time")
            )
            
            return result
        
        else:
            # Fallback to local execution (NOT RECOMMENDED for production)
            logger.warning("local_execution_used", message="Docker disabled, using local execution")
            
            import subprocess
            import sys
            
            try:
                result = subprocess.run(
                    [sys.executable, "-c", code],
                    capture_output=True,
                    text=True,
                    timeout=request.timeout
                )
                
                return {
                    "success": result.returncode == 0,
                    "output": result.stdout,
                    "error": result.stderr
                }
            except subprocess.TimeoutExpired:
                return {
                    "success": False,
                    "output": "",
                    "error": f"Execution timed out after {request.timeout} seconds"
                }
            except Exception as e:
                return {
                    "success": False,
                    "output": "",
                    "error": str(e)
                }
    
    except Exception as e:
        logger.error("execution_failed", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))

# ============================================
# EXECUTE MULTI-FILE PROJECT
# ============================================
@router.post("/api/execute-project")
async def execute_project(request: ExecuteProjectRequest):
    """
    Execute multi-file Python project
    Perfect for agent-generated complex projects
    """
    try:
        if not docker_executor.is_available():
            return {
                "success": False,
                "error": "Docker is not available",
                "output": ""
            }
        
        result = docker_executor.execute_multi_file_project(
            files=request.files,
            main_file=request.main_file,
            timeout=request.timeout,
            requirements=request.requirements
        )
        
        logger.info(
            "project_execution_completed",
            success=result.get("success"),
            files_count=len(request.files),
            main_file=request.main_file
        )
        
        return result
    
    except Exception as e:
        logger.error("project_execution_failed", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))

# ============================================
# EXECUTE GUI APPLICATION
# ============================================
@router.post("/api/execute-gui")
async def execute_gui(request: ExecuteGUIRequest):
    """
    Execute GUI application (Pygame, Tkinter, etc.)
    Runs in virtual display (xvfb)
    """
    try:
        if not docker_executor.is_available():
            return {
                "success": False,
                "error": "Docker is not available",
                "output": ""
            }
        
        result = docker_executor.execute_gui_app(
            code=request.code,
            timeout=request.timeout,
            requirements=request.requirements
        )
        
        logger.info(
            "gui_execution_completed",
            success=result.get("success")
        )
        
        return result
    
    except Exception as e:
        logger.error("gui_execution_failed", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))

# ============================================
# DOCKER STATUS & MANAGEMENT
# ============================================
@router.get("/api/docker/status")
async def docker_status():
    """Check if Docker is available"""
    available = docker_executor.is_available()
    
    if available:
        containers = docker_executor.list_running_containers()
        return {
            "available": True,
            "message": "Docker is ready",
            "running_containers": len(containers),
            "containers": containers
        }
    else:
        return {
            "available": False,
            "message": "Docker is not available. Please start Docker Desktop.",
            "running_containers": 0
        }

@router.get("/api/docker/containers")
async def list_containers():
    """List all running code execution containers"""
    if not docker_executor.is_available():
        return {
            "success": False,
            "error": "Docker is not available",
            "containers": []
        }
    
    containers = docker_executor.list_running_containers()
    return {
        "success": True,
        "containers": containers,
        "count": len(containers)
    }

@router.post("/api/docker/stop/{container_id}")
async def stop_container(container_id: str):
    """Stop a running container"""
    if not docker_executor.is_available():
        return {
            "success": False,
            "error": "Docker is not available"
        }
    
    success = docker_executor.stop_container(container_id)
    
    if success:
        return {
            "success": True,
            "message": f"Container {container_id} stopped"
        }
    else:
        return {
            "success": False,
            "error": f"Failed to stop container {container_id}"
        }

# ============================================
# INSTALL PACKAGE (Still supported)
# ============================================
@router.post("/api/install-package")
async def install_package(request: dict):
    """
    Install Python package
    Note: With Docker, packages are installed per-execution
    This endpoint is for local environment only
    """
    package = request.get("package", "").strip()
    
    if not package:
        return {
            "success": False,
            "error": "No package name provided",
            "output": ""
        }
    
    try:
        import subprocess
        import sys
        
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", package],
            capture_output=True,
            text=True,
            timeout=120
        )
        
        if result.returncode == 0:
            return {
                "success": True,
                "output": result.stdout,
                "message": f"Successfully installed {package}"
            }
        else:
            return {
                "success": False,
                "error": result.stderr,
                "output": result.stdout
            }
    
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "output": ""
        }

@router.get("/api/list-packages")
async def list_packages():
    """List installed packages in local environment"""
    try:
        import subprocess
        import sys
        
        result = subprocess.run(
            [sys.executable, "-m", "pip", "list"],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return {
            "success": True,
            "output": result.stdout
        }
    
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "output": ""
        }