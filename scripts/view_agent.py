#!/usr/bin/env python3
"""
Quick script to view a specific agent's tmux session
"""

import sys
import subprocess
from rich.console import Console

console = Console()

def view_agent(agent_num=None):
    """View a specific agent's tmux session"""
    
    agent_map = {
        '1': ('lead_developer', 'Lead Developer'),
        '2': ('fastapi_developer', 'FastAPI Developer'),
        '3': ('mcp_server_developer', 'MCP Server Developer'),
        '4': ('make_command_builder', 'Make Command Builder'),
        '5': ('documentation_developer', 'Documentation Developer'),
        '6': ('e2e_tester', 'E2E Tester'),
        '7': ('jupyter_developer', 'Jupyter Developer')
    }
    
    if not agent_num:
        console.print("[bold cyan]🤖 Select an Agent to View:[/bold cyan]\n")
        for num, (agent_id, agent_name) in agent_map.items():
            console.print(f"  [{num}] {agent_name}")
        console.print("\n[yellow]Enter number (1-7):[/yellow] ", end="")
        agent_num = input().strip()
    
    if agent_num not in agent_map:
        console.print(f"[red]Invalid selection: {agent_num}[/red]")
        sys.exit(1)
    
    agent_id, agent_name = agent_map[agent_num]
    session_name = f"ai_agent_{agent_id}"
    
    # Check if session exists
    try:
        result = subprocess.run(['tmux', 'has-session', '-t', session_name],
                              capture_output=True, text=True)
        if result.returncode == 0:
            console.print(f"\n[bold cyan]Attaching to {agent_name} session...[/bold cyan]")
            console.print("[yellow]📌 Press Ctrl+B then D to detach (exit safely)[/yellow]")
            console.print("[red]⚠️  DO NOT press Ctrl+C (kills the session!)[/red]\n")
            subprocess.run(['tmux', 'attach', '-t', session_name])
        else:
            console.print(f"\n[red]❌ Session {session_name} not found[/red]")
            console.print("[yellow]Agent may not be running. Use 'make agents-start' to start agents[/yellow]")
            
            # Show available sessions
            console.print("\n[cyan]Available sessions:[/cyan]")
            subprocess.run(['tmux', 'list-sessions'], stderr=subprocess.DEVNULL)
            
    except FileNotFoundError:
        console.print("[red]tmux not found. Please install tmux first.[/red]")
        sys.exit(1)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        sys.exit(1)

if __name__ == "__main__":
    agent_num = sys.argv[1] if len(sys.argv) > 1 else None
    view_agent(agent_num)