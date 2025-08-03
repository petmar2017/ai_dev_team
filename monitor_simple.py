#!/usr/bin/env python3
"""
Simple monitoring script for AI Dev Team - fallback version
"""

import os
import json
import time
from datetime import datetime
from redis import Redis
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

console = Console()

class SimpleMonitor:
    def __init__(self):
        self.redis_client = Redis(
            host='localhost',
            port=6379,
            db=1,
            decode_responses=True
        )
        
    def get_dashboard(self):
        """Create a simple dashboard"""
        # Get agent status
        agents = [
            'lead_developer',
            'fastapi_developer', 
            'mcp_server_developer',
            'make_command_builder',
            'documentation_developer',
            'e2e_tester',
            'jupyter_developer'
        ]
        
        # Create status table
        table = Table(title="🤖 AI Dev Team Monitor", show_header=True, header_style="bold magenta")
        table.add_column("Agent", style="cyan", width=25)
        table.add_column("Queue", justify="right", style="yellow")
        table.add_column("Status", justify="center")
        
        total_tasks = 0
        for agent in agents:
            queue_length = self.redis_client.llen(f"tasks:{agent}")
            total_tasks += queue_length
            status = "🟢 Idle" if queue_length == 0 else f"🔴 Active ({queue_length})"
            table.add_row(
                agent.replace('_', ' ').title(),
                str(queue_length),
                status
            )
        
        # Add summary row
        table.add_row("", "", "", style="dim")
        table.add_row(
            "TOTAL",
            str(total_tasks),
            "🎯 Tasks in System",
            style="bold"
        )
        
        # Add additional stats
        unassigned = self.redis_client.llen("tasks:unassigned")
        errors = self.redis_client.llen("agent_errors")
        notifications = self.redis_client.llen("lead_developer_notifications")
        completed = self.redis_client.hlen("completed_tasks")
        
        table.add_row("", "", "", style="dim")
        table.add_row("Unassigned Tasks", str(unassigned), "📋", style="yellow")
        table.add_row("Error Queue", str(errors), "⚠️" if errors > 0 else "✅", style="red" if errors > 0 else "green")
        table.add_row("Lead Notifications", str(notifications), "📬", style="cyan")
        table.add_row("Completed Tasks", str(completed), "✅", style="green")
        
        # Get recent notifications
        recent_notifs = []
        for i in range(3):
            notif_data = self.redis_client.lindex("lead_developer_notifications", i)
            if notif_data:
                notif = json.loads(notif_data)
                task_desc = notif.get('task_description', 'No description')[:50]
                status = "✅" if notif.get('success') else "❌"
                recent_notifs.append(f"{status} {task_desc}...")
        
        # Create panel with notifications
        notif_text = "\n".join(recent_notifs) if recent_notifs else "No recent notifications"
        
        return Panel(
            table,
            title="AI Dev Team Status",
            subtitle=f"Recent: {notif_text[:100]}..." if len(notif_text) > 100 else f"Recent: {notif_text}",
            border_style="blue"
        )
    
    def run(self):
        """Run the monitor"""
        console.print("[bold cyan]AI Dev Team Monitor - Simple Mode[/bold cyan]")
        console.print("[yellow]Press Ctrl+C to exit[/yellow]\n")
        
        with Live(self.get_dashboard(), refresh_per_second=1, console=console) as live:
            while True:
                try:
                    live.update(self.get_dashboard())
                    time.sleep(2)
                except KeyboardInterrupt:
                    console.print("\n[yellow]Monitor stopped[/yellow]")
                    break
                except Exception as e:
                    console.print(f"[red]Error: {e}[/red]")
                    time.sleep(5)

if __name__ == "__main__":
    monitor = SimpleMonitor()
    monitor.run()