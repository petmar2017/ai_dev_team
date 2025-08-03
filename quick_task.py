#!/usr/bin/env python3
"""
Quick Task Creator for AI Dev Team
Simple interactive script to add tasks quickly
"""

from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis
import os
from dotenv import load_dotenv

load_dotenv()

def quick_add_task():
    """Quickly add a single task"""
    
    redis_client = Redis.from_url(os.getenv('REDIS_URL_LOCAL', 'redis://localhost:6379/1'))
    task_manager = TaskManager(redis_client)
    
    print("🚀 Quick Task Creator")
    print("=" * 40)
    
    # Get task description
    print("\nWhat do you want the AI team to build?")
    description = input("> ")
    
    # Get task type
    print("\nTask type:")
    print("1. Feature (new functionality)")
    print("2. Bug fix")
    print("3. Test")
    print("4. Documentation")
    print("5. Optimization")
    
    type_choice = input("Choose (1-5) [1]: ") or "1"
    task_types = {
        "1": TaskType.FEATURE,
        "2": TaskType.BUG,
        "3": TaskType.TEST,
        "4": TaskType.DOCUMENTATION,
        "5": TaskType.OPTIMIZATION
    }
    task_type = task_types.get(type_choice, TaskType.FEATURE)
    
    # Get priority
    print("\nPriority:")
    print("1. Critical (do first)")
    print("2. High")
    print("3. Medium")
    print("4. Low")
    
    priority_choice = input("Choose (1-4) [2]: ") or "2"
    priorities = {
        "1": TaskPriority.CRITICAL,
        "2": TaskPriority.HIGH,
        "3": TaskPriority.MEDIUM,
        "4": TaskPriority.LOW
    }
    priority = priorities.get(priority_choice, TaskPriority.HIGH)
    
    # Create the task
    try:
        task_id = task_manager.create_task(
            task_type=task_type,
            description=description,
            priority=priority
        )
        print(f"\n✅ Task created successfully!")
        print(f"Task ID: {task_id}")
        
        # Ask if they want to add more
        add_more = input("\nAdd another task? (y/n) [n]: ")
        if add_more.lower() == 'y':
            print()
            quick_add_task()
        else:
            print("\n🎉 Done! Run 'make run' to start the AI team.")
            
    except Exception as e:
        print(f"\n❌ Error creating task: {e}")

if __name__ == "__main__":
    quick_add_task()