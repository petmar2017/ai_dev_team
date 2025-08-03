#!/usr/bin/env python3
"""
AI Dev Team Monitor
Real-time monitoring dashboard for the AI development team
Now with interactive features - press 1-7 to view agents, C to clean duplicates
"""

import os
import sys
import json
import time
import subprocess
import threading
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from collections import defaultdict

from redis import Redis
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel
from rich.text import Text
from rich.progress import Progress, BarColumn, TextColumn
import click

# Try to import keyboard listener for interactive features
try:
    from pynput import keyboard
    INTERACTIVE_MODE = True
except ImportError:
    INTERACTIVE_MODE = False

console = Console()

class AITeamMonitor:
    """Monitor for AI development team activities"""
    
    def __init__(self, interactive=True):
        self.redis_client = Redis(host='localhost', port=6379, db=1, decode_responses=True)
        self.layout = self._create_layout()
        self.interactive = interactive and INTERACTIVE_MODE
        self.selected_agent = None
        self.show_help = True
        self.pending_action = None
        
        # Agent mapping for keyboard shortcuts
        self.agent_map = {
            '1': ('lead_developer', 'Lead Developer'),
            '2': ('fastapi_developer', 'FastAPI Developer'),
            '3': ('mcp_server_developer', 'MCP Server Developer'),
            '4': ('make_command_builder', 'Make Command Builder'),
            '5': ('documentation_developer', 'Documentation Developer'),
            '6': ('e2e_tester', 'E2E Tester'),
            '7': ('jupyter_developer', 'Jupyter Developer')
        }
        
    def _create_layout(self) -> Layout:
        """Create the dashboard layout"""
        layout = Layout()
        layout.split(
            Layout(name="header", size=3),
            Layout(name="body"),
            Layout(name="footer", size=4)
        )
        
        # Split body into top and bottom sections
        layout["body"].split_column(
            Layout(name="top", ratio=2),
            Layout(name="notifications", ratio=1)  # Direct naming for notifications
        )
        
        # Split top section into agents and tasks
        layout["body"]["top"].split_row(
            Layout(name="agents", ratio=2),
            Layout(name="tasks", ratio=3)
        )
        
        return layout
        
    def _get_header(self) -> Panel:
        """Create header panel with help text"""
        header_text = Text()
        header_text.append("🚀 AI Dev Team Monitor", style="bold cyan")
        header_text.append(f" - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", style="dim")
        
        if self.interactive and self.show_help:
            header_text.append("\n")
            header_text.append("Keys: ", style="yellow")
            header_text.append("1-7", style="bold white")
            header_text.append(" View Agent | ", style="yellow")
            header_text.append("C", style="bold white")
            header_text.append(" Clean Duplicates | ", style="yellow")
            header_text.append("H", style="bold white")
            header_text.append(" Toggle Help | ", style="yellow")
            header_text.append("Q", style="bold white")
            header_text.append(" Quit", style="yellow")
        elif not self.interactive and self.show_help:
            header_text.append("\n")
            header_text.append("Install pynput for interactive features: ", style="yellow")
            header_text.append("./venv/bin/pip install pynput", style="cyan")
        
        return Panel(header_text, style="bold blue")
        
    def _get_agents_table(self) -> Table:
        """Create agents status table with numbers for interactive mode"""
        title = "Agent Status" + (" (Press number to view)" if self.interactive else "")
        table = Table(title=title, show_edge=False)
        
        if self.interactive:
            table.add_column("#", style="bold yellow", width=3)
        table.add_column("Agent", style="cyan", width=20)
        table.add_column("Queue", style="yellow", justify="right")
        table.add_column("Status", style="magenta")
        
        for num, (agent_id, agent_name) in self.agent_map.items():
            queue_size = self.redis_client.llen(f"tasks:{agent_id}")
            status = "🟢 Idle" if queue_size == 0 else f"🔴 Active"
            
            # Highlight selected agent
            if self.selected_agent == agent_id:
                if self.interactive:
                    table.add_row(f"[bold white on blue]{num}[/]",
                                f"[bold white on blue]{agent_name}[/]",
                                f"[bold white on blue]{queue_size}[/]",
                                f"[bold white on blue]{status}[/]")
                else:
                    table.add_row(f"[bold white on blue]{agent_name}[/]",
                                f"[bold white on blue]{queue_size}[/]",
                                f"[bold white on blue]{status}[/]")
            else:
                if self.interactive:
                    table.add_row(num, agent_name, str(queue_size), status)
                else:
                    table.add_row(agent_name, str(queue_size), status)
            
        # Add unassigned tasks row
        unassigned = self.redis_client.llen("tasks:unassigned")
        if unassigned > 0:
            table.add_row("", "", "", style="dim")
            table.add_row("Unassigned", str(unassigned), "⚠️ Pending", style="yellow")
            
        return table
        
    def _get_tasks_table(self) -> Table:
        """Create tasks table"""
        table = Table(title="Task Queue")
        table.add_column("ID", style="cyan", width=8)
        table.add_column("Type", style="magenta")
        table.add_column("Priority", style="red")
        table.add_column("Description", style="green")
        table.add_column("Status", style="yellow")
        
        # Get tasks from Redis
        task_ids = self.redis_client.hkeys("tasks") or []
        tasks = []
        
        for task_id in task_ids[:10]:  # Show only first 10 tasks
            task_data = self.redis_client.hget("tasks", task_id)
            if task_data:
                task = json.loads(task_data)
                tasks.append(task)
                
        # Sort by priority
        tasks.sort(key=lambda x: x.get('priority', 5))
        
        for task in tasks:
            priority_map = {1: "🔴 Critical", 2: "🟠 High", 3: "🟡 Medium", 4: "🟢 Low", 5: "⚪ Trivial"}
            priority = priority_map.get(task.get('priority', 3), "🟡 Medium")
            
            table.add_row(
                task['id'][:8],
                task.get('type', 'unknown'),
                priority,
                task['description'][:50] + "..." if len(task['description']) > 50 else task['description'],
                task.get('status', 'pending')
            )
            
        return table
        
    def _get_lead_notifications(self) -> Panel:
        """Create Lead Developer notifications panel"""
        table = Table(title="📬 Lead Developer Notifications", show_edge=False)
        table.add_column("Status", width=6, justify="center")
        table.add_column("Agent", style="cyan", width=20)
        table.add_column("Task Description", style="white")
        table.add_column("Time", style="dim", width=10)
        
        # Get recent notifications
        notifications_shown = 0
        max_notifications = 5
        
        for i in range(max_notifications):
            notif_data = self.redis_client.lindex("lead_developer_notifications", i)
            if not notif_data:
                break
                
            try:
                notif = json.loads(notif_data)
                status = "✅" if notif.get('success') else "❌"
                agent = notif.get('agent_id', 'unknown')
                desc = notif.get('task_description', 'No description')[:60] + "..."
                
                # Parse timestamp if available
                timestamp = notif.get('timestamp', '')
                if timestamp:
                    try:
                        dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                        time_str = dt.strftime('%H:%M:%S')
                    except:
                        time_str = 'N/A'
                else:
                    time_str = 'N/A'
                
                table.add_row(status, agent, desc, time_str)
                notifications_shown += 1
            except:
                continue
        
        # If no notifications, show a message
        if notifications_shown == 0:
            return Panel("[dim]No recent Lead Developer notifications[/dim]", title="📬 Lead Developer Notifications", style="cyan")
        
        return Panel(table, style="cyan")
    
    def _get_footer(self) -> Panel:
        """Create footer panel with duplicate info"""
        # Count duplicates
        duplicate_count = self._count_duplicates()
        
        stats = {
            "Total Tasks": self.redis_client.hlen("tasks") or 0,
            "Completed": self.redis_client.hlen("completed_tasks") or 0,
            "Duplicates": duplicate_count,
            "Notifications": self.redis_client.llen("lead_developer_notifications") or 0,
            "Errors": self.redis_client.llen("agent_errors") or 0,
            "Redis": "✅" if self.redis_client.ping() else "❌"
        }
        
        stats_text = " | ".join([f"[bold]{k}:[/bold] {v}" for k, v in stats.items()])
        
        if duplicate_count > 0 and self.interactive:
            stats_text += f"\n[yellow]⚠️ {duplicate_count} duplicate tasks detected! Press 'C' to clean[/yellow]"
            
        return Panel(stats_text, style="bold green")
    
    def _count_duplicates(self) -> int:
        """Count duplicate tasks in queues"""
        task_seen = {}
        duplicate_count = 0
        
        agents = ['lead_developer', 'fastapi_developer', 'mcp_server_developer',
                 'make_command_builder', 'documentation_developer', 'e2e_tester',
                 'jupyter_developer', 'unassigned']
        
        for agent in agents:
            queue_key = f"tasks:{agent}"
            queue_length = self.redis_client.llen(queue_key)
            
            for i in range(min(queue_length, 100)):  # Limit check
                task_data = self.redis_client.lindex(queue_key, i)
                if task_data:
                    try:
                        task = json.loads(task_data)
                        task_key = f"{task.get('type', '')}:{task.get('description', '')[:50]}"
                        
                        if task_key in task_seen:
                            duplicate_count += 1
                        else:
                            task_seen[task_key] = True
                    except:
                        continue
        
        return duplicate_count
        
    def update_display(self):
        """Update the display with current data"""
        self.layout["header"].update(self._get_header())
        self.layout["body"]["top"]["agents"].update(Panel(self._get_agents_table(), title="Agents"))
        self.layout["body"]["top"]["tasks"].update(Panel(self._get_tasks_table(), title="Tasks"))
        self.layout["body"]["notifications"].update(self._get_lead_notifications())
        self.layout["footer"].update(self._get_footer())
        
        return self.layout
    
    def attach_to_agent(self, agent_id: str, agent_name: str):
        """Attach to agent's tmux session"""
        session_name = f"ai_agent_{agent_id}"
        
        # Check if session exists
        try:
            result = subprocess.run(['tmux', 'has-session', '-t', session_name],
                                  capture_output=True, text=True)
            if result.returncode == 0:
                console.print(f"\n[bold cyan]Attaching to {agent_name} session...[/bold cyan]")
                console.print("[yellow]📌 Press Ctrl+B then D to detach and return to monitor[/yellow]")
                console.print("[red]⚠️  DO NOT press Ctrl+C (kills the session!)[/red]\n")
                time.sleep(2)
                subprocess.run(['tmux', 'attach', '-t', session_name])
            else:
                console.print(f"\n[red]❌ Session {session_name} not found[/red]")
                console.print("[yellow]Agent may not be running. Use 'make agents-start' to start agents[/yellow]")
                console.print("\n[dim]Press any key to continue...[/dim]")
                input()
        except Exception as e:
            console.print(f"\n[red]Error attaching to session: {e}[/red]")
            console.print("\n[dim]Press any key to continue...[/dim]")
            input()
    
    def clean_duplicates(self):
        """Run the duplicate cleaning script"""
        console.print("\n[bold cyan]🧹 Running duplicate cleanup...[/bold cyan]")
        result = subprocess.run(['./venv/bin/python', 'scripts/clean_duplicate_tasks.py'])
        if result.returncode == 0:
            console.print("[green]✅ Duplicate cleanup completed[/green]")
        else:
            console.print("[red]❌ Error during duplicate cleanup[/red]")
        console.print("\n[dim]Press any key to continue...[/dim]")
        input()

@click.command()
@click.option('--refresh', default=1, help='Refresh interval in seconds')
@click.option('--no-interactive', is_flag=True, help='Disable interactive mode')
def main(refresh: int, no_interactive: bool):
    """Run the AI Dev Team monitor with optional interactive features"""
    monitor = AITeamMonitor(interactive=not no_interactive)
    
    console.print("[bold cyan]🚀 AI Dev Team Monitor[/bold cyan]")
    
    if monitor.interactive:
        console.print("[green]✨ Interactive mode enabled - keyboard shortcuts available[/green]")
        console.print("[yellow]Press numbers 1-7 to view agents, C to clean duplicates, Q to quit[/yellow]\n")
        
        # Run in interactive mode with keyboard listener
        running = True
        
        def on_press(key):
            nonlocal running
            try:
                if hasattr(key, 'char'):
                    if key.char in monitor.agent_map:
                        # Number pressed - set pending action to attach to agent
                        agent_id, agent_name = monitor.agent_map[key.char]
                        monitor.pending_action = ('attach', agent_id, agent_name)
                        return False  # Stop listener to handle action
                    elif key.char == 'q':
                        running = False
                        return False
                    elif key.char == 'c':
                        monitor.pending_action = ('clean', None, None)
                        return False
                    elif key.char == 'h':
                        monitor.show_help = not monitor.show_help
            except:
                pass
        
        try:
            while running:
                # Start keyboard listener
                with keyboard.Listener(on_press=on_press) as listener:
                    with Live(monitor.update_display(), refresh_per_second=refresh, console=console) as live:
                        while listener.running and running:
                            time.sleep(0.5)
                            live.update(monitor.update_display())
                            
                            # Check if we need to handle an action
                            if monitor.pending_action:
                                action, arg1, arg2 = monitor.pending_action
                                monitor.pending_action = None
                                live.stop()
                                
                                if action == 'attach':
                                    monitor.attach_to_agent(arg1, arg2)
                                elif action == 'clean':
                                    monitor.clean_duplicates()
                                    
                                break
                                
                # Check if we should exit
                if not running:
                    break
                    
        except KeyboardInterrupt:
            pass
            
    else:
        # Non-interactive mode (fallback)
        console.print("[yellow]Press Ctrl+C to exit[/yellow]")
        if not INTERACTIVE_MODE:
            console.print("[dim]Install pynput for interactive features: ./venv/bin/pip install pynput[/dim]\n")
        
        try:
            with Live(monitor.update_display(), refresh_per_second=refresh, console=console) as live:
                while True:
                    time.sleep(refresh)
                    live.update(monitor.update_display())
        except KeyboardInterrupt:
            pass
    
    console.print("\n[bold red]Monitor stopped[/bold red]")

if __name__ == "__main__":
    main()
