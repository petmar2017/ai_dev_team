#!/usr/bin/env python3
"""
Task Assignment Script
Assigns unassigned tasks to appropriate AI agents
"""

import json
import sys
sys.path.append('.')

from task_manager import TaskManager
from redis import Redis
import os
from dotenv import load_dotenv

load_dotenv()

def assign_ecommerce_tasks():
    """Assign ecommerce tasks to appropriate agents"""
    
    redis_client = Redis.from_url(os.getenv('REDIS_URL_LOCAL', 'redis://localhost:6379/1'))
    task_manager = TaskManager(redis_client)
    
    print("🎯 Assigning E-commerce Tasks to AI Agents")
    print("=" * 60)
    
    # Get all unassigned tasks
    unassigned_tasks = []
    while True:
        task_data = redis_client.lpop("tasks:unassigned")
        if not task_data:
            break
        unassigned_tasks.append(json.loads(task_data))
    
    print(f"Found {len(unassigned_tasks)} unassigned tasks")
    
    # Agent assignment mapping based on task content
    agent_assignments = {
        'lead_developer': ['e-commerce api', 'coordination', 'overview'],
        'fastapi_developer': ['database', 'endpoints', 'api', 'cart', 'order', 'product', 'payment', 'admin'],
        'mcp_server_developer': ['mcp', 'claude', 'integration'],
        'documentation_developer': ['documentation', 'readme', 'api docs'],
        'e2e_tester': ['test', 'e2e', 'testing'],
        'jupyter_developer': ['notebook', 'jupyter', 'analysis']
    }
    
    # Assign tasks based on content
    for task in unassigned_tasks:
        task_desc = task['description'].lower()
        task_type = task['type'].lower()
        assigned = False
        
        # Special assignment logic
        if 'e-commerce api' in task_desc and not assigned:
            # Main overview task goes to lead developer
            task_manager.assign_task(task['id'], 'lead_developer')
            print(f"✅ Assigned overview task to lead_developer: {task['description'][:50]}...")
            assigned = True
            
        elif any(keyword in task_desc for keyword in ['database', 'endpoints', 'cart', 'order', 'product', 'payment', 'admin']):
            # API and database tasks go to FastAPI developer
            task_manager.assign_task(task['id'], 'fastapi_developer')
            print(f"✅ Assigned API task to fastapi_developer: {task['description'][:50]}...")
            assigned = True
            
        elif 'test' in task_desc or task_type == 'test':
            # Testing tasks go to E2E tester
            task_manager.assign_task(task['id'], 'e2e_tester')
            print(f"✅ Assigned test task to e2e_tester: {task['description'][:50]}...")
            assigned = True
            
        elif 'redis caching' in task_desc or task_type == 'optimization':
            # Optimization tasks go to FastAPI developer (they know the codebase)
            task_manager.assign_task(task['id'], 'fastapi_developer')
            print(f"✅ Assigned optimization task to fastapi_developer: {task['description'][:50]}...")
            assigned = True
            
        elif 'security' in task_desc or task_type == 'security':
            # Security tasks go to lead developer for oversight
            task_manager.assign_task(task['id'], 'lead_developer')
            print(f"✅ Assigned security task to lead_developer: {task['description'][:50]}...")
            assigned = True
        
        # If not assigned yet, assign to lead developer as default
        if not assigned:
            task_manager.assign_task(task['id'], 'lead_developer')
            print(f"✅ Assigned default task to lead_developer: {task['description'][:50]}...")
    
    print(f"\n🎉 Successfully assigned {len(unassigned_tasks)} tasks!")
    
    # Show current assignment status
    print("\n📋 Current Task Assignment Status:")
    for agent_id in ['lead_developer', 'fastapi_developer', 'e2e_tester']:
        queue_length = redis_client.llen(f"tasks:{agent_id}")
        print(f"  {agent_id}: {queue_length} tasks")

if __name__ == "__main__":
    assign_ecommerce_tasks()