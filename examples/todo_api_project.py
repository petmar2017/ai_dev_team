#!/usr/bin/env python3
"""
Example: Todo List API Project
A complete example of defining a real project for the AI Dev Team
"""

from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis
import os
from dotenv import load_dotenv

load_dotenv()

def create_todo_api_project():
    """Create a complete Todo List API project"""
    
    redis_client = Redis.from_url(os.getenv('REDIS_URL_LOCAL', 'redis://localhost:6379/1'))
    task_manager = TaskManager(redis_client)
    
    print("📋 Creating Todo List API Project")
    print("=" * 60)
    
    # Project overview task
    task_manager.create_task(
        TaskType.FEATURE,
        """Create a Todo List API with the following features:
        - User authentication (register, login, logout)
        - Todo CRUD operations (create, read, update, delete)
        - Todo lists/categories
        - Due dates and priorities
        - Search and filtering
        - Share lists with other users""",
        TaskPriority.CRITICAL
    )
    
    # Database design
    task_manager.create_task(
        TaskType.FEATURE,
        """Design PostgreSQL database schema with tables:
        - users (id, email, password_hash, created_at)
        - todo_lists (id, user_id, name, description, shared_with)
        - todos (id, list_id, title, description, due_date, priority, completed)
        - list_shares (id, list_id, user_id, permission)""",
        TaskPriority.CRITICAL
    )
    
    # API endpoints
    task_manager.create_task(
        TaskType.FEATURE,
        """Implement authentication endpoints:
        - POST /api/v1/auth/register
        - POST /api/v1/auth/login
        - POST /api/v1/auth/logout
        - GET /api/v1/auth/me
        - POST /api/v1/auth/refresh""",
        TaskPriority.HIGH
    )
    
    task_manager.create_task(
        TaskType.FEATURE,
        """Implement todo list endpoints:
        - GET /api/v1/lists (get user's lists)
        - POST /api/v1/lists (create new list)
        - GET /api/v1/lists/{id}
        - PUT /api/v1/lists/{id}
        - DELETE /api/v1/lists/{id}
        - POST /api/v1/lists/{id}/share (share with user)""",
        TaskPriority.HIGH
    )
    
    task_manager.create_task(
        TaskType.FEATURE,
        """Implement todo item endpoints:
        - GET /api/v1/lists/{list_id}/todos
        - POST /api/v1/lists/{list_id}/todos
        - GET /api/v1/todos/{id}
        - PUT /api/v1/todos/{id}
        - DELETE /api/v1/todos/{id}
        - PATCH /api/v1/todos/{id}/complete""",
        TaskPriority.HIGH
    )
    
    task_manager.create_task(
        TaskType.FEATURE,
        "Add search endpoint GET /api/v1/todos/search with query parameters for filtering by status, priority, due date",
        TaskPriority.MEDIUM
    )
    
    # Testing
    task_manager.create_task(
        TaskType.TEST,
        "Write comprehensive unit tests for all endpoints with pytest, achieving 80%+ coverage",
        TaskPriority.HIGH
    )
    
    task_manager.create_task(
        TaskType.TEST,
        "Create integration tests for complete user workflows: register, login, create list, add todos, share list",
        TaskPriority.MEDIUM
    )
    
    # MCP Integration
    task_manager.create_task(
        TaskType.FEATURE,
        """Create MCP server with tools:
        - create_todo(title, description, list_id, due_date)
        - list_todos(list_id, filter)
        - complete_todo(todo_id)
        - create_list(name, description)""",
        TaskPriority.MEDIUM
    )
    
    # Documentation
    task_manager.create_task(
        TaskType.DOCUMENTATION,
        "Generate complete OpenAPI documentation with request/response examples for all endpoints",
        TaskPriority.MEDIUM
    )
    
    task_manager.create_task(
        TaskType.DOCUMENTATION,
        "Create API usage guide with curl examples and common workflows",
        TaskPriority.LOW
    )
    
    # Infrastructure
    task_manager.create_task(
        TaskType.FEATURE,
        "Create Docker Compose setup with FastAPI, PostgreSQL, Redis, and pgAdmin for development",
        TaskPriority.MEDIUM
    )
    
    task_manager.create_task(
        TaskType.FEATURE,
        "Add GitHub Actions CI/CD pipeline for automated testing and deployment",
        TaskPriority.LOW
    )
    
    print("\n✅ Todo List API project created!")
    print("\nThe AI team will build:")
    print("- FastAPI backend with authentication")
    print("- PostgreSQL database with proper schema")
    print("- Complete CRUD operations for todos")
    print("- List sharing functionality")
    print("- Search and filtering")
    print("- MCP server for Claude Desktop")
    print("- Comprehensive tests")
    print("- Docker deployment")
    print("\nRun 'make run' to start development!")

if __name__ == "__main__":
    create_todo_api_project()