#!/usr/bin/env python3
"""
List all available make commands with descriptions
Useful for documentation and discovery
"""

import re
import sys
from pathlib import Path
from rich.console import Console
from rich.table import Table

console = Console()

def extract_commands_from_makefile():
    """Extract all commands from Makefile with their descriptions"""
    makefile_path = Path(__file__).parent.parent / "Makefile"
    
    if not makefile_path.exists():
        console.print("[red]Makefile not found![/red]")
        sys.exit(1)
    
    commands = {}
    current_category = None
    
    with open(makefile_path, 'r') as f:
        lines = f.readlines()
        
    # Parse help section for documented commands
    in_help = False
    for line in lines:
        if 'help:' in line:
            in_help = True
            continue
        
        if in_help:
            # Check for category headers
            if '$(YELLOW)' in line and ':$(NC)' in line:
                match = re.search(r'\$\(YELLOW\)([^:]+):\$\(NC\)', line)
                if match:
                    current_category = match.group(1).strip()
                    if current_category not in commands:
                        commands[current_category] = []
            
            # Check for command descriptions
            elif 'make ' in line and ' - ' in line:
                # Extract command and description
                match = re.search(r'make\s+([^\s]+)(?:\s+[A-Z]+=[^\s]+)?\s+-\s+(.+)', line)
                if match and current_category:
                    cmd = match.group(1).strip()
                    desc = match.group(2).strip().replace('$(NC)"', '').replace('"', '')
                    commands[current_category].append((cmd, desc))
            
            # Stop at end of help section
            elif line.strip() and not line.strip().startswith('@echo'):
                if in_help and ':' in line:
                    in_help = False
    
    return commands

def display_commands(commands):
    """Display commands in a formatted table"""
    console.print("\n[bold cyan]AI Dev Team - Available Make Commands[/bold cyan]\n")
    
    for category, cmd_list in commands.items():
        if not cmd_list:
            continue
            
        table = Table(title=f"[bold yellow]{category}[/bold yellow]", 
                     show_header=True, 
                     header_style="bold magenta")
        table.add_column("Command", style="cyan", width=30)
        table.add_column("Description", style="white")
        
        for cmd, desc in sorted(cmd_list):
            table.add_row(cmd, desc)
        
        console.print(table)
        console.print()

def export_markdown(commands):
    """Export commands to markdown format"""
    output = ["# AI Dev Team Make Commands\n\n"]
    output.append("This document lists all available make commands for the AI Dev Team project.\n\n")
    
    for category, cmd_list in commands.items():
        if not cmd_list:
            continue
            
        output.append(f"## {category}\n\n")
        output.append("| Command | Description |\n")
        output.append("|---------|-------------|\n")
        
        for cmd, desc in sorted(cmd_list):
            output.append(f"| `make {cmd}` | {desc} |\n")
        
        output.append("\n")
    
    # Save to file
    output_path = Path(__file__).parent.parent / "COMMANDS.md"
    with open(output_path, 'w') as f:
        f.writelines(output)
    
    console.print(f"[green]✅ Commands exported to {output_path}[/green]")

def main():
    """Main function"""
    commands = extract_commands_from_makefile()
    
    # Display in terminal
    display_commands(commands)
    
    # Export to markdown
    export_markdown(commands)
    
    # Show statistics
    total_commands = sum(len(cmd_list) for cmd_list in commands.values())
    console.print(f"[bold green]Total commands: {total_commands}[/bold green]")
    console.print(f"[bold green]Categories: {len(commands)}[/bold green]")
    
    # Show recently added commands
    recent_commands = [
        "monitor-enhanced",
        "monitor-lead", 
        "logs-debug",
        "test-logging",
        "test-notifications"
    ]
    
    console.print("\n[bold yellow]Recently Added Commands:[/bold yellow]")
    for cmd in recent_commands:
        console.print(f"  • make {cmd}")

if __name__ == "__main__":
    main()