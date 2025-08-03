#!/usr/bin/env python3
"""
Create initial tasks for the AI Dev Team to start working
"""

from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis
import os
from dotenv import load_dotenv

load_dotenv()

def create_initial_tasks():
    """Create a set of initial tasks to bootstrap the AI Dev Team"""
    
    redis_client = Redis.from_url(os.getenv('REDIS_URL_LOCAL', 'redis://localhost:6379/1'))
    task_manager = TaskManager(redis_client)
    
    print("🚀 Creating Initial Tasks for AI Dev Team")
    print("=" * 60)
    
    # Task 1: Create the main API structure
    task_id1 = task_manager.create_task(
        TaskType.FEATURE,
        """Create the initial FastAPI application structure with:
        - Main application file (main.py)
        - Basic health check endpoint (/health)
        - API version endpoint (/api/v1/version)
        - Proper project structure (api/, models/, services/, tests/)
        - Requirements.txt with FastAPI dependencies""",
        TaskPriority.CRITICAL
    )
    print(f"✅ Created task: Initial API Structure (ID: {task_id1})")
    
    # Task 2: Setup database models
    task_id2 = task_manager.create_task(
        TaskType.FEATURE,
        """Design and implement SQLAlchemy database models for:
        - User model with authentication fields
        - Product model with basic e-commerce fields
        - Order model with relationships
        - Use Alembic for migrations""",
        TaskPriority.HIGH
    )
    print(f"✅ Created task: Database Models (ID: {task_id2})")
    
    # Task 3: Create MCP server
    task_id3 = task_manager.create_task(
        TaskType.FEATURE,
        """Implement MCP (Model Context Protocol) server for Claude Desktop:
        - Basic MCP server structure
        - Tool definitions for API interaction
        - Proper error handling
        - Configuration for Claude Desktop integration""",
        TaskPriority.HIGH
    )
    print(f"✅ Created task: MCP Server (ID: {task_id3})")
    
    # Task 4: Setup comprehensive Makefile
    task_id4 = task_manager.create_task(
        TaskType.FEATURE,
        """Create comprehensive Makefile with commands for:
        - Development setup (install, configure)
        - Running services (api, mcp, tests)
        - Docker operations
        - Database migrations
        - Code quality (lint, format)""",
        TaskPriority.MEDIUM
    )
    print(f"✅ Created task: Makefile Commands (ID: {task_id4})")
    
    # Task 5: Create documentation
    task_id5 = task_manager.create_task(
        TaskType.DOCUMENTATION,
        """Create comprehensive documentation:
        - README.md with project overview and quickstart
        - API.md with endpoint documentation
        - ARCHITECTURE.md with system design
        - CONTRIBUTING.md with development guidelines""",
        TaskPriority.MEDIUM
    )
    print(f"✅ Created task: Documentation (ID: {task_id5})")
    
    # Task 6: Setup testing framework
    task_id6 = task_manager.create_task(
        TaskType.TEST,
        """Setup comprehensive testing:
        - Unit tests with pytest
        - Integration tests for API endpoints
        - E2E tests with test client
        - Test coverage configuration (target 80%)""",
        TaskPriority.HIGH
    )
    print(f"✅ Created task: Testing Framework (ID: {task_id6})")
    
    # Task 7: Create Jupyter notebooks
    task_id7 = task_manager.create_task(
        TaskType.FEATURE,
        """Create Jupyter notebooks for:
        - API testing and demonstration
        - Data analysis examples
        - Interactive documentation
        - Tutorial notebooks for new developers""",
        TaskPriority.LOW
    )
    print(f"✅ Created task: Jupyter Notebooks (ID: {task_id7})")
    
    # Task 8: Implement authentication
    task_id8 = task_manager.create_task(
        TaskType.FEATURE,
        """Implement JWT authentication:
        - User registration endpoint
        - Login endpoint with JWT token generation
        - Protected route middleware
        - Password hashing with bcrypt""",
        TaskPriority.CRITICAL
    )
    print(f"✅ Created task: Authentication System (ID: {task_id8})")
    
    print("\n" + "=" * 60)
    print("📊 Task Summary:")
    
    # Get queue status
    status = task_manager.get_queue_status()
    print(f"  Unassigned tasks: {status.get('tasks:unassigned', 0)}")
    print(f"  Total tasks created: 8")
    print("\n💡 Next steps:")
    print("  1. Run 'make agents-assign' to trigger Lead Developer")
    print("  2. Run 'make monitor' to watch agent activity")
    print("  3. Run 'make tmux-attach AGENT=lead_developer' to watch Lead")

if __name__ == "__main__":
    create_initial_tasks()