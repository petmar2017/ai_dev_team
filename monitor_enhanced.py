#!/usr/bin/env python3
"""
Enhanced monitoring script with detailed task descriptions and error tracking
"""

import os
import json
import time
from datetime import datetime
from redis import Redis
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

console = Console()

class EnhancedMonitor:
    def __init__(self):
        self.redis_client = Redis(
            host='localhost',
            port=6379,
            db=1,
            decode_responses=True
        )
        self.console = Console()
        
    def get_agent_status(self):
        """Get current status of all agents"""
        agents = [
            'lead_developer',
            'fastapi_developer',
            'mcp_server_developer',
            'make_command_builder',
            'documentation_developer',
            'e2e_tester',
            'jupyter_developer'
        ]
        
        status_data = []
        for agent in agents:
            queue_length = self.redis_client.llen(f"tasks:{agent}")
            status_data.append({
                'agent': agent,
                'queue_length': queue_length,
                'status': 'active' if queue_length > 0 else 'idle'
            })
        
        return status_data
    
    def get_recent_notifications(self, limit=10):
        """Get recent Lead Developer notifications"""
        notifications = []
        
        # Get notifications without removing them
        for i in range(limit):
            notification_data = self.redis_client.lindex("lead_developer_notifications", i)
            if not notification_data:
                break
            notification = json.loads(notification_data)
            notifications.append(notification)
        
        return notifications
    
    def get_recent_errors(self, limit=5):
        """Get recent agent errors"""
        errors = []
        
        # Get errors without removing them
        for i in range(limit):
            error_data = self.redis_client.lindex("agent_errors", i)
            if not error_data:
                break
            error = json.loads(error_data)
            errors.append(error)
        
        return errors
    
    def get_completed_tasks(self, limit=10):
        """Get recently completed tasks with descriptions"""
        completed = []
        
        # Get all completed task IDs
        task_ids = self.redis_client.hkeys("completed_tasks")
        
        # Get the most recent ones
        for task_id in task_ids[-limit:]:
            task_data = self.redis_client.hget("completed_tasks", task_id)
            if task_data:
                task = json.loads(task_data)
                completed.append(task)
        
        # Sort by completion time
        completed.sort(key=lambda x: x.get('completed_at', ''), reverse=True)
        
        return completed[:limit]
    
    def create_dashboard(self):
        """Create the monitoring dashboard"""
        layout = Layout()
        
        # Create agent status table
        agent_table = Table(title="🤖 Agent Status", show_header=True, header_style="bold magenta")
        agent_table.add_column("Agent", style="cyan", width=25)
        agent_table.add_column("Queue", justify="right", style="yellow")
        agent_table.add_column("Status", justify="center", width=10)
        
        for agent_data in self.get_agent_status():
            status_color = "green" if agent_data['status'] == 'idle' else "red"
            agent_table.add_row(
                agent_data['agent'].replace('_', ' ').title(),
                str(agent_data['queue_length']),
                f"[{status_color}]{agent_data['status'].upper()}[/{status_color}]"
            )
        
        # Create notifications panel
        notifications = self.get_recent_notifications()
        notification_text = Text()
        notification_text.append("📬 Recent Notifications\n\n", style="bold cyan")
        
        for notif in notifications[:5]:
            task_desc = notif.get('task_description', 'No description')[:60]
            agent = notif.get('agent_id', 'unknown')
            success = notif.get('success', False)
            
            if success:
                notification_text.append(f"✅ ", style="green")
                notification_text.append(f"{agent}: ", style="cyan")
                notification_text.append(f"{task_desc}...\n", style="white")
            else:
                notification_text.append(f"❌ ", style="red")
                notification_text.append(f"{agent}: ", style="cyan")
                notification_text.append(f"{task_desc}...\n", style="yellow")
                if notif.get('errors'):
                    notification_text.append(f"   Error: {notif['errors'][0][:50]}...\n", style="red dim")
        
        # Create error panel
        errors = self.get_recent_errors()
        error_text = Text()
        error_text.append("⚠️  Recent Errors\n\n", style="bold red")
        
        for error in errors:
            task_desc = error.get('task_description', 'No description')[:50]
            agent = error.get('agent_id', 'unknown')
            error_msg = error.get('errors', ['Unknown error'])[0] if error.get('errors') else 'Unknown error'
            
            error_text.append(f"• {agent}: ", style="cyan")
            error_text.append(f"{task_desc}...\n", style="yellow")
            error_text.append(f"  {error_msg[:60]}...\n\n", style="red dim")
        
        # Create completed tasks panel
        completed = self.get_completed_tasks()
        completed_text = Text()
        completed_text.append("✅ Recently Completed Tasks\n\n", style="bold green")
        
        for task in completed[:5]:
            task_desc = task.get('task_description', 'No description')[:50]
            agent = task.get('agent_id', 'unknown')
            task_type = task.get('task_type', 'UNKNOWN')
            
            completed_text.append(f"• [{task_type}] ", style="magenta")
            completed_text.append(f"{task_desc}...\n", style="white")
            completed_text.append(f"  by {agent}\n\n", style="cyan dim")
        
        # Create stats
        stats_text = Text()
        stats_text.append("📊 Statistics\n\n", style="bold yellow")
        
        total_notifications = self.redis_client.llen("lead_developer_notifications")
        total_errors = self.redis_client.llen("agent_errors")
        total_completed = self.redis_client.hlen("completed_tasks")
        unassigned = self.redis_client.llen("tasks:unassigned")
        
        stats_text.append(f"Total Notifications: {total_notifications}\n")
        stats_text.append(f"Total Errors: {total_errors}\n")
        stats_text.append(f"Completed Tasks: {total_completed}\n")
        stats_text.append(f"Unassigned Tasks: {unassigned}\n")
        
        # Create layout with proper structure
        layout = Layout()
        
        # Split layout into rows
        layout.split_column(
            Layout(name="header", size=3),
            Layout(name="main"),
            Layout(name="footer", size=4)
        )
        
        # Add header
        layout["header"].update(Panel("🚀 AI Dev Team Enhanced Monitor", style="bold white"))
        
        # Split main area into columns
        layout["main"].split_row(
            Layout(name="left"),
            Layout(name="right")
        )
        
        # Split left column
        layout["main"]["left"].split_column(
            Layout(Panel(agent_table, border_style="blue"), name="agents"),
            Layout(Panel(stats_text, border_style="yellow"), name="stats", size=8)
        )
        
        # Split right column  
        layout["main"]["right"].split_column(
            Layout(Panel(notification_text, border_style="cyan"), name="notifications"),
            Layout(Panel(error_text, border_style="red"), name="errors"),
            Layout(Panel(completed_text, border_style="green"), name="completed")
        )
        
        # Add footer
        layout["footer"].update(Panel("[yellow]Press Ctrl+C to exit[/yellow]", style="dim"))
        
        return layout
    
    def run(self):
        """Run the monitor with live updates"""
        with Live(self.create_dashboard(), refresh_per_second=1, console=self.console) as live:
            while True:
                try:
                    live.update(self.create_dashboard())
                    time.sleep(2)
                except KeyboardInterrupt:
                    break
                except Exception as e:
                    self.console.print(f"[red]Error: {e}[/red]")
                    time.sleep(5)

if __name__ == "__main__":
    monitor = EnhancedMonitor()
    console.print("[bold cyan]Starting Enhanced AI Dev Team Monitor...[/bold cyan]")
    console.print("[yellow]Press Ctrl+C to exit[/yellow]\n")
    monitor.run()