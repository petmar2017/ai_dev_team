#!/usr/bin/env python3
"""
Example: How to use the AI Dev Team
"""

import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from redis import Redis

# Add parent directory to path
import sys
sys.path.insert(0, str(Path(__file__).parent))

from task_manager import TaskManager, TaskType, TaskPriority
from orchestrator import AIDevTeamOrchestrator

# Load environment variables
load_dotenv()

async def main():
    """Example of creating tasks and running the AI team"""
    
    # Setup Redis connection
    redis_client = Redis(host='localhost', port=6379, decode_responses=True)
    
    # Create task manager
    task_manager = TaskManager(redis_client)
    
    # Create some example tasks
    print("Creating example tasks...")
    
    # Feature task
    task_manager.create_task(
        task_type=TaskType.FEATURE,
        description="Create a REST API endpoint for user authentication with JWT tokens",
        priority=TaskPriority.HIGH
    )
    
    # Bug fix task
    task_manager.create_task(
        task_type=TaskType.BUG,
        description="Fix the database connection timeout issue in production",
        priority=TaskPriority.CRITICAL
    )
    
    # Test task
    task_manager.create_task(
        task_type=TaskType.TEST,
        description="Write unit tests for the payment processing module",
        priority=TaskPriority.MEDIUM
    )
    
    # Documentation task
    task_manager.create_task(
        task_type=TaskType.DOCUMENTATION,
        description="Update API documentation with new endpoints",
        priority=TaskPriority.LOW
    )
    
    print("Tasks created successfully!")
    print("\nYou can now run the orchestrator with: python orchestrator.py")
    
    # Optional: Start the orchestrator directly
    # orchestrator = AIDevTeamOrchestrator()
    # await orchestrator.start()

if __name__ == "__main__":
    asyncio.run(main())
