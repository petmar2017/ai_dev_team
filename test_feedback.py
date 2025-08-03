#!/usr/bin/env python3
"""
Test the feedback mechanism between agents and Lead Developer
"""

import json
import redis
from datetime import datetime
import time

def simulate_task_completion():
    """Simulate agents completing tasks with various outcomes"""
    r = redis.Redis(host='localhost', port=6379, db=1, decode_responses=True)
    
    print("🧪 Testing Agent Feedback Mechanism")
    print("=" * 60)
    
    # Simulate successful task completion
    print("\n1. Simulating successful task completion...")
    success_task = {
        "task_id": "test_success_001",
        "agent_id": "fastapi_developer",
        "completed_at": datetime.now().isoformat(),
        "task_type": "feature",
        "task_description": "Create API endpoint for user registration",
        "result": {
            "success": True,
            "changes": [
                {"file": "api/users.py", "action": "create"},
                {"file": "tests/test_users.py", "action": "create"}
            ],
            "errors": []
        }
    }
    
    r.hset("completed_tasks", success_task["task_id"], json.dumps(success_task))
    print("   ✅ Added successful completion to completed_tasks")
    
    # Simulate task with errors
    print("\n2. Simulating task completion with errors...")
    error_task = {
        "task_id": "test_error_001", 
        "agent_id": "e2e_tester",
        "completed_at": datetime.now().isoformat(),
        "task_type": "test",
        "task_description": "Run end-to-end tests for authentication",
        "result": {
            "success": False,
            "changes": [],
            "errors": ["Authentication endpoint returned 500", "Database connection failed"]
        }
    }
    
    r.hset("completed_tasks", error_task["task_id"], json.dumps(error_task))
    
    # Also add to error queue
    error_report = {
        "agent_id": "e2e_tester",
        "task_id": "test_error_001",
        "timestamp": datetime.now().isoformat(),
        "errors": ["Authentication endpoint returned 500", "Database connection failed"],
        "task_description": "Run end-to-end tests for authentication"
    }
    r.lpush("agent_errors", json.dumps(error_report))
    
    print("   ❌ Added failed task to completed_tasks and agent_errors")
    
    # Simulate partial success
    print("\n3. Simulating partial success...")
    partial_task = {
        "task_id": "test_partial_001",
        "agent_id": "documentation_developer",
        "completed_at": datetime.now().isoformat(),
        "task_type": "documentation",
        "task_description": "Update API documentation for all endpoints",
        "result": {
            "success": True,
            "changes": [
                {"file": "docs/API.md", "action": "modify"}
            ],
            "errors": ["Warning: 3 endpoints missing documentation"]
        }
    }
    
    r.hset("completed_tasks", partial_task["task_id"], json.dumps(partial_task))
    print("   ⚠️  Added partial success to completed_tasks")
    
    # Show current state
    print("\n" + "=" * 60)
    print("📊 Current Feedback State:")
    
    # Count completed tasks
    completed_count = r.hlen("completed_tasks")
    print(f"   Completed tasks: {completed_count}")
    
    # Count errors
    error_count = r.llen("agent_errors")
    print(f"   Error reports: {error_count}")
    
    # Calculate success rate
    all_completed = r.hgetall("completed_tasks")
    success_count = 0
    for task_id, task_data in all_completed.items():
        try:
            task = json.loads(task_data)
            if task.get('result', {}).get('success'):
                success_count += 1
        except:
            pass
    
    if completed_count > 0:
        success_rate = (success_count / completed_count) * 100
        print(f"   Success rate: {success_rate:.1f}% ({success_count}/{completed_count})")
    
    print("\n💡 Next Steps:")
    print("1. Run 'make monitor-feedback' to see the feedback dashboard")
    print("2. Run 'make agents-assign' to trigger Lead Developer")
    print("3. Watch how Lead Developer responds to the feedback")
    print("\nThe Lead Developer will now:")
    print("  • See completed tasks and avoid creating duplicates")
    print("  • Review error reports and adjust strategy")
    print("  • Track success rates and prioritize fixes")

if __name__ == "__main__":
    simulate_task_completion()