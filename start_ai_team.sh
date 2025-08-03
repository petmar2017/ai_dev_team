#!/bin/bash

# Start AI Dev Team with API-First configuration

echo "🚀 Starting AI Dev Team with API-First Configuration"
echo ""

# Check if shared staging is running
echo "📦 Checking shared staging infrastructure..."
if ! docker ps | grep -q "create_staging"; then
    echo "⚠️  Shared staging not running. Starting it now..."
    cd /Users/petermager/Downloads/code/create_staging
    make up
    cd -
    sleep 5
else
    echo "✅ Shared staging infrastructure is running"
fi

# Start Redis if not running
echo ""
echo "🔴 Starting Redis..."
if ! redis-cli ping > /dev/null 2>&1; then
    make redis-start
    sleep 2
else
    echo "✅ Redis is already running"
fi

# Activate virtual environment
echo ""
echo "🐍 Activating virtual environment..."
source venv/bin/activate

# Create initial tasks
echo ""
echo "📝 Creating initial AI Dev Team tasks..."
cat > initial_tasks.py << 'EOF'
"""Initial tasks to bootstrap the API-First project"""

from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis
import os

def create_initial_tasks():
    redis_url = os.getenv('REDIS_URL_LOCAL', 'redis://localhost:6379/1')
    redis_client = Redis.from_url(redis_url)
    task_manager = TaskManager(redis_client)
    
    # Create initial project structure tasks
    tasks = [
        {
            "task_type": TaskType.FEATURE,
            "description": "Create FastAPI project structure with /api/v1 endpoints, config management, and proper error handling",
            "priority": TaskPriority.HIGH
        },
        {
            "task_type": TaskType.FEATURE,
            "description": "Set up MCP server structure compatible with Python 3.12 and Claude Desktop integration",
            "priority": TaskPriority.HIGH
        },
        {
            "task_type": TaskType.DOCUMENTATION,
            "description": "Create README.md with project overview, API endpoints, and setup instructions",
            "priority": TaskPriority.HIGH
        },
        {
            "task_type": TaskType.INFRASTRUCTURE,
            "description": "Create comprehensive Makefile with categories: setup, dev, test, api, mcp, docker, docs",
            "priority": TaskPriority.HIGH
        },
        {
            "task_type": TaskType.TESTING,
            "description": "Set up pytest framework with unit tests, API tests, and coverage reporting",
            "priority": TaskPriority.MEDIUM
        },
        {
            "task_type": TaskType.FEATURE,
            "description": "Create Jupyter notebook for interactive API testing and documentation",
            "priority": TaskPriority.MEDIUM
        },
        {
            "task_type": TaskType.FEATURE,
            "description": "Implement health check endpoint GET /health with proper status codes",
            "priority": TaskPriority.HIGH
        },
        {
            "task_type": TaskType.FEATURE,
            "description": "Create OpenAPI documentation with examples for all endpoints",
            "priority": TaskPriority.MEDIUM
        }
    ]
    
    print("Creating initial tasks for API-First project...")
    for task in tasks:
        try:
            task_id = task_manager.create_task(**task)
            print(f"✅ Created task: {task['description'][:60]}...")
        except Exception as e:
            print(f"❌ Error creating task: {e}")

if __name__ == "__main__":
    create_initial_tasks()
EOF

python initial_tasks.py

# Start the orchestrator
echo ""
echo "🤖 Starting AI Dev Team Orchestrator..."
echo "The agents will now begin working on your API-First project!"
echo ""
echo "Monitor progress in another terminal with: make monitor"
echo ""

# Run the orchestrator
python orchestrator.py