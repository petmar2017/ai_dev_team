#!/usr/bin/env python3
"""
Monitor agent feedback and task completion
Shows how Lead Developer is tracking progress
"""

import json
import redis
import time
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.panel import Panel
from rich.layout import Layout

console = Console()

def get_redis_client():
    """Get Redis client"""
    return redis.Redis(host='localhost', port=6379, db=1, decode_responses=True)

def format_time(iso_time):
    """Format ISO time to readable format"""
    if not iso_time:
        return "N/A"
    try:
        dt = datetime.fromisoformat(iso_time)
        return dt.strftime("%H:%M:%S")
    except:
        return iso_time[:19] if len(iso_time) > 19 else iso_time

def create_dashboard():
    """Create monitoring dashboard"""
    r = get_redis_client()
    
    # Create layout
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="main"),
        Layout(name="footer", size=3)
    )
    
    layout["main"].split_row(
        Layout(name="queues"),
        Layout(name="feedback")
    )
    
    # Header
    layout["header"] = Panel(
        "[bold green]🤖 AI Agent Feedback Monitor[/bold green]\n"
        "[yellow]Tracking task completion and agent feedback[/yellow]",
        border_style="green"
    )
    
    # Queue Status Table
    queue_table = Table(title="📋 Task Queue Status", show_header=True, header_style="bold magenta")
    queue_table.add_column("Queue", style="cyan", width=20)
    queue_table.add_column("Count", justify="right", style="yellow")
    
    queues = [
        "tasks:unassigned",
        "tasks:lead_developer", 
        "tasks:fastapi_developer",
        "tasks:mcp_server_developer",
        "tasks:documentation_developer",
        "tasks:e2e_tester",
        "tasks:jupyter_developer"
    ]
    
    total_tasks = 0
    for queue in queues:
        count = r.llen(queue)
        total_tasks += count
        queue_name = queue.replace("tasks:", "").replace("_", " ").title()
        queue_table.add_row(queue_name, str(count))
    
    queue_table.add_row("─" * 20, "─" * 5, style="dim")
    queue_table.add_row("[bold]Total Active", f"[bold]{total_tasks}")
    
    # Completed Tasks Count
    completed_count = r.hlen("completed_tasks")
    queue_table.add_row("[green]Completed", f"[green]{completed_count}")
    
    layout["queues"] = Panel(queue_table, border_style="blue")
    
    # Feedback Panel
    feedback_content = []
    
    # Recent Completions
    feedback_content.append("[bold cyan]📊 Recent Completions:[/bold cyan]")
    all_completed = r.hgetall("completed_tasks")
    
    if all_completed:
        completions = []
        for task_id, task_data in all_completed.items():
            try:
                task_info = json.loads(task_data)
                completions.append(task_info)
            except:
                pass
        
        # Sort by completion time
        completions.sort(key=lambda x: x.get('completed_at', ''), reverse=True)
        
        # Show last 5
        for task in completions[:5]:
            agent = task.get('agent_id', 'unknown')
            task_id = task.get('task_id', 'unknown')
            time_str = format_time(task.get('completed_at'))
            result = task.get('result', {})
            success = "✅" if result.get('success') else "❌"
            
            feedback_content.append(
                f"  {success} [{time_str}] {agent}: Task {task_id[:8]}..."
            )
    else:
        feedback_content.append("  [dim]No completed tasks yet[/dim]")
    
    feedback_content.append("")
    
    # Error Queue
    feedback_content.append("[bold red]⚠️ Recent Errors:[/bold red]")
    error_count = r.llen("agent_errors")
    
    if error_count > 0:
        for i in range(min(error_count, 5)):
            error_data = r.lindex("agent_errors", i)
            if error_data:
                try:
                    error = json.loads(error_data)
                    agent = error.get('agent_id', 'unknown')
                    task_id = error.get('task_id', 'unknown')
                    errors = error.get('errors', [])
                    error_msg = errors[0] if errors else "Unknown error"
                    
                    feedback_content.append(
                        f"  ❌ {agent}: {error_msg[:50]}..."
                    )
                except:
                    pass
    else:
        feedback_content.append("  [dim]No errors reported[/dim]")
    
    feedback_content.append("")
    
    # Success Rate
    if all_completed:
        success_count = sum(1 for t in completions if t.get('result', {}).get('success'))
        total_completed = len(completions)
        success_rate = (success_count / total_completed * 100) if total_completed > 0 else 0
        
        feedback_content.append("[bold yellow]📈 Success Metrics:[/bold yellow]")
        feedback_content.append(f"  Success Rate: {success_rate:.1f}% ({success_count}/{total_completed})")
        feedback_content.append(f"  Total Completed: {completed_count}")
        feedback_content.append(f"  Active Tasks: {total_tasks}")
    
    layout["feedback"] = Panel(
        "\n".join(feedback_content),
        title="🔄 Agent Feedback",
        border_style="yellow"
    )
    
    # Footer
    layout["footer"] = Panel(
        "[dim]Press Ctrl+C to exit | Updates every 2 seconds[/dim]",
        border_style="dim"
    )
    
    return layout

def main():
    """Main monitoring loop"""
    console.print("[bold green]Starting Feedback Monitor...[/bold green]")
    console.print("[yellow]This shows how the Lead Developer tracks task completion and errors[/yellow]\n")
    
    try:
        with Live(create_dashboard(), refresh_per_second=0.5, console=console) as live:
            while True:
                time.sleep(2)
                live.update(create_dashboard())
    except KeyboardInterrupt:
        console.print("\n[yellow]Monitor stopped[/yellow]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")

if __name__ == "__main__":
    main()