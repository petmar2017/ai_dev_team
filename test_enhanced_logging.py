#!/usr/bin/env python3
"""
Test script for enhanced logging and Lead Developer notifications
"""

import os
import sys
import json
import logging
from datetime import datetime
from redis import Redis
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Setup logging with DEBUG level to see all messages
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('logs/test_enhanced_logging.log')
    ]
)

logger = logging.getLogger(__name__)

def test_notification_system():
    """Test the notification system by simulating agent notifications"""
    
    # Connect to Redis
    redis_client = Redis(
        host='localhost',
        port=6379,
        db=1,
        decode_responses=True
    )
    
    logger.info("Testing Enhanced Logging and Notification System")
    logger.info("=" * 60)
    
    # Test 1: Simulate a successful task completion with task description
    success_notification = {
        "agent_id": "fastapi_developer",
        "task_id": "test-task-001",
        "task_type": "FEATURE",
        "task_description": "Implement user authentication endpoints with JWT tokens and refresh token support",
        "timestamp": datetime.now().isoformat(),
        "success": True,
        "errors": [],
        "changes": [
            {"file": "workspace/api/auth.py", "action": "create"},
            {"file": "workspace/api/models.py", "action": "modify"}
        ]
    }
    
    redis_client.lpush("lead_developer_notifications", json.dumps(success_notification))
    logger.info(f"✅ Pushed successful task notification: {success_notification['task_id']}")
    logger.info(f"   Task: {success_notification['task_description'][:80]}...")
    
    # Test 2: Simulate a failed task with errors
    error_notification = {
        "agent_id": "mcp_server_developer",
        "task_id": "test-task-002",
        "task_type": "BUG",
        "task_description": "Fix MCP server connection issues with Claude Desktop integration",
        "timestamp": datetime.now().isoformat(),
        "success": False,
        "errors": [
            "Failed to parse JSON from Claude response",
            "Authentication error with API endpoint",
            "Database connection timeout"
        ],
        "changes": []
    }
    
    redis_client.lpush("lead_developer_notifications", json.dumps(error_notification))
    redis_client.lpush("agent_errors", json.dumps(error_notification))
    logger.warning(f"❌ Pushed error notification: {error_notification['task_id']}")
    logger.warning(f"   Task: {error_notification['task_description'][:80]}...")
    logger.warning(f"   Errors: {error_notification['errors']}")
    
    # Test 3: Check notification queue status
    notification_count = redis_client.llen("lead_developer_notifications")
    error_count = redis_client.llen("agent_errors")
    
    logger.info(f"\n📊 Queue Status:")
    logger.info(f"   Lead Developer Notifications: {notification_count}")
    logger.info(f"   Agent Errors: {error_count}")
    
    # Test 4: Simulate parsing error that should trigger warning
    parsing_error_notification = {
        "agent_id": "e2e_tester",
        "task_id": "test-task-003",
        "task_type": "TEST",
        "task_description": "Create comprehensive E2E tests for all API endpoints including edge cases",
        "timestamp": datetime.now().isoformat(),
        "success": False,
        "errors": ["Could not parse JSON from Claude response, using fallback"],
        "changes": []
    }
    
    redis_client.lpush("lead_developer_notifications", json.dumps(parsing_error_notification))
    logger.debug(f"🔍 Debug: Pushed parsing error notification for task {parsing_error_notification['task_id']}")
    
    # Test 5: Retrieve and display notifications (simulating Lead Developer check)
    logger.info(f"\n👨‍💻 Lead Developer Checking Notifications:")
    for i in range(3):
        notification_data = redis_client.lpop("lead_developer_notifications")
        if notification_data:
            notification = json.loads(notification_data)
            task_desc = notification.get('task_description', 'No description')[:60]
            status = "✅ SUCCESS" if notification.get('success') else "❌ FAILED"
            logger.info(f"   [{status}] Task {notification['task_id']}: {task_desc}...")
            if notification.get('errors'):
                for error in notification['errors']:
                    logger.warning(f"      Error: {error}")
    
    logger.info("\n✨ Test completed successfully!")
    logger.info("Check logs/test_enhanced_logging.log for detailed output")

if __name__ == "__main__":
    # Create logs directory if it doesn't exist
    os.makedirs("logs", exist_ok=True)
    
    try:
        test_notification_system()
    except Exception as e:
        logger.error(f"Test failed: {e}", exc_info=True)
        sys.exit(1)