#!/usr/bin/env python3
"""
Clean duplicate tasks from Redis queues
"""

import json
from redis import Redis
from collections import defaultdict
from rich.console import Console
from rich.table import Table

console = Console()

def find_and_remove_duplicates():
    """Find and remove duplicate tasks from all queues"""
    
    # Connect to Redis
    redis_client = Redis(host='localhost', port=6379, db=1, decode_responses=True)
    
    console.print("[bold cyan]🔍 Scanning for duplicate tasks...[/bold cyan]\n")
    
    # Get all agent queues
    agents = [
        'lead_developer',
        'fastapi_developer',
        'mcp_server_developer', 
        'make_command_builder',
        'documentation_developer',
        'e2e_tester',
        'jupyter_developer',
        'unassigned'
    ]
    
    all_duplicates = []
    task_seen = defaultdict(list)  # Track where each task appears
    
    # Scan all queues
    for agent in agents:
        queue_key = f"tasks:{agent}"
        queue_length = redis_client.llen(queue_key)
        
        if queue_length == 0:
            continue
            
        console.print(f"[yellow]Checking {agent}: {queue_length} tasks[/yellow]")
        
        # Get all tasks in this queue
        tasks = []
        for i in range(queue_length):
            task_data = redis_client.lindex(queue_key, i)
            if task_data:
                try:
                    task = json.loads(task_data)
                    tasks.append((i, task))
                    
                    # Create a unique key for this task
                    task_key = f"{task.get('type', '')}:{task.get('description', '')[:50]}"
                    task_seen[task_key].append({
                        'agent': agent,
                        'index': i,
                        'task_id': task.get('id', 'unknown'),
                        'description': task.get('description', '')[:60]
                    })
                except json.JSONDecodeError:
                    console.print(f"[red]Invalid JSON at index {i} in {agent} queue[/red]")
    
    # Find duplicates
    console.print("\n[bold]📊 Duplicate Analysis:[/bold]\n")
    
    duplicates_to_remove = []
    
    for task_key, locations in task_seen.items():
        if len(locations) > 1:
            console.print(f"[red]Duplicate found:[/red] {task_key}")
            console.print(f"  Appears {len(locations)} times:")
            
            # Keep the first occurrence, mark others for removal
            for i, loc in enumerate(locations):
                if i == 0:
                    console.print(f"  ✅ KEEP: {loc['agent']} - Task ID: {loc['task_id']}")
                else:
                    console.print(f"  ❌ REMOVE: {loc['agent']} - Task ID: {loc['task_id']}")
                    duplicates_to_remove.append(loc)
    
    if not duplicates_to_remove:
        console.print("[green]✅ No duplicate tasks found![/green]")
        return
    
    # Ask for confirmation
    console.print(f"\n[bold yellow]Found {len(duplicates_to_remove)} duplicate tasks to remove[/bold yellow]")
    confirm = console.input("Remove duplicates? (y/n): ")
    
    if confirm.lower() != 'y':
        console.print("[yellow]Cancelled[/yellow]")
        return
    
    # Remove duplicates
    console.print("\n[bold]🧹 Removing duplicates...[/bold]\n")
    
    # Group by agent for efficient removal
    by_agent = defaultdict(list)
    for dup in duplicates_to_remove:
        by_agent[dup['agent']].append(dup)
    
    for agent, dups in by_agent.items():
        queue_key = f"tasks:{agent}"
        
        # Sort by index in reverse order to remove from end first
        dups.sort(key=lambda x: x['index'], reverse=True)
        
        for dup in dups:
            # Get the task at this index
            task_data = redis_client.lindex(queue_key, dup['index'])
            if task_data:
                task = json.loads(task_data)
                if task.get('id') == dup['task_id']:
                    # Remove this specific occurrence
                    # We'll remove by value to be safe
                    redis_client.lrem(queue_key, 1, task_data)
                    console.print(f"  ❌ Removed duplicate from {agent}: {dup['description'][:40]}...")
    
    console.print(f"\n[green]✅ Removed {len(duplicates_to_remove)} duplicate tasks![/green]")
    
    # Show updated queue status
    console.print("\n[bold]📊 Updated Queue Status:[/bold]\n")
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Agent", style="cyan")
    table.add_column("Queue Size", justify="right", style="yellow")
    
    total = 0
    for agent in agents:
        queue_key = f"tasks:{agent}"
        size = redis_client.llen(queue_key)
        total += size
        table.add_row(agent.replace('_', ' ').title(), str(size))
    
    table.add_row("", "", style="dim")
    table.add_row("TOTAL", str(total), style="bold")
    
    console.print(table)

if __name__ == "__main__":
    find_and_remove_duplicates()