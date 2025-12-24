"""
Package Management API Routes
Handles Python package installation, uninstallation, and listing via pip
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import subprocess
import sys

router = APIRouter()

# ============================================
# REQUEST MODELS
# ============================================
class PackageRequest(BaseModel):
    package: str

# ============================================
# PACKAGE MANAGER ENDPOINTS
# ============================================
@router.post('/api/install-package')
async def install_package(request: PackageRequest):
    """Install a Python package using pip"""
    try:
        package = request.package.strip()
        
        if not package:
            raise HTTPException(status_code=400, detail="Package name is required")
        
        # Validate package name (basic security check)
        if any(char in package for char in [';', '&', '|', '`', '$', '(', ')', '<', '>']):
            raise HTTPException(status_code=400, detail="Invalid package name")
        
        # Run pip install
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'install', package],
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout
        )
        
        if result.returncode == 0:
            # Try to extract version
            version_result = subprocess.run(
                [sys.executable, '-m', 'pip', 'show', package.split('==')[0]],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            version = 'unknown'
            if version_result.returncode == 0:
                for line in version_result.stdout.split('\n'):
                    if line.startswith('Version:'):
                        version = line.split(':', 1)[1].strip()
                        break
            
            return {
                'success': True,
                'output': result.stdout,
                'package': package,
                'version': version
            }
        else:
            return {
                'success': False,
                'error': result.stderr or result.stdout,
                'package': package
            }
            
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=408, detail="Installation timed out")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Installation failed: {str(e)}")


@router.get('/api/list-packages')
async def list_packages():
    """List all installed Python packages"""
    try:
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'list'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            return {
                'success': True,
                'output': result.stdout
            }
        else:
            return {
                'success': False,
                'error': result.stderr
            }
            
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=408, detail="List command timed out")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list packages: {str(e)}")


@router.post('/api/uninstall-package')
async def uninstall_package(request: PackageRequest):
    """Uninstall a Python package using pip"""
    try:
        package = request.package.strip()
        
        if not package:
            raise HTTPException(status_code=400, detail="Package name is required")
        
        # Validate package name
        if any(char in package for char in [';', '&', '|', '`', '$', '(', ')', '<', '>']):
            raise HTTPException(status_code=400, detail="Invalid package name")
        
        # Run pip uninstall with -y flag to skip confirmation
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'uninstall', '-y', package],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            return {
                'success': True,
                'output': result.stdout,
                'package': package
            }
        else:
            return {
                'success': False,
                'error': result.stderr or result.stdout,
                'package': package
            }
            
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=408, detail="Uninstall timed out")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Uninstall failed: {str(e)}")


@router.get('/api/package-info/{package_name}')
async def get_package_info(package_name: str):
    """Get detailed information about an installed package"""
    try:
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'show', package_name],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            # Parse pip show output
            info = {}
            for line in result.stdout.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    info[key.strip()] = value.strip()
            
            return {
                'success': True,
                'info': info,
                'raw_output': result.stdout
            }
        else:
            return {
                'success': False,
                'error': f"Package '{package_name}' not found"
            }
            
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=408, detail="Info command timed out")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get package info: {str(e)}")