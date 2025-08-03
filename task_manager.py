#!/usr/bin/env python3
"""
Task Manager
Manages development tasks for the AI team
"""

import json
import uuid
import logging
from datetime import datetime
from typing import List, Optional, Dict
from enum import Enum
from redis import Redis

logger = logging.getLogger(__name__)

class TaskType(Enum):
    """Types of development tasks"""
    FEATURE = "feature"
    BUG = "bug"
    REFACTOR = "refactor"
    TEST = "test"
    DOCUMENTATION = "documentation"
    OPTIMIZATION = "optimization"
    SECURITY = "security"

class TaskPriority(Enum):
    """Task priority levels"""
    CRITICAL = 1
    HIGH = 2
    MEDIUM = 3
    LOW = 4
    TRIVIAL = 5

class TaskManager:
    """Manages tasks for the AI development team"""
    
    def __init__(self, redis_client: Redis):
        self.redis_client = redis_client
        
    def create_task(
        self, 
        task_type: TaskType,
        description: str,
        priority: TaskPriority = TaskPriority.MEDIUM,
        assigned_to: Optional[str] = None,
        metadata: Optional[Dict] = None,
        check_duplicate: bool = True
    ) -> str:
        """Create a new task with duplicate prevention"""
        
        # Check for duplicates if enabled
        if check_duplicate:
            duplicate_id = self._check_duplicate_task(task_type.value, description)
            if duplicate_id:
                logger.warning(f"Duplicate task detected! Existing task: {duplicate_id}")
                logger.warning(f"Description: {description[:100]}")
                return duplicate_id
        
        task_id = str(uuid.uuid4())
        
        task = {
            "id": task_id,
            "type": task_type.value,
            "description": description,
            "priority": priority.value,
            "assigned_to": assigned_to,
            "status": "pending",
            "created_at": datetime.now().isoformat(),
            "metadata": metadata or {}
        }
        
        # Store task
        self.redis_client.hset("tasks", task_id, json.dumps(task))
        
        # Add to appropriate queue
        if assigned_to:
            self.redis_client.rpush(f"tasks:{assigned_to}", json.dumps(task))
        else:
            self.redis_client.rpush("tasks:unassigned", json.dumps(task))
            
        logger.info(f"Created task {task_id}: {description}")
        return task_id
    
    def _check_duplicate_task(self, task_type: str, description: str) -> Optional[str]:
        """Check if a similar task already exists"""
        # Create a unique key for this task based on type and description
        task_key = f"{task_type}:{description[:100]}"
        
        # Check all queues for similar tasks
        agents = [
            'lead_developer', 'fastapi_developer', 'mcp_server_developer',
            'make_command_builder', 'documentation_developer', 'e2e_tester',
            'jupyter_developer', 'unassigned'
        ]
        
        for agent in agents:
            queue_key = f"tasks:{agent}"
            queue_length = self.redis_client.llen(queue_key)
            
            for i in range(queue_length):
                task_data = self.redis_client.lindex(queue_key, i)
                if task_data:
                    try:
                        task = json.loads(task_data)
                        # Check if type and description match (first 100 chars)
                        if (task.get('type') == task_type and 
                            task.get('description', '')[:100] == description[:100]):
                            return task.get('id')
                    except json.JSONDecodeError:
                        continue
        
        return None
        
    def get_task(self, task_id: str) -> Optional[Dict]:
        """Get a task by ID"""
        task_data = self.redis_client.hget("tasks", task_id)
        if task_data:
            return json.loads(task_data)
        return None
        
    def update_task_status(self, task_id: str, status: str):
        """Update task status"""
        task = self.get_task(task_id)
        if task:
            task["status"] = status
            if status == "completed":
                task["completed_at"] = datetime.now().isoformat()
            self.redis_client.hset("tasks", task_id, json.dumps(task))
            logger.info(f"Updated task {task_id} status to {status}")
            
    def assign_task(self, task_id: str, agent_id: str):
        """Assign a task to an agent"""
        task = self.get_task(task_id)
        if task:
            task["assigned_to"] = agent_id
            task["status"] = "assigned"
            self.redis_client.hset("tasks", task_id, json.dumps(task))
            
            # Add to agent's queue
            self.redis_client.rpush(f"tasks:{agent_id}", json.dumps(task))
            logger.info(f"Assigned task {task_id} to {agent_id}")
            
    def get_pending_tasks(self) -> List[Dict]:
        """Get all pending tasks"""
        tasks = []
        task_ids = self.redis_client.hkeys("tasks")
        
        for task_id in task_ids:
            task = self.get_task(task_id)
            if task and task["status"] == "pending":
                tasks.append(task)
                
        return sorted(tasks, key=lambda x: x["priority"])
        
    def get_agent_tasks(self, agent_id: str) -> List[Dict]:
        """Get all tasks assigned to an agent"""
        tasks = []
        task_ids = self.redis_client.hkeys("tasks")
        
        for task_id in task_ids:
            task = self.get_task(task_id)
            if task and task.get("assigned_to") == agent_id:
                tasks.append(task)
                
        return tasks
    
    def clear_all_queues(self) -> None:
        """Clear all Redis task queues and reset the system"""
        logger.info("Clearing all Redis task queues...")
        
        # Clear all task queues
        agent_queues = [
            "tasks:unassigned", 
            "tasks:lead_developer",
            "tasks:fastapi_developer", 
            "tasks:mcp_server_developer",
            "tasks:make_command_builder",
            "tasks:documentation_developer",
            "tasks:e2e_tester", 
            "tasks:jupyter_developer"
        ]
        
        for queue in agent_queues:
            deleted = self.redis_client.delete(queue)
            if deleted:
                logger.info(f"Cleared queue: {queue}")
        
        # Clear task hash
        deleted_tasks = self.redis_client.delete("tasks")
        if deleted_tasks:
            logger.info(f"Cleared tasks hash with {deleted_tasks} entries")
            
        # Clear completed tasks (handle both hash and list types)
        completed_type = self.redis_client.type("completed_tasks")
        if completed_type in ["hash", "list"]:
            deleted_completed = self.redis_client.delete("completed_tasks")
            if deleted_completed:
                logger.info(f"Cleared completed_tasks ({completed_type}) with entries")
            
        logger.info("✅ All Redis queues cleared successfully")
    
    def get_queue_status(self) -> Dict:
        """Get status of all queues"""
        status = {}
        
        # Check all agent queues
        agent_queues = [
            "tasks:unassigned", 
            "tasks:lead_developer",
            "tasks:fastapi_developer", 
            "tasks:mcp_server_developer",
            "tasks:make_command_builder",
            "tasks:documentation_developer",
            "tasks:e2e_tester", 
            "tasks:jupyter_developer"
        ]
        
        for queue in agent_queues:
            count = self.redis_client.llen(queue)
            status[queue] = count
            
        # Check main hashes
        status["tasks_hash"] = self.redis_client.hlen("tasks")
        
        # Check completed_tasks (could be hash or list)
        completed_type = self.redis_client.type("completed_tasks")
        if completed_type == "hash":
            status["completed_tasks"] = self.redis_client.hlen("completed_tasks")
        elif completed_type == "list":
            status["completed_tasks"] = self.redis_client.llen("completed_tasks")
        else:
            status["completed_tasks"] = 0
        
        return status
