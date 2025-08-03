#!/usr/bin/env python3
"""
Create Task Assignment Task for Lead Developer
Give the Lead Developer a special task to assign all unassigned tasks
"""

import sys
sys.path.append('.')

from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis
import os
from dotenv import load_dotenv

load_dotenv()

def create_assignment_task():
    """Create a task for the Lead Developer to assign all tasks"""
    
    redis_client = Redis.from_url(os.getenv('REDIS_URL_LOCAL', 'redis://localhost:6379/1'))
    task_manager = TaskManager(redis_client)
    
    print("👨‍💼 Creating Task Assignment Task for Lead Developer")
    print("=" * 60)
    
    # Create a high-priority task for the Lead Developer to assign tasks
    assignment_task = task_manager.create_task(
        TaskType.FEATURE,
        """URGENT: Assign all unassigned e-commerce project tasks to appropriate team members.

There are currently 10 unassigned tasks in the queue that need to be distributed:

Task Assignment Guidelines:
- FastAPI Developer: Database design, API endpoints, cart functionality, orders, payments, admin features
- E2E Tester: Testing tasks and quality assurance
- Lead Developer (yourself): Coordination, security, and oversight tasks

Steps to complete:
1. Review all unassigned tasks in Redis queue 'tasks:unassigned'
2. Assign each task to the most appropriate agent based on their specialization
3. Use the task_manager.assign_task(task_id, agent_id) method
4. Ensure all team members have work to start building the e-commerce platform

Available agents: lead_developer, fastapi_developer, e2e_tester, mcp_server_developer, documentation_developer, jupyter_developer

This is critical to get the team started on the e-commerce project!""",
        TaskPriority.CRITICAL,
        assigned_to="lead_developer"
    )
    
    print(f"✅ Created assignment task {assignment_task} for Lead Developer")
    print("\nThe Lead Developer should now:")
    print("1. See this urgent task in their queue")
    print("2. Review and assign all unassigned tasks")
    print("3. Get the team started on the e-commerce project")

if __name__ == "__main__":
    create_assignment_task()