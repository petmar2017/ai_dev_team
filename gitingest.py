#!/usr/bin/env python3
"""
GitIngest Integration
Analyzes and understands codebases for the AI agents
"""

import os
import json
import logging
from pathlib import Path
from typing import Dict, List, Optional
import subprocess
import ast
import re

logger = logging.getLogger(__name__)

class GitIngestAnalyzer:
    """Analyzes codebases using GitIngest-like functionality"""
    
    def __init__(self, repo_path: Path):
        self.repo_path = repo_path
        self.ignore_patterns = [
            '__pycache__', '.git', 'node_modules', 
            'venv', '.env', '*.pyc', '.DS_Store'
        ]
        
    def analyze(self) -> Dict:
        """Perform comprehensive codebase analysis"""
        analysis = {
            "summary": self.get_summary(),
            "structure": self.get_structure(),
            "dependencies": self.get_dependencies(),
            "functions": self.extract_functions(),
            "classes": self.extract_classes(),
            "todos": self.find_todos(),
            "readme": self.get_readme_content()
        }
        return analysis
        
    def get_summary(self) -> Dict:
        """Get codebase summary statistics"""
        summary = {
            "total_files": 0,
            "total_lines": 0,
            "languages": {},
            "file_types": {}
        }
        
        for file_path in self._get_all_files():
            summary["total_files"] += 1
            
            # Count lines
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = len(f.readlines())
                    summary["total_lines"] += lines
            except:
                pass
                
            # Track file types
            ext = file_path.suffix.lower()
            summary["file_types"][ext] = summary["file_types"].get(ext, 0) + 1
            
        return summary
        
    def get_structure(self) -> Dict:
        """Get directory structure"""
        structure = {}
        
        for file_path in self._get_all_files():
            parts = file_path.relative_to(self.repo_path).parts
            current = structure
            
            for part in parts[:-1]:
                if part not in current:
                    current[part] = {}
                current = current[part]
                
            current[parts[-1]] = "file"
            
        return structure
        
    def get_dependencies(self) -> Dict:
        """Extract project dependencies"""
        dependencies = {
            "python": [],
            "javascript": [],
            "other": []
        }
        
        # Python dependencies
        req_files = ['requirements.txt', 'requirements.in', 'Pipfile']
        for req_file in req_files:
            req_path = self.repo_path / req_file
            if req_path.exists():
                with open(req_path, 'r') as f:
                    deps = [line.strip() for line in f if line.strip() and not line.startswith('#')]
                    dependencies["python"].extend(deps)
                    
        # JavaScript dependencies
        package_json = self.repo_path / 'package.json'
        if package_json.exists():
            with open(package_json, 'r') as f:
                data = json.load(f)
                dependencies["javascript"] = list(data.get('dependencies', {}).keys())
                
        return dependencies
        
    def extract_functions(self) -> List[Dict]:
        """Extract all functions from Python files"""
        functions = []
        
        for file_path in self._get_python_files():
            try:
                with open(file_path, 'r') as f:
                    tree = ast.parse(f.read())
                    
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        functions.append({
                            "name": node.name,
                            "file": str(file_path.relative_to(self.repo_path)),
                            "line": node.lineno,
                            "args": [arg.arg for arg in node.args.args]
                        })
            except:
                pass
                
        return functions
        
    def extract_classes(self) -> List[Dict]:
        """Extract all classes from Python files"""
        classes = []
        
        for file_path in self._get_python_files():
            try:
                with open(file_path, 'r') as f:
                    tree = ast.parse(f.read())
                    
                for node in ast.walk(tree):
                    if isinstance(node, ast.ClassDef):
                        classes.append({
                            "name": node.name,
                            "file": str(file_path.relative_to(self.repo_path)),
                            "line": node.lineno,
                            "methods": [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                        })
            except:
                pass
                
        return classes
        
    def find_todos(self) -> List[Dict]:
        """Find all TODO comments in the codebase"""
        todos = []
        todo_pattern = re.compile(r'#\s*(TODO|FIXME|HACK|XXX):?\s*(.+)', re.IGNORECASE)
        
        for file_path in self._get_all_files():
            if file_path.suffix in ['.py', '.js', '.jsx', '.ts', '.tsx']:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        for i, line in enumerate(f, 1):
                            match = todo_pattern.search(line)
                            if match:
                                todos.append({
                                    "file": str(file_path.relative_to(self.repo_path)),
                                    "line": i,
                                    "type": match.group(1).upper(),
                                    "text": match.group(2).strip()
                                })
                except:
                    pass
                    
        return todos
        
    def get_readme_content(self) -> Optional[str]:
        """Get README content if it exists"""
        readme_files = ['README.md', 'README.rst', 'README.txt', 'README']
        
        for readme in readme_files:
            readme_path = self.repo_path / readme
            if readme_path.exists():
                with open(readme_path, 'r', encoding='utf-8') as f:
                    return f.read()
                    
        return None
        
    def _get_all_files(self) -> List[Path]:
        """Get all files in the repository, respecting ignore patterns"""
        files = []
        
        for path in self.repo_path.rglob('*'):
            if path.is_file():
                # Check if should be ignored
                should_ignore = False
                for pattern in self.ignore_patterns:
                    if pattern in str(path):
                        should_ignore = True
                        break
                        
                if not should_ignore:
                    files.append(path)
                    
        return files
        
    def _get_python_files(self) -> List[Path]:
        """Get all Python files in the repository"""
        return [f for f in self._get_all_files() if f.suffix == '.py']
        
    def generate_summary_report(self) -> str:
        """Generate a human-readable summary report"""
        analysis = self.analyze()
        
        report = f"""# Codebase Analysis Report

## Summary
- Total Files: {analysis['summary']['total_files']}
- Total Lines: {analysis['summary']['total_lines']}
- File Types: {json.dumps(analysis['summary']['file_types'], indent=2)}

## Dependencies
### Python
{chr(10).join('- ' + dep for dep in analysis['dependencies']['python'][:10])}

### JavaScript
{chr(10).join('- ' + dep for dep in analysis['dependencies']['javascript'][:10])}

## Code Structure
- Functions: {len(analysis['functions'])}
- Classes: {len(analysis['classes'])}
- TODOs: {len(analysis['todos'])}

## Recent TODOs
{chr(10).join(f"- [{todo['type']}] {todo['file']}:{todo['line']} - {todo['text']}" for todo in analysis['todos'][:5])}
"""
        return report
