#!/usr/bin/env python3
"""
AI Dev Team Troubleshooting Script
Automatically diagnoses and fixes common issues
"""

import os
import sys
import subprocess
import json
from pathlib import Path
import redis
import psutil
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

class Troubleshooter:
    def __init__(self):
        self.base_dir = Path(__file__).parent.parent
        self.issues_found = []
        self.fixes_applied = []
        
    def run(self):
        """Run all diagnostic checks"""
        console.print(Panel("🔍 AI Dev Team Troubleshooting", style="bold blue"))
        
        # Run all checks
        self.check_python_version()
        self.check_virtual_environment()
        self.check_dependencies()
        self.check_configuration()
        self.check_redis()
        self.check_tmux()
        self.check_workspace()
        self.check_permissions()
        self.check_staging_infrastructure()
        
        # Display results
        self.display_results()
        
    def check_python_version(self):
        """Check Python version compatibility"""
        console.print("\n[yellow]Checking Python version...[/yellow]")
        
        python_version = sys.version_info
        if python_version.major != 3 or python_version.minor < 12:
            self.issues_found.append({
                "issue": "Python version incompatible",
                "details": f"Found Python {python_version.major}.{python_version.minor}, need 3.12+",
                "fix": "Install Python 3.12: brew install python@3.12"
            })
            console.print("[red]❌ Python 3.12+ required[/red]")
        else:
            console.print(f"[green]✅ Python {python_version.major}.{python_version.minor} detected[/green]")
            
    def check_virtual_environment(self):
        """Check if virtual environment exists and is activated"""
        console.print("\n[yellow]Checking virtual environment...[/yellow]")
        
        venv_path = self.base_dir / "venv"
        if not venv_path.exists():
            self.issues_found.append({
                "issue": "Virtual environment not found",
                "details": "No venv directory found",
                "fix": "Run: make install"
            })
            console.print("[red]❌ Virtual environment not found[/red]")
        else:
            console.print("[green]✅ Virtual environment exists[/green]")
            
        # Check if activated
        if not hasattr(sys, 'prefix') or 'venv' not in sys.prefix:
            console.print("[yellow]⚠️  Virtual environment not activated[/yellow]")
            console.print("   Run: source venv/bin/activate")
            
    def check_dependencies(self):
        """Check if all required dependencies are installed"""
        console.print("\n[yellow]Checking dependencies...[/yellow]")
        
        required_packages = [
            'anthropic', 'redis', 'pyyaml', 'gitpython',
            'fastapi', 'uvicorn', 'celery', 'rich',
            'pytest', 'jupyter', 'sqlalchemy'
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package)
            except ImportError:
                missing_packages.append(package)
                
        if missing_packages:
            self.issues_found.append({
                "issue": "Missing dependencies",
                "details": f"Missing packages: {', '.join(missing_packages)}",
                "fix": "Run: make install or make update-deps"
            })
            console.print(f"[red]❌ Missing packages: {', '.join(missing_packages)}[/red]")
        else:
            console.print("[green]✅ All dependencies installed[/green]")
            
    def check_configuration(self):
        """Check configuration files"""
        console.print("\n[yellow]Checking configuration...[/yellow]")
        
        # Check .env file
        env_path = self.base_dir / ".env"
        if not env_path.exists():
            self.issues_found.append({
                "issue": ".env file not found",
                "details": "Environment configuration missing",
                "fix": "Run: make configure"
            })
            console.print("[red]❌ .env file not found[/red]")
        else:
            # Check for API key
            with open(env_path, 'r') as f:
                env_content = f.read()
                if 'sk-ant' not in env_content:
                    self.issues_found.append({
                        "issue": "API key not configured",
                        "details": "ANTHROPIC_API_KEY not set in .env",
                        "fix": "Edit .env and add your Anthropic API key"
                    })
                    console.print("[red]❌ API key not configured[/red]")
                else:
                    console.print("[green]✅ API key configured[/green]")
                    
        # Check config.yaml
        config_path = self.base_dir / "config.yaml"
        if not config_path.exists():
            self.issues_found.append({
                "issue": "config.yaml not found",
                "details": "Agent configuration missing",
                "fix": "Run: cp config_customized.yaml config.yaml"
            })
            console.print("[red]❌ config.yaml not found[/red]")
        else:
            console.print("[green]✅ config.yaml exists[/green]")
            
    def check_redis(self):
        """Check Redis connectivity"""
        console.print("\n[yellow]Checking Redis...[/yellow]")
        
        try:
            r = redis.Redis(host='localhost', port=6379, db=1)
            r.ping()
            console.print("[green]✅ Redis is running[/green]")
        except:
            self.issues_found.append({
                "issue": "Redis not running",
                "details": "Cannot connect to Redis on localhost:6379",
                "fix": "Run: make redis-start"
            })
            console.print("[red]❌ Redis not running[/red]")
            
    def check_tmux(self):
        """Check tmux availability and sessions"""
        console.print("\n[yellow]Checking tmux...[/yellow]")
        
        # Check if tmux is installed
        try:
            subprocess.run(['tmux', '-V'], capture_output=True, check=True)
            console.print("[green]✅ tmux is installed[/green]")
            
            # Check for stuck sessions
            result = subprocess.run(['tmux', 'list-sessions'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                sessions = result.stdout.strip().split('\n')
                ai_sessions = [s for s in sessions if 'ai_agent' in s]
                if ai_sessions:
                    console.print(f"[yellow]⚠️  Found {len(ai_sessions)} AI agent sessions[/yellow]")
                    console.print("   Run 'make tmux-clean' to clean up old sessions")
        except:
            self.issues_found.append({
                "issue": "tmux not installed",
                "details": "tmux command not found",
                "fix": "Install tmux: brew install tmux"
            })
            console.print("[red]❌ tmux not installed[/red]")
            
    def check_workspace(self):
        """Check workspace directory"""
        console.print("\n[yellow]Checking workspace...[/yellow]")
        
        workspace_path = self.base_dir / "workspace"
        if not workspace_path.exists():
            workspace_path.mkdir(exist_ok=True)
            console.print("[yellow]✅ Created workspace directory[/yellow]")
        else:
            # Check if it's a git repo
            git_path = workspace_path / ".git"
            if not git_path.exists():
                console.print("[yellow]⚠️  Workspace not initialized as git repo[/yellow]")
                console.print("   Run: make git-setup")
            else:
                console.print("[green]✅ Workspace exists and is a git repo[/green]")
                
    def check_permissions(self):
        """Check file permissions"""
        console.print("\n[yellow]Checking permissions...[/yellow]")
        
        # Check if scripts are executable
        scripts = [
            self.base_dir / "start_ai_team.sh",
            self.base_dir / "quick_setup.sh"
        ]
        
        for script in scripts:
            if script.exists() and not os.access(script, os.X_OK):
                self.issues_found.append({
                    "issue": f"Script not executable: {script.name}",
                    "details": "Missing execute permission",
                    "fix": f"Run: chmod +x {script}"
                })
                console.print(f"[red]❌ {script.name} not executable[/red]")
                
    def check_staging_infrastructure(self):
        """Check if staging infrastructure is available"""
        console.print("\n[yellow]Checking staging infrastructure...[/yellow]")
        
        staging_path = Path("/Users/petermager/Downloads/code/create_staging")
        if not staging_path.exists():
            console.print("[yellow]⚠️  Staging infrastructure not found[/yellow]")
            console.print("   Optional: Shared infrastructure provides Redis, PostgreSQL, monitoring")
        else:
            # Check if containers are running
            try:
                result = subprocess.run(['docker', 'ps'], 
                                      capture_output=True, text=True)
                if 'create_staging' in result.stdout:
                    console.print("[green]✅ Staging infrastructure is running[/green]")
                else:
                    console.print("[yellow]⚠️  Staging infrastructure not running[/yellow]")
                    console.print("   Run: make staging-start")
            except:
                console.print("[yellow]⚠️  Docker not available[/yellow]")
                
    def display_results(self):
        """Display diagnostic results and fixes"""
        console.print("\n" + "="*60 + "\n")
        
        if not self.issues_found:
            console.print(Panel("✅ No issues found! System is ready.", 
                              style="bold green"))
        else:
            # Create issues table
            table = Table(title="Issues Found", show_header=True)
            table.add_column("Issue", style="red")
            table.add_column("Details", style="yellow")
            table.add_column("Fix", style="green")
            
            for issue in self.issues_found:
                table.add_row(
                    issue["issue"],
                    issue["details"],
                    issue["fix"]
                )
                
            console.print(table)
            
            # Offer to fix automatically
            console.print("\n[bold]Automatic Fixes Available:[/bold]")
            fixes = [
                ("Install dependencies", "make install"),
                ("Configure environment", "make configure"),
                ("Start Redis", "make redis-start"),
                ("Clean tmux sessions", "make tmux-clean"),
                ("Setup workspace", "make git-setup")
            ]
            
            for desc, cmd in fixes:
                console.print(f"  • {desc}: [cyan]{cmd}[/cyan]")
                
            console.print("\n[bold]Quick fix all:[/bold] [cyan]make quick-setup[/cyan]")
            
    def fix_common_issues(self):
        """Automatically fix common issues"""
        console.print("\n[bold]Applying automatic fixes...[/bold]")
        
        # Fix virtual environment
        if not (self.base_dir / "venv").exists():
            console.print("Creating virtual environment...")
            subprocess.run([sys.executable, "-m", "venv", "venv"])
            
        # Fix permissions
        scripts = ["start_ai_team.sh", "quick_setup.sh"]
        for script in scripts:
            script_path = self.base_dir / script
            if script_path.exists():
                script_path.chmod(0o755)
                console.print(f"Fixed permissions for {script}")
                
        # Create workspace
        workspace = self.base_dir / "workspace"
        workspace.mkdir(exist_ok=True)
        
        # Copy config if needed
        if not (self.base_dir / "config.yaml").exists():
            custom_config = self.base_dir / "config_customized.yaml"
            if custom_config.exists():
                import shutil
                shutil.copy(custom_config, self.base_dir / "config.yaml")
                console.print("Copied custom configuration")


def main():
    """Run troubleshooting"""
    troubleshooter = Troubleshooter()
    
    # Parse arguments
    if len(sys.argv) > 1 and sys.argv[1] == "--fix":
        troubleshooter.fix_common_issues()
    
    troubleshooter.run()


if __name__ == "__main__":
    main()