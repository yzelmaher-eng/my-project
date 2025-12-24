"""
Enhanced CLP Tool - Auto-Generate Identity Cards for Each File
Version 2.0 - Fixed dependency detection and reverse relationships

Usage:
    python identity_card_generator.py /path/to/project
    python identity_card_generator.py /path/to/project --output id_cards.yaml
"""

import ast
import os
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set
import json
import argparse


class IdentityCardGenerator:
    """Auto-generates identity cards for each file in a project"""
    
    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        self.file_graph = {}
        self.identity_cards = {}
        self.all_python_files = set()  # Track all Python files in project
        
    def analyze_project(self) -> Dict:
        """Main entry point - analyzes entire project"""
        print(f"🔍 Analyzing project: {self.project_path}")
        
        # Step 1: Scan all files and build file list
        python_files = list(self.project_path.rglob("*.py"))
        js_files = list(self.project_path.rglob("*.js")) + list(self.project_path.rglob("*.jsx"))
        
        # Store all python module names for dependency matching
        for py_file in python_files:
            rel_path = py_file.relative_to(self.project_path)
            module_name = str(rel_path).replace('/', '.').replace('\\', '.').replace('.py', '')
            self.all_python_files.add(module_name)
            self.all_python_files.add(py_file.stem)  # Just filename without .py
        
        print(f"📁 Found {len(python_files)} Python files, {len(js_files)} JavaScript files")
        
        # Step 2: Analyze each file
        for py_file in python_files:
            self._analyze_python_file(py_file)
            
        for js_file in js_files:
            self._analyze_javascript_file(js_file)
        
        # Step 3: Build reverse dependencies (used_by)
        self._build_reverse_dependencies()
        
        # Step 4: Calculate criticality scores
        self._calculate_criticality()
        
        return self.identity_cards
    
    def _analyze_python_file(self, file_path: Path):
        """Analyze a Python file and generate its identity card"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            tree = ast.parse(content)
            relative_path = file_path.relative_to(self.project_path)
            
            card = {
                'script_id': str(relative_path),
                'language': 'python',
                'absolute_path': str(file_path),
                'category': self._infer_category(file_path, content),
                'primary_responsibility': self._infer_responsibility(file_path, tree, content),
                'depends_on': self._extract_dependencies(tree, content, file_path),
                'used_by': [],  # Will be filled later
                'functions': self._extract_functions(tree),
                'classes': self._extract_classes(tree),
                'complexity': self._calculate_complexity(content, tree),
                'known_issues': self._extract_known_issues(content),
                'common_errors': self._extract_error_patterns(tree, content),
                'last_modified': datetime.fromtimestamp(file_path.stat().st_mtime).strftime('%Y-%m-%d'),
                'lines_of_code': len([l for l in content.splitlines() if l.strip()]),
                'tags': self._generate_tags(file_path, tree, content),
                'critical': False  # Will be calculated later
            }
            
            self.identity_cards[str(relative_path)] = card
            
        except Exception as e:
            print(f"⚠️  Error analyzing {file_path}: {e}")
    
    def _analyze_javascript_file(self, file_path: Path):
        """Analyze a JavaScript file (simpler - no full AST)"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            relative_path = file_path.relative_to(self.project_path)
            
            card = {
                'script_id': str(relative_path),
                'language': 'javascript',
                'absolute_path': str(file_path),
                'category': self._infer_category(file_path, content),
                'primary_responsibility': self._infer_responsibility_js(file_path, content),
                'depends_on': self._extract_dependencies_js(content),
                'used_by': [],
                'functions': self._extract_functions_js(content),
                'complexity': self._calculate_complexity_js(content),
                'known_issues': self._extract_known_issues(content),
                'common_errors': self._extract_error_patterns_js(content),
                'last_modified': datetime.fromtimestamp(file_path.stat().st_mtime).strftime('%Y-%m-%d'),
                'lines_of_code': len([l for l in content.splitlines() if l.strip()]),
                'tags': self._generate_tags_js(file_path, content),
                'critical': False
            }
            
            self.identity_cards[str(relative_path)] = card
            
        except Exception as e:
            print(f"⚠️  Error analyzing {file_path}: {e}")
    
    def _infer_category(self, file_path: Path, content: str) -> str:
        """Infer file category from name and content"""
        name = file_path.stem.lower()
        
        if 'test' in name:
            return 'testing'
        elif 'main' in name or '__main__' in content:
            return 'entry_point'
        elif any(x in name for x in ['api', 'route', 'endpoint']):
            return 'api'
        elif any(x in name for x in ['db', 'database', 'model']):
            return 'data_management'
        elif any(x in name for x in ['util', 'helper', 'tool']):
            return 'utility'
        elif any(x in name for x in ['config', 'setting']):
            return 'configuration'
        elif 'executor' in name or 'runner' in name:
            return 'execution'
        elif any(x in name for x in ['manager', 'handler']):
            return 'resource_management'
        elif any(x in name for x in ['engine', 'processor']):
            return 'core_engine'
        else:
            return 'core'
    
    def _infer_responsibility(self, file_path: Path, tree: ast.AST, content: str) -> str:
        """Infer primary responsibility from file name and code"""
        name = file_path.stem.lower()
        
        # Extract module docstring (first string in file)
        docstring = ast.get_docstring(tree)
        if docstring:
            # Take first meaningful line
            lines = [l.strip() for l in docstring.split('\n') if l.strip()]
            if lines:
                first_line = lines[0]
                if len(first_line) < 120:
                    return first_line
        
        # Infer from name with better descriptions
        responsibility_map = {
            'executor': 'Execute and run code safely in isolated environment',
            'memory': 'Manage and persist user information and conversation history',
            'rag': 'Semantic search and context retrieval from past conversations',
            'tts': 'Text-to-speech generation and audio management',
            'auth': 'Handle user authentication and authorization',
            'api': 'API endpoint routing and request handling',
            'main': 'Application entry point and service orchestration',
            'database': 'Database connection and query management',
            'config': 'Configuration loading and management',
        }
        
        for keyword, description in responsibility_map.items():
            if keyword in name:
                return description
        
        # Look at main class if exists
        classes = [node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
        if classes:
            return f"Provides {classes[0]} functionality"
        
        # Look at function names
        functions = [node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
        if functions:
            main_funcs = [f for f in functions if not f.startswith('_')][:3]
            if main_funcs:
                return f"Provides {', '.join(main_funcs)} functionality"
        
        return 'General utility module'
    
    def _extract_dependencies(self, tree: ast.AST, content: str, file_path: Path) -> List[str]:
        """Extract ALL imports/dependencies including internal project files"""
        deps = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    deps.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    deps.append(node.module)
        
        # Filter and categorize dependencies
        filtered_deps = []
        
        for dep in deps:
            # Check if it's an internal project file
            dep_base = dep.split('.')[0]
            
            # Is it a project file?
            if dep_base in self.all_python_files or dep in self.all_python_files:
                # Add .py extension for internal files
                if not dep.endswith('.py'):
                    filtered_deps.append(f"{dep_base}.py")
                else:
                    filtered_deps.append(dep)
            # Is it a known important external library?
            elif any(lib in dep for lib in [
                'fastapi', 'ollama', 'chromadb', 'pydantic', 'uvicorn',
                'flask', 'django', 'sqlalchemy', 'requests', 'numpy',
                'pandas', 'torch', 'tensorflow', 'scikit'
            ]):
                filtered_deps.append(dep)
        
        return sorted(list(set(filtered_deps)))
    
    def _extract_functions(self, tree: ast.AST) -> List[str]:
        """Extract function names with signatures"""
        functions = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # Get function signature
                args = []
                for arg in node.args.args:
                    args.append(arg.arg)
                sig = f"{node.name}({', '.join(args)})"
                functions.append(sig)
        return functions[:15]  # Limit to first 15
    
    def _extract_classes(self, tree: ast.AST) -> List[str]:
        """Extract class names"""
        return [node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
    
    def _calculate_complexity(self, content: str, tree: ast.AST) -> str:
        """Calculate code complexity"""
        lines = len([l for l in content.splitlines() if l.strip()])
        
        # Count functions and classes
        func_count = sum(1 for node in ast.walk(tree) if isinstance(node, ast.FunctionDef))
        class_count = sum(1 for node in ast.walk(tree) if isinstance(node, ast.ClassDef))
        
        # Count nested structures
        max_depth = self._calculate_max_depth(tree)
        
        if lines > 400 or max_depth > 5 or func_count > 20:
            return 'very_high'
        elif lines > 200 or max_depth > 3 or func_count > 10:
            return 'high'
        elif lines > 80 or func_count > 5:
            return 'medium'
        else:
            return 'low'
    
    def _calculate_max_depth(self, tree: ast.AST, depth: int = 0) -> int:
        """Calculate maximum nesting depth"""
        max_d = depth
        for node in ast.iter_child_nodes(tree):
            if isinstance(node, (ast.If, ast.For, ast.While, ast.With, ast.Try)):
                max_d = max(max_d, self._calculate_max_depth(node, depth + 1))
        return max_d
    
    def _extract_known_issues(self, content: str) -> List[str]:
        """Extract TODO, FIXME, HACK, BUG comments"""
        issues = []
        
        patterns = [
            (r'#\s*TODO:?\s*(.+)', 'TODO'),
            (r'#\s*FIXME:?\s*(.+)', 'FIXME'),
            (r'#\s*HACK:?\s*(.+)', 'HACK'),
            (r'#\s*BUG:?\s*(.+)', 'BUG'),
            (r'#\s*XXX:?\s*(.+)', 'ISSUE'),
            (r'//\s*TODO:?\s*(.+)', 'TODO'),
            (r'//\s*FIXME:?\s*(.+)', 'FIXME'),
        ]
        
        for pattern, label in patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            for match in matches:
                issue_text = match.strip()[:100]  # Limit length
                issues.append(f"[{label}] {issue_text}")
        
        return issues[:5]  # Limit to 5
    
    def _extract_error_patterns(self, tree: ast.AST, content: str) -> List[str]:
        """Extract common error patterns from try/except blocks"""
        errors = set()
        
        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler):
                if node.type:
                    if isinstance(node.type, ast.Name):
                        errors.add(node.type.id)
                    elif isinstance(node.type, ast.Tuple):
                        for exc in node.type.elts:
                            if isinstance(exc, ast.Name):
                                errors.add(exc.id)
        
        return sorted(errors)
    
    def _generate_tags(self, file_path: Path, tree: ast.AST, content: str) -> List[str]:
        """Generate relevant tags"""
        tags = set()
        
        name = file_path.stem.lower()
        
        # Tags from file name
        tag_keywords = {
            'test': 'testing',
            'api': 'api',
            'db': 'database',
            'database': 'database',
            'auth': 'authentication',
            'executor': 'execution',
            'memory': 'storage',
            'rag': 'retrieval',
            'tts': 'audio',
            'manager': 'management'
        }
        
        for keyword, tag in tag_keywords.items():
            if keyword in name:
                tags.add(tag)
        
        # Tags from imports
        import_tags = {
            'fastapi': 'fastapi',
            'ollama': 'ai',
            'chromadb': 'vector-db',
            'subprocess': 'subprocess',
            'requests': 'http',
            'sqlalchemy': 'database',
            'torch': 'ml',
            'tensorflow': 'ml'
        }
        
        for keyword, tag in import_tags.items():
            if keyword in content.lower():
                tags.add(tag)
        
        return sorted(tags)
    
    # JavaScript-specific methods
    
    def _infer_responsibility_js(self, file_path: Path, content: str) -> str:
        """Infer JS file responsibility"""
        name = file_path.stem
        
        if 'App' in name:
            return 'Main React application component and state management'
        elif 'index' in name.lower():
            return 'Application entry point'
        elif 'Manager' in name or 'manager' in name.lower():
            return f'{name} - handles {name.replace("Manager", "").lower()} operations'
        elif 'Component' in name or name[0].isupper():
            return f'{name} React component'
        else:
            return f'{name} module'
    
    def _extract_dependencies_js(self, content: str) -> List[str]:
        """Extract JS imports"""
        deps = []
        
        # Match import statements
        patterns = [
            r"import\s+.*?from\s+['\"](.+?)['\"]",
            r"require\(['\"](.+?)['\"]\)"
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, content)
            for match in matches:
                # Keep external deps (not relative imports)
                if not match.startswith('.'):
                    deps.append(match)
        
        return sorted(set(deps))[:10]
    
    def _extract_functions_js(self, content: str) -> List[str]:
        """Extract JS function names"""
        functions = []
        
        patterns = [
            r'function\s+(\w+)\s*\(',
            r'const\s+(\w+)\s*=\s*\([^)]*\)\s*=>',
            r'const\s+(\w+)\s*=\s*async\s*\([^)]*\)\s*=>',
            r'(\w+)\s*:\s*function\s*\(',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, content)
            functions.extend(matches)
        
        return list(set(functions))[:10]
    
    def _calculate_complexity_js(self, content: str) -> str:
        """Calculate JS complexity"""
        lines = len([l for l in content.splitlines() if l.strip()])
        
        # Count functions
        func_count = len(re.findall(r'function\s+\w+|const\s+\w+\s*=.*?=>', content))
        
        if lines > 400 or func_count > 15:
            return 'very_high'
        elif lines > 200 or func_count > 8:
            return 'high'
        elif lines > 80:
            return 'medium'
        else:
            return 'low'
    
    def _extract_error_patterns_js(self, content: str) -> List[str]:
        """Extract JS error patterns"""
        errors = []
        
        # Look for specific error mentions
        error_patterns = [
            r'throw new (\w+Error)',
            r'catch\s*\(\s*(\w+)\s*\)',
        ]
        
        for pattern in error_patterns:
            matches = re.findall(pattern, content)
            errors.extend(matches)
        
        if 'catch' in content and not errors:
            errors.append('Generic error handling')
        
        return list(set(errors))[:5]
    
    def _generate_tags_js(self, file_path: Path, content: str) -> List[str]:
        """Generate JS tags"""
        tags = set()
        
        content_lower = content.lower()
        
        tag_keywords = {
            'react': 'react',
            'fetch': 'api-client',
            'axios': 'api-client',
            'audio': 'audio',
            'speech': 'audio',
            'websocket': 'websocket',
            'redux': 'state-management'
        }
        
        for keyword, tag in tag_keywords.items():
            if keyword in content_lower:
                tags.add(tag)
        
        return sorted(tags)
    
    def _build_reverse_dependencies(self):
        """Build 'used_by' relationships"""
        print("🔗 Building reverse dependencies...")
        
        for file_id, card in self.identity_cards.items():
            for dep in card['depends_on']:
                # Clean dependency name
                dep_clean = dep.replace('.py', '') + '.py' if not dep.endswith('.py') else dep
                
                # Find matching file
                for other_id, other_card in self.identity_cards.items():
                    # Match by filename or full path
                    if dep_clean == other_id or dep_clean in other_id or other_id.endswith(dep_clean):
                        if file_id not in other_card['used_by']:
                            other_card['used_by'].append(file_id)
    
    def _calculate_criticality(self):
        """Calculate which files are critical based on usage"""
        for file_id, card in self.identity_cards.items():
            # Critical if:
            # 1. Entry point
            # 2. Used by many files (>= 2)
            # 3. High complexity + used by others
            
            is_entry = card['category'] == 'entry_point'
            used_count = len(card['used_by'])
            is_complex = card['complexity'] in ['high', 'very_high']
            
            card['critical'] = is_entry or used_count >= 2 or (is_complex and used_count > 0)
    
    def export_yaml(self, output_path: str):
        """Export identity cards as YAML"""
        try:
            import yaml
            with open(output_path, 'w') as f:
                yaml.dump(self.identity_cards, f, sort_keys=False, default_flow_style=False)
            print(f"✅ Exported to {output_path}")
        except ImportError:
            print("⚠️  PyYAML not installed. Installing...")
            import subprocess
            subprocess.run(['pip', 'install', 'pyyaml'], check=True)
            self.export_yaml(output_path)
    
    def export_json(self, output_path: str):
        """Export identity cards as JSON"""
        with open(output_path, 'w') as f:
            json.dump(self.identity_cards, f, indent=2)
        print(f"✅ Exported to {output_path}")
    
    def print_summary(self):
        """Print analysis summary"""
        print("\n" + "="*70)
        print("📊 PROJECT IDENTITY CARDS GENERATED")
        print("="*70)
        
        # Critical files
        critical_files = [f for f, c in self.identity_cards.items() if c.get('critical')]
        if critical_files:
            print(f"\n🔥 CRITICAL FILES ({len(critical_files)}):")
            for f in critical_files:
                card = self.identity_cards[f]
                print(f"   {f}")
                print(f"      Used by: {len(card['used_by'])} files")
                print(f"      Complexity: {card['complexity']}")
        
        # Files with issues
        files_with_issues = [(f, c) for f, c in self.identity_cards.items() if c['known_issues']]
        if files_with_issues:
            print(f"\n⚠️  FILES WITH KNOWN ISSUES ({len(files_with_issues)}):")
            for f, card in files_with_issues:
                print(f"   {f}:")
                for issue in card['known_issues']:
                    print(f"      - {issue}")


def main():
    parser = argparse.ArgumentParser(description='Generate Identity Cards for Project Files')
    parser.add_argument('project_path', help='Path to project directory')
    parser.add_argument('--output', '-o', default='identity_cards.json', help='Output file')
    parser.add_argument('--format', choices=['json', 'yaml'], default='json', help='Output format')
    
    args = parser.parse_args()
    
    # Generate identity cards
    generator = IdentityCardGenerator(args.project_path)
    cards = generator.analyze_project()
    
    # Export
    if args.format == 'yaml':
        generator.export_yaml(args.output)
    else:
        generator.export_json(args.output)
    
    # Print summary
    generator.print_summary()
    
    print(f"\n✨ Done! Generated {len(cards)} identity cards")
    print(f"💾 Saved to: {args.output}")


if __name__ == '__main__':
    main()