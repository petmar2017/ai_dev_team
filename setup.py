#!/usr/bin/env python3
"""
Setup script for AI Dev Team
Initializes the environment and checks dependencies
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path
import click
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

def check_command(command: str) -> bool:
    """Check if a command is available"""
    return shutil.which(command) is not None

def check_dependencies():
    """Check all required dependencies"""
    console.print("\n[bold]Checking dependencies...[/bold]")
    
    dependencies = {
        "python3": "Python 3.9+",
        "tmux": "tmux (terminal multiplexer)",
        "git": "Git version control",
        "redis-server": "Redis server"
    }
    
    missing = []
    
    for cmd, name in dependencies.items():
        if check_command(cmd):
            console.print(f"✅ {name}")
        else:
            console.print(f"❌ {name}")
            missing.append(name)
            
    return missing

def setup_virtual_environment():
    """Setup Python virtual environment"""
    console.print("\n[bold]Setting up virtual environment...[/bold]")
    
    venv_path = Path("venv")
    if not venv_path.exists():
        subprocess.run([sys.executable, "-m", "venv", "venv"])
        console.print("✅ Created virtual environment")
    else:
        console.print("✅ Virtual environment already exists")
        
    # Install requirements
    pip_cmd = "./venv/bin/pip" if os.name != 'nt' else ".\\venv\\Scripts\\pip"
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("Installing Python packages...", total=None)
        subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], 
                      stdout=subprocess.DEVNULL, 
                      stderr=subprocess.DEVNULL)
        progress.update(task, completed=True)
        
    console.print("✅ Installed Python packages")

def setup_environment():
    """Setup environment variables"""
    console.print("\n[bold]Setting up environment...[/bold]")
    
    if not Path(".env").exists():
        shutil.copy(".env.example", ".env")
        console.print("✅ Created .env file")
        console.print("⚠️  Please edit .env and add your API keys")
    else:
        console.print("✅ .env file already exists")
        
def setup_workspace():
    """Setup workspace directory"""
    console.print("\n[bold]Setting up workspace...[/bold]")
    
    workspace_path = Path("workspace")
    if not workspace_path.exists():
        workspace_path.mkdir()
        console.print("✅ Created workspace directory")
        
        # Initialize git repository
        subprocess.run(["git", "init"], cwd=workspace_path)
        console.print("✅ Initialized Git repository in workspace")
    else:
        console.print("✅ Workspace directory already exists")
        
def check_redis():
    """Check if Redis is running"""
    console.print("\n[bold]Checking Redis...[/bold]")
    
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379)
        r.ping()
        console.print("✅ Redis is running")
        return True
    except:
        console.print("❌ Redis is not running")
        console.print("   Run: redis-server")
        return False

@click.command()
def main():
    """Setup AI Dev Team environment"""
    console.print(Panel.fit(
        "[bold]AI Dev Team Setup[/bold]\n"
        "Setting up your autonomous AI development team",
        border_style="blue"
    ))
    
    # Check dependencies
    missing = check_dependencies()
    if missing:
        console.print(f"\n[red]Missing dependencies: {', '.join(missing)}[/red]")
        console.print("Please install missing dependencies and run setup again.")
        sys.exit(1)
        
    # Setup environment
    setup_virtual_environment()
    setup_environment()
    setup_workspace()
    
    # Check Redis
    redis_running = check_redis()
    
    # Final instructions
    console.print("\n[bold green]Setup complete![/bold green]")
    console.print("\nNext steps:")
    console.print("1. Edit .env file with your API keys")
    if not redis_running:
        console.print("2. Start Redis: redis-server")
    console.print("3. Activate virtual environment: source venv/bin/activate")
    console.print("4. Start the orchestrator: python orchestrator.py")

if __name__ == "__main__":
    main()
