#!/usr/bin/env python3
"""
Project Definition Template for AI Dev Team
Modify this file to define what you want the AI team to build
"""

from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis
import os
from dotenv import load_dotenv

load_dotenv()

def define_my_project():
    """Define your project requirements here"""
    
    # Connect to Redis
    redis_client = Redis.from_url(os.getenv('REDIS_URL_LOCAL', 'redis://localhost:6379/1'))
    task_manager = TaskManager(redis_client)
    
    # ========================================
    # MODIFY THIS SECTION FOR YOUR PROJECT
    # ========================================
    
    PROJECT_NAME = "My Awesome API"  # Change this
    
    # Define your project's features as tasks
    tasks = [
        # Example: Basic API Structure
        {
            "task_type": TaskType.FEATURE,
            "description": "Create a FastAPI application with basic health check endpoint at GET /health",
            "priority": TaskPriority.HIGH
        },
        
        # Example: Authentication
        {
            "task_type": TaskType.FEATURE,
            "description": "Implement user authentication with JWT tokens, including /auth/register and /auth/login endpoints",
            "priority": TaskPriority.HIGH
        },
        
        # Example: Core Feature
        {
            "task_type": TaskType.FEATURE,
            "description": "Build CRUD endpoints for [YOUR MAIN ENTITY] with proper validation and error handling",
            "priority": TaskPriority.CRITICAL
        },
        
        # Example: Database
        {
            "task_type": TaskType.FEATURE,
            "description": "Set up PostgreSQL database with SQLAlchemy models for [YOUR ENTITIES]",
            "priority": TaskPriority.HIGH
        },
        
        # Example: Testing
        {
            "task_type": TaskType.TEST,
            "description": "Create unit tests for all API endpoints with minimum 80% coverage",
            "priority": TaskPriority.MEDIUM
        },
        
        # Example: Documentation
        {
            "task_type": TaskType.DOCUMENTATION,
            "description": "Generate OpenAPI documentation for all endpoints with examples",
            "priority": TaskPriority.MEDIUM
        },
        
        # Example: MCP Integration
        {
            "task_type": TaskType.FEATURE,
            "description": "Create MCP server tools for interacting with the API from Claude Desktop",
            "priority": TaskPriority.MEDIUM
        },
        
        # ADD MORE TASKS HERE...
    ]
    
    # ========================================
    # END OF CUSTOMIZATION SECTION
    # ========================================
    
    # Create all tasks
    print(f"📋 Creating tasks for: {PROJECT_NAME}")
    print("=" * 60)
    
    created_count = 0
    for task in tasks:
        try:
            task_id = task_manager.create_task(
                task_type=task["task_type"],
                description=task["description"],
                priority=task["priority"],
                metadata={"project": PROJECT_NAME}
            )
            print(f"✅ Created: {task['description'][:60]}...")
            created_count += 1
        except Exception as e:
            print(f"❌ Error creating task: {e}")
    
    print(f"\n🎉 Successfully created {created_count} tasks!")
    print("\n🚀 Next steps:")
    print("1. Run 'make run' to start the AI Dev Team")
    print("2. Run 'make monitor' in another terminal to watch progress")
    print("3. Check the 'workspace/' directory for generated code")

if __name__ == "__main__":
    define_my_project()