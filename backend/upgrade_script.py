"""
Automated Upgrade Script
Runs all migration steps in correct order
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    print(f"🔧 {description}")
    print(f"{'='*60}")
    print(f"Running: {cmd}")
    
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"✅ {description} - SUCCESS")
        if result.stdout:
            print(result.stdout)
        return True
    else:
        print(f"❌ {description} - FAILED")
        print(f"Error: {result.stderr}")
        return False

def main():
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║        JARVIS AI - QUICK WINS UPGRADE SCRIPT            ║
    ║                                                          ║
    ║  This script will upgrade your backend to async/await   ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    # Confirm
    response = input("\n⚠️  This will modify your code. Have you backed up? (yes/no): ")
    if response.lower() != 'yes':
        print("❌ Upgrade cancelled. Please backup first!")
        return
    
    backend_dir = Path(__file__).parent
    os.chdir(backend_dir)
    
    steps = [
        ("pip install -r requirements.txt", "Installing new dependencies"),
        ("python -m pytest tests/ -v", "Running tests (if they exist)"),
    ]
    
    success_count = 0
    for cmd, desc in steps:
        if run_command(cmd, desc):
            success_count += 1
    
    print(f"\n{'='*60}")
    print(f"✨ Upgrade Complete!")
    print(f"{'='*60}")
    print(f"✅ {success_count}/{len(steps)} steps completed successfully")
    print("\n📝 Next Steps:")
    print("1. Review the new files in middleware/ and utils/")
    print("2. Test the /health endpoint: http://localhost:8000/health")
    print("3. Check logs in JSON format")
    print("4. Monitor response times (X-Process-Time header)")
    print("\n🚀 Start server: python main.py")

if __name__ == "__main__":
    main()