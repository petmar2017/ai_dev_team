#!/usr/bin/env python3
"""
Interactive AI Dev Team Monitor with agent terminal viewing
Press 1-7 to view agent terminals, Q to quit, R to refresh
"""

import os
import sys
import json
import time
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Dict, List

from redis import Redis
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.layout import Layout
from rich.panel import Panel
from rich.text import Text
import click
from pynput import keyboard

console = Console()

class InteractiveMonitor:
    """Interactive monitor with keyboard shortcuts for agent viewing"""
    
    def __init__(self):
        self.redis_client = Redis(host='localhost', port=6379, db=1, decode_responses=True)
        self.layout = self._create_layout()
        self.selected_agent = None
        self.show_help = True
        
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
            Layout(name="footer", size=5)
        )
        
        # Split body into sections
        layout["body"].split_column(
            Layout(name="main", ratio=3),
            Layout(name="notifications", ratio=1)
        )
        
        # Split main section
        layout["body"]["main"].split_row(
            Layout(name="agents", ratio=2),
            Layout(name="tasks", ratio=3)
        )
        
        return layout
        
    def _get_header(self) -> Panel:
        """Create header panel with help text"""
        header_text = Text()
        header_text.append("🚀 AI Dev Team Interactive Monitor\n", style="bold cyan")
        header_text.append(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", style="dim")
        
        if self.show_help:
            header_text.append("\n")
            header_text.append("Keys: ", style="yellow")
            header_text.append("1-7", style="bold white")
            header_text.append(" View Agent | ", style="yellow")
            header_text.append("C", style="bold white")
            header_text.append(" Clear Duplicates | ", style="yellow")
            header_text.append("H", style="bold white")
            header_text.append(" Toggle Help | ", style="yellow")
            header_text.append("Q", style="bold white")
            header_text.append(" Quit", style="yellow")
        
        return Panel(header_text, style="bold blue")
        
    def _get_agents_table(self) -> Table:
        """Create agents status table with numbers"""
        table = Table(title="Agent Status (Press number to view)", show_edge=False)
        table.add_column("#", style="bold yellow", width=3)
        table.add_column("Agent", style="cyan", width=22)
        table.add_column("Queue", style="yellow", justify="right", width=6)
        table.add_column("Status", style="magenta")
        
        for num, (agent_id, agent_name) in self.agent_map.items():
            queue_size = self.redis_client.llen(f"tasks:{agent_id}")
            status = "🟢 Idle" if queue_size == 0 else f"🔴 Active"
            
            # Highlight selected agent
            if self.selected_agent == agent_id:
                table.add_row(f"[bold white on blue]{num}[/]", 
                            f"[bold white on blue]{agent_name}[/]",
                            f"[bold white on blue]{queue_size}[/]",
                            f"[bold white on blue]{status}[/]")
            else:
                table.add_row(num, agent_name, str(queue_size), status)
            
        # Add unassigned tasks
        unassigned = self.redis_client.llen("tasks:unassigned")
        if unassigned > 0:
            table.add_row("", "", "", "", style="dim")
            table.add_row("", "Unassigned", str(unassigned), "⚠️ Pending", style="yellow")
            
        return table
        
    def _get_tasks_table(self) -> Table:
        """Create tasks table without duplicates"""
        table = Table(title="Unique Tasks", show_edge=False)
        table.add_column("Type", style="magenta", width=12)
        table.add_column("Priority", style="red", width=10)
        table.add_column("Description", style="green")
        
        # Get unique tasks by description
        seen_tasks = set()
        unique_tasks = []
        
        # Check all queues
        agents = ['lead_developer', 'fastapi_developer', 'mcp_server_developer',
                 'make_command_builder', 'documentation_developer', 'e2e_tester',
                 'jupyter_developer', 'unassigned']
        
        for agent in agents:
            queue_key = f"tasks:{agent}"
            queue_length = self.redis_client.llen(queue_key)
            
            for i in range(min(queue_length, 20)):  # Limit to prevent slowdown
                task_data = self.redis_client.lindex(queue_key, i)
                if task_data:
                    try:
                        task = json.loads(task_data)
                        task_key = f"{task.get('type', '')}:{task.get('description', '')[:50]}"
                        
                        if task_key not in seen_tasks:
                            seen_tasks.add(task_key)
                            unique_tasks.append(task)
                    except:
                        continue
        
        # Sort by priority
        unique_tasks.sort(key=lambda x: x.get('priority', 5))
        
        # Display top 10 unique tasks
        priority_map = {1: "🔴 Critical", 2: "🟠 High", 3: "🟡 Medium", 4: "🟢 Low", 5: "⚪ Trivial"}
        
        for task in unique_tasks[:10]:
            priority = priority_map.get(task.get('priority', 3), "🟡 Medium")
            desc = task.get('description', 'No description')[:50]
            if len(task.get('description', '')) > 50:
                desc += "..."
            
            table.add_row(
                task.get('type', 'unknown'),
                priority,
                desc
            )
            
        return table
        
    def _get_notifications(self) -> Panel:
        """Get Lead Developer notifications"""
        notifications = []
        
        for i in range(5):
            notif_data = self.redis_client.lindex("lead_developer_notifications", i)
            if not notif_data:
                break
                
            try:
                notif = json.loads(notif_data)
                status = "✅" if notif.get('success') else "❌"
                agent = notif.get('agent_id', 'unknown')
                desc = notif.get('task_description', '')[:60]
                notifications.append(f"{status} {agent}: {desc}...")
            except:
                continue
        
        if notifications:
            text = "\n".join(notifications)
        else:
            text = "[dim]No recent notifications[/dim]"
            
        return Panel(text, title="📬 Lead Developer Notifications", style="cyan")
        
    def _get_footer(self) -> Panel:
        """Create footer with stats and duplicate info"""
        # Count duplicates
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
        
        stats = {
            "Total Tasks": sum(self.redis_client.llen(f"tasks:{a}") for a in agents),
            "Unique Tasks": len(task_seen),
            "Duplicates": duplicate_count,
            "Notifications": self.redis_client.llen("lead_developer_notifications"),
            "Errors": self.redis_client.llen("agent_errors"),
            "Redis": "✅" if self.redis_client.ping() else "❌"
        }
        
        stats_text = " | ".join([f"[bold]{k}:[/bold] {v}" for k, v in stats.items()])
        
        if duplicate_count > 0:
            stats_text += f"\n[yellow]⚠️ {duplicate_count} duplicate tasks detected! Press 'C' to clean[/yellow]"
            
        return Panel(stats_text, style="bold green")
        
    def update_display(self):
        """Update the display"""
        self.layout["header"].update(self._get_header())
        self.layout["body"]["main"]["agents"].update(Panel(self._get_agents_table(), title="Agents"))
        self.layout["body"]["main"]["tasks"].update(Panel(self._get_tasks_table(), title="Tasks"))
        self.layout["body"]["notifications"].update(self._get_notifications())
        self.layout["footer"].update(self._get_footer())
        
        return self.layout
        
    def attach_to_agent(self, agent_id: str):
        """Attach to agent's tmux session"""
        session_name = f"ai_agent_{agent_id}"
        
        # Check if session exists
        try:
            result = subprocess.run(['tmux', 'has-session', '-t', session_name],
                                  capture_output=True, text=True)
            if result.returncode == 0:
                console.print(f"\n[bold cyan]Attaching to {agent_id} session...[/bold cyan]")
                console.print("[yellow]Press Ctrl+B then D to detach and return to monitor[/yellow]")
                time.sleep(2)
                subprocess.run(['tmux', 'attach', '-t', session_name])
            else:
                console.print(f"\n[red]Session {session_name} not found[/red]")
                console.print("[yellow]Agent may not be running. Use 'make agents-start' to start agents[/yellow]")
                time.sleep(3)
        except Exception as e:
            console.print(f"\n[red]Error attaching to session: {e}[/red]")
            time.sleep(3)
            
    def clean_duplicates(self):
        """Run the duplicate cleaning script"""
        console.print("\n[bold cyan]Running duplicate cleanup...[/bold cyan]")
        subprocess.run(['./venv/bin/python', 'scripts/clean_duplicate_tasks.py'])
        console.print("[yellow]Press any key to continue...[/yellow]")
        input()

def main():
    """Run the interactive monitor"""
    monitor = InteractiveMonitor()
    
    console.print("[bold cyan]🚀 AI Dev Team Interactive Monitor[/bold cyan]")
    console.print("[yellow]Starting monitor with keyboard controls...[/yellow]\n")
    
    # Flag for running
    running = True
    
    def on_press(key):
        nonlocal running
        try:
            if hasattr(key, 'char'):
                if key.char in monitor.agent_map:
                    # Number pressed - attach to agent
                    agent_id, agent_name = monitor.agent_map[key.char]
                    monitor.selected_agent = agent_id
                    # Exit live display temporarily
                    return False
                elif key.char == 'q':
                    running = False
                    return False
                elif key.char == 'c':
                    # Clean duplicates
                    return False
                elif key.char == 'h':
                    monitor.show_help = not monitor.show_help
        except:
            pass
    
    try:
        while running:
            # Start keyboard listener
            with keyboard.Listener(on_press=on_press) as listener:
                with Live(monitor.update_display(), refresh_per_second=1, console=console) as live:
                    while listener.running and running:
                        time.sleep(1)
                        live.update(monitor.update_display())
                        
                        # Check if we need to attach to an agent
                        if monitor.selected_agent:
                            live.stop()
                            monitor.attach_to_agent(monitor.selected_agent)
                            monitor.selected_agent = None
                            break
                            
            # Check if 'c' was pressed
            if not running:
                break
                
    except KeyboardInterrupt:
        pass
        
    console.print("\n[bold red]Monitor stopped[/bold red]")

if __name__ == "__main__":
    main()