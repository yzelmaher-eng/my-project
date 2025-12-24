#!/usr/bin/env python3
"""
Automatic Import Fixer for JARVIS AI Backend
This script automatically updates all imports after reorganization
"""

import os
import re
from pathlib import Path

# Define import mappings
IMPORT_MAPPINGS = {
    # API imports
    r'from api_agents import': 'from api.agents import',
    r'from api_chat import': 'from api.chat import',
    r'from api_code import': 'from api.code import',
    r'from api_memory import': 'from api.memory import',
    r'from api_packages import': 'from api.packages import',
    r'from api_rag import': 'from api.rag import',
    r'from api_system import': 'from api.system import',
    r'from api_tts import': 'from api.tts import',
    
    # Service imports (when imported from root)
    r'^from agent_manager import': 'from services.agent_manager import',
    r'^from memory_manager import': 'from services.memory_manager import',
    r'^from rag_engine import': 'from services.rag_engine import',
    r'^from tts_manager import': 'from services.tts_manager import',
    r'^from code_executor import': 'from services.code_executor import',
    
    # Import statements
    r'^import agent_manager': 'import services.agent_manager',
    r'^import memory_manager': 'import services.memory_manager',
    r'^import rag_engine': 'import services.rag_engine',
    r'^import tts_manager': 'import services.tts_manager',
    r'^import code_executor': 'import services.code_executor',
}

def fix_imports_in_file(file_path):
    """Fix imports in a single file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        lines = content.split('\n')
        fixed_lines = []
        changes_made = False
        
        for line in lines:
            fixed_line = line
            
            # Apply each import mapping
            for old_pattern, new_pattern in IMPORT_MAPPINGS.items():
                if re.search(old_pattern, fixed_line):
                    fixed_line = re.sub(old_pattern, new_pattern, fixed_line)
                    if fixed_line != line:
                        changes_made = True
                        print(f"   🔧 {file_path.name}")
                        print(f"      - {line.strip()}")
                        print(f"      + {fixed_line.strip()}")
            
            fixed_lines.append(fixed_line)
        
        if changes_made:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(fixed_lines))
            return True
        
        return False
        
    except Exception as e:
        print(f"   ❌ Error processing {file_path}: {e}")
        return False

def fix_imports_in_directory(directory):
    """Fix imports in all Python files in a directory"""
    directory = Path(directory)
    python_files = list(directory.rglob('*.py'))
    
    # Exclude __pycache__ and .venv directories
    python_files = [
        f for f in python_files 
        if '__pycache__' not in str(f) and '.venv' not in str(f)
    ]
    
    print(f"\n📁 Scanning {directory}")
    print(f"   Found {len(python_files)} Python files")
    
    fixed_count = 0
    
    for file_path in python_files:
        if fix_imports_in_file(file_path):
            fixed_count += 1
    
    return fixed_count

def main():
    """Main function"""
    print("=" * 70)
    print("🔧 JARVIS AI - Automatic Import Fixer")
    print("=" * 70)
    
    # Get backend directory
    backend_path = Path(__file__).parent / 'backend'
    
    if not backend_path.exists():
        # Try current directory
        backend_path = Path('backend')
        
    if not backend_path.exists():
        print("\n❌ Error: backend/ directory not found")
        print("   Please run this script from your project root")
        return
    
    print(f"\n📂 Backend directory: {backend_path.absolute()}")
    
    # Ask for confirmation
    response = input("\n⚠️  This will automatically fix imports. Continue? (yes/no): ")
    if response.lower() not in ['yes', 'y']:
        print("❌ Operation cancelled")
        return
    
    print("\n🔍 Fixing imports...")
    
    # Fix imports in all subdirectories
    total_fixed = 0
    
    directories = [
        backend_path,  # Root backend files (main.py, config.py)
        backend_path / 'api',
        backend_path / 'services',
        backend_path / 'models',
        backend_path / 'utils',
        backend_path / 'tests',
        backend_path / 'scripts',
    ]
    
    for directory in directories:
        if directory.exists():
            fixed = fix_imports_in_directory(directory)
            total_fixed += fixed
    
    print("\n" + "=" * 70)
    print(f"✅ Import fixing complete!")
    print("=" * 70)
    print(f"\n📊 Statistics:")
    print(f"   Files updated: {total_fixed}")
    
    if total_fixed > 0:
        print("\n📋 Next steps:")
        print("   1. Review the changes above")
        print("   2. Test your application: python backend/main.py")
        print("   3. Check for any remaining import errors")
    else:
        print("\n✅ No import changes needed - all imports are already correct!")

if __name__ == '__main__':
    main()