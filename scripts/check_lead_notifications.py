#!/usr/bin/env python3
"""
Quick check of Lead Developer notifications
"""

import json
from redis import Redis
from rich.console import Console
from rich.table import Table

console = Console()

def check_notifications():
    """Check and display Lead Developer notifications"""
    try:
        # Connect to Redis
        r = Redis(host='localhost', port=6379, db=1, decode_responses=True)
        
        # Create table
        table = Table(title="📬 Lead Developer Notifications", show_header=True, header_style="bold magenta")
        table.add_column("Status", width=8, justify="center")
        table.add_column("Agent", style="cyan", width=20)
        table.add_column("Task Description", style="white")
        
        # Get notifications
        found_any = False
        for i in range(10):
            n = r.lindex('lead_developer_notifications', i)
            if not n:
                break
                
            found_any = True
            d = json.loads(n)
            status = "✅" if d.get('success') else "❌"
            agent = d.get('agent_id', 'unknown')
            desc = d.get('task_description', 'No description')[:60] + "..."
            
            table.add_row(status, agent, desc)
        
        if found_any:
            console.print(table)
        else:
            console.print("[yellow]No notifications found in queue[/yellow]")
        
        # Show queue stats
        total = r.llen('lead_developer_notifications')
        errors = r.llen('agent_errors')
        console.print(f"\n📊 Queue Stats: {total} notifications, {errors} errors")
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        console.print("[yellow]Make sure Redis is running: make redis-start[/yellow]")

if __name__ == "__main__":
    check_notifications()