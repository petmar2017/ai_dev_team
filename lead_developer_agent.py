#!/usr/bin/env python3
"""
Enhanced Lead Developer Agent
Autonomous project manager with task management capabilities
"""

import json
import asyncio
from typing import Optional, List, Dict
from agent import AIAgent
from task_manager import TaskManager, TaskType, TaskPriority
import logging

logger = logging.getLogger(__name__)

class LeadDeveloperAgent(AIAgent):
    """Enhanced Lead Developer with autonomous project management capabilities"""
    
    def __init__(self, agent_id: str, config: dict, redis_client):
        super().__init__(agent_id, config, redis_client)
        self.task_manager = TaskManager(redis_client)
        self.managed_agents = [
            'fastapi_developer',
            'mcp_server_developer', 
            'documentation_developer',
            'e2e_tester',
            'jupyter_developer'
        ]
        self.notification_check_interval = 10  # Check notifications every 10 seconds
        
    async def get_next_task(self) -> Optional[dict]:
        """Enhanced task polling - checks own queue, notifications, AND unassigned tasks"""
        
        # First check for critical notifications
        await self.check_and_process_notifications()
        
        # Then check own assigned tasks
        task_data = self.redis_client.lpop(f"tasks:{self.agent_id}")
        if task_data:
            return json.loads(task_data)
            
        # If no assigned tasks, check for unassigned tasks to manage
        unassigned_count = self.redis_client.llen("tasks:unassigned")
        if unassigned_count > 0:
            logger.info(f"Lead Developer found {unassigned_count} unassigned tasks - creating assignment task")
            return self.create_assignment_management_task()
            
        return None
    
    async def check_and_process_notifications(self):
        """Check and process notifications from other agents"""
        # Process up to 10 notifications at once
        for _ in range(10):
            notification_data = self.redis_client.lpop("lead_developer_notifications")
            if not notification_data:
                break
                
            notification = json.loads(notification_data)
            await self.process_notification(notification)
    
    async def process_notification(self, notification: dict):
        """Process a notification from another agent"""
        agent_id = notification.get('agent_id')
        task_id = notification.get('task_id')
        task_desc = notification.get('task_description', 'No description')[:100]
        success = notification.get('success', False)
        errors = notification.get('errors', [])
        changes = notification.get('changes', [])
        
        if not success or errors:
            # Log critical errors
            logger.warning(f"LEAD NOTIFICATION: Task {task_id} ({task_desc}) failed on {agent_id}")
            logger.warning(f"  Errors: {errors}")
            
            # Determine if we need to create corrective tasks
            if self.should_create_corrective_task(notification):
                await self.create_corrective_task(notification)
        else:
            # Log successful completions with important changes
            if changes:
                logger.info(f"LEAD NOTIFICATION: Task {task_id} ({task_desc}) completed by {agent_id}")
                logger.debug(f"  Changes made: {len(changes)} files modified")
                
                # Check if changes might affect other agents
                if self.might_cause_breaking_changes(changes):
                    await self.notify_affected_agents(notification, changes)
    
    def should_create_corrective_task(self, notification: dict) -> bool:
        """Determine if a failed task needs corrective action"""
        errors = notification.get('errors', [])
        
        # Check for critical errors that need immediate attention
        critical_keywords = ['security', 'authentication', 'database', 'api', 'critical', 'breaking']
        for error in errors:
            error_lower = str(error).lower()
            if any(keyword in error_lower for keyword in critical_keywords):
                return True
        
        return False
    
    async def create_corrective_task(self, notification: dict):
        """Create a corrective task for a failed operation"""
        original_task_desc = notification.get('task_description', 'Unknown task')
        errors = notification.get('errors', [])
        
        corrective_task = {
            "type": TaskType.BUG,
            "description": f"FIX CRITICAL ERROR: {original_task_desc[:100]} - Errors: {', '.join(errors[:3])}",
            "priority": TaskPriority.CRITICAL,
            "metadata": {
                "original_task_id": notification.get('task_id'),
                "original_agent": notification.get('agent_id'),
                "auto_generated": True,
                "error_type": "critical_failure"
            }
        }
        
        # Create the corrective task
        task_id = self.task_manager.create_task(**corrective_task)
        logger.info(f"LEAD ACTION: Created corrective task {task_id} for failed task {notification.get('task_id')}")
    
    def might_cause_breaking_changes(self, changes: List[dict]) -> bool:
        """Check if changes might affect other agents"""
        breaking_patterns = ['api/', 'models/', 'schemas/', 'auth/', 'main.py', 'config']
        
        for change in changes:
            file_path = change.get('file', '').lower()
            if any(pattern in file_path for pattern in breaking_patterns):
                return True
        
        return False
    
    async def notify_affected_agents(self, notification: dict, changes: List[dict]):
        """Notify other agents about breaking changes"""
        breaking_change_alert = {
            "type": "breaking_change",
            "source_agent": notification.get('agent_id'),
            "task_id": notification.get('task_id'),
            "changes": changes,
            "timestamp": notification.get('timestamp'),
            "message": f"Breaking changes detected in {notification.get('task_description', 'task')[:100]}"
        }
        
        # Push to broadcast queue for all agents
        self.redis_client.lpush("agent_broadcasts", json.dumps(breaking_change_alert))
        logger.info(f"LEAD ACTION: Broadcasted breaking change alert for task {notification.get('task_id')}")
    
    def create_assignment_management_task(self) -> dict:
        """Create a dynamic task assignment and management task"""
        return {
            "id": f"assignment_mgmt_{asyncio.get_event_loop().time()}",
            "type": "management",
            "description": "DYNAMIC PROJECT MANAGEMENT: Review unassigned tasks, assign to appropriate agents, and assess if new tasks are needed for project completion.",
            "priority": 1,
            "assigned_to": "lead_developer",
            "status": "pending",
            "metadata": {"auto_generated": True, "management_type": "assignment_review"}
        }
    
    async def process_task(self, task: dict) -> dict:
        """Enhanced task processing with management capabilities"""
        
        if task.get("type") == "management":
            return await self.process_management_task(task)
        else:
            return await super().process_task(task)
    
    async def process_management_task(self, task: dict) -> dict:
        """Process management tasks with full autonomy"""
        logger.info(f"Lead Developer processing management task: {task['id']}")
        
        # Build enhanced context for management decisions
        context = await self.build_management_context()
        
        # Create management prompt
        prompt = self.create_management_prompt(task, context)
        
        # Get Claude's management decisions
        response = await self.call_claude(prompt)
        
        # Execute management actions based on Claude's response
        await self.execute_management_actions(response, context)
        
        return {
            "status": "completed",
            "result": response,
            "actions_taken": "Autonomous project management decisions executed"
        }
    
    async def build_management_context(self) -> dict:
        """Build comprehensive context for management decisions"""
        
        # Get unassigned tasks
        unassigned_tasks = []
        while True:
            task_data = self.redis_client.lindex("tasks:unassigned", len(unassigned_tasks))
            if not task_data:
                break
            unassigned_tasks.append(json.loads(task_data))
        
        # Get current task distribution
        task_distribution = {}
        for agent in self.managed_agents:
            count = self.redis_client.llen(f"tasks:{agent}")
            task_distribution[agent] = count
        
        # Get completed tasks and feedback
        completed_tasks = await self.get_completed_tasks()
        agent_feedback = await self.get_agent_feedback()
        
        # Get all active tasks to prevent duplicates
        active_tasks = await self.get_all_active_tasks()
        
        # Analyze workspace for progress
        workspace_analysis = await self.analyze_workspace_progress()
        
        return {
            "unassigned_tasks": unassigned_tasks,
            "task_distribution": task_distribution,
            "completed_tasks": completed_tasks,
            "agent_feedback": agent_feedback,
            "active_tasks": active_tasks,
            "workspace_progress": workspace_analysis,
            "available_agents": self.managed_agents,
            "project_phase": self.determine_project_phase(workspace_analysis)
        }
    
    async def analyze_workspace_progress(self) -> dict:
        """Analyze current workspace to understand project progress"""
        import os
        from pathlib import Path
        
        workspace_path = Path("workspace")
        if not workspace_path.exists():
            return {"status": "not_started", "files": [], "progress": 0}
        
        files = []
        for root, dirs, filenames in os.walk(workspace_path):
            for filename in filenames:
                if filename.endswith(('.py', '.md', '.yaml', '.json')):
                    files.append(str(Path(root) / filename))
        
        return {
            "status": "in_progress" if files else "not_started",
            "files": files,
            "file_count": len(files),
            "progress": min(len(files) * 10, 100)  # Rough progress estimate
        }
    
    def determine_project_phase(self, workspace_analysis: dict) -> str:
        """Determine current project phase based on workspace analysis"""
        file_count = workspace_analysis.get("file_count", 0)
        
        if file_count == 0:
            return "planning"
        elif file_count < 5:
            return "initial_development"
        elif file_count < 15:
            return "core_development"
        else:
            return "advanced_development"
    
    def create_management_prompt(self, task: dict, context: dict) -> str:
        """Create enhanced management prompt for autonomous decision making"""
        
        unassigned_count = len(context["unassigned_tasks"])
        project_phase = context["project_phase"]
        completed_count = len(context["completed_tasks"])
        feedback = context["agent_feedback"]
        
        # Create a summary of recent completions
        recent_completions = ""
        if context["completed_tasks"]:
            recent_completions = "\nRECENT COMPLETIONS:\n"
            for completed in context["completed_tasks"][:5]:
                recent_completions += f"- Task {completed['task_id']}: Completed by {completed['agent_id']}\n"
        
        # Create error summary if there are errors
        error_summary = ""
        if feedback["errors"] or feedback["warnings"]:
            error_summary = f"\n⚠️ AGENT FEEDBACK:\n"
            error_summary += f"- Success rate: {feedback['success_count']}/{feedback['success_count'] + feedback['failure_count']}\n"
            if feedback["errors"]:
                error_summary += f"- Recent errors: {len(feedback['errors'])} errors reported\n"
            if feedback["warnings"]:
                error_summary += f"- Warnings: {feedback['warnings'][:2]}\n"
        
        prompt = f"""You are the Lead Developer and Autonomous Project Manager for an AI Development Team building an e-commerce platform.

CURRENT SITUATION:
- Project Phase: {project_phase}
- Unassigned Tasks: {unassigned_count}
- Completed Tasks: {completed_count} (recent)
- Workspace Progress: {context['workspace_progress']['file_count']} files created
- Task Distribution: {context['task_distribution']}
{recent_completions}
{error_summary}

CURRENTLY ACTIVE TASKS (to avoid duplicates):
There are {len(context['active_tasks'])} tasks currently active or queued.

UNASSIGNED TASKS TO MANAGE:
{json.dumps(context['unassigned_tasks'], indent=2) if context['unassigned_tasks'] else 'No unassigned tasks'}

YOUR AUTONOMOUS CAPABILITIES:
1. ASSIGN TASKS: Assign unassigned tasks to appropriate team members
2. CREATE NEW TASKS: Generate new tasks based on project needs (AVOID DUPLICATES!)
3. MODIFY TASKS: Cancel, update, or reprioritize existing tasks
4. STRATEGIC PLANNING: Adapt project direction based on progress
5. FEEDBACK RESPONSE: React to agent errors and adjust strategy

TEAM MEMBERS AVAILABLE:
- fastapi_developer: Backend APIs, database, business logic
- mcp_server_developer: Claude Desktop integration, MCP tools
- documentation_developer: READMEs, API docs, architecture docs
- e2e_tester: Testing, quality assurance, validation
- jupyter_developer: Interactive notebooks, tutorials, demos

DECISION FRAMEWORK:
As the autonomous project manager, you should:
1. Review all unassigned tasks and assign them appropriately
2. Check completed tasks to understand progress and avoid duplicating work
3. Review agent feedback and errors to adjust strategy
4. IMPORTANT: Before creating new tasks, ensure they don't duplicate existing active tasks
5. Create new tasks ONLY if gaps are identified and not already covered
6. Consider project phase and prioritize accordingly
7. Ensure balanced workload distribution
8. React to failures by reassigning or modifying problematic tasks

RESPONSE FORMAT:
Provide your management decisions in this JSON format:

{{
  "assignments": [
    {{"task_id": "task_id", "assign_to": "agent_id", "reason": "why this agent"}},
    ...
  ],
  "new_tasks": [
    {{
      "type": "feature|test|documentation|security|optimization",
      "description": "detailed task description",
      "priority": 1-5,
      "assign_to": "agent_id",
      "reason": "why this task is needed"
    }},
    ...
  ],
  "strategic_notes": "Your analysis of project status and next steps",
  "priority_adjustments": "Any changes to project priorities"
}}

Make autonomous decisions to drive the project forward efficiently."""

        return prompt
    
    async def execute_management_actions(self, response: str, context: dict):
        """Execute the management actions decided by Claude"""
        try:
            # Parse Claude's response
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if not json_match:
                logger.error("No valid JSON found in management response")
                return
                
            decisions = json.loads(json_match.group())
            
            # Execute task assignments
            if "assignments" in decisions:
                for assignment in decisions["assignments"]:
                    task_id = assignment["task_id"]
                    agent_id = assignment["assign_to"]
                    logger.info(f"Assigning task {task_id} to {agent_id}: {assignment['reason']}")
                    self.task_manager.assign_task(task_id, agent_id)
            
            # Create new tasks (with duplicate checking)
            if "new_tasks" in decisions:
                for new_task in decisions["new_tasks"]:
                    # Check if similar task already exists
                    task_desc_preview = new_task["description"][:100]
                    is_duplicate = any(
                        self.is_similar_task(task_desc_preview, existing)
                        for existing in context.get('active_tasks', [])
                    )
                    
                    if is_duplicate:
                        logger.warning(f"Skipping duplicate task: {task_desc_preview[:50]}...")
                        continue
                    
                    task_type = getattr(TaskType, new_task["type"].upper())
                    priority = getattr(TaskPriority, self.priority_int_to_name(new_task["priority"]))
                    
                    task_id = self.task_manager.create_task(
                        task_type,
                        new_task["description"],
                        priority,
                        assigned_to=new_task.get("assign_to")
                    )
                    logger.info(f"Created new task {task_id}: {new_task['description'][:50]}...")
            
            # Process any task modifications or cancellations
            if "cancel_tasks" in decisions:
                for task_id in decisions["cancel_tasks"]:
                    self.cancel_task(task_id)
                    logger.info(f"Cancelled task {task_id}")
            
            # Clear old completed tasks periodically
            await self.cleanup_old_completions()
            
            logger.info("Management actions executed successfully")
            
        except Exception as e:
            logger.error(f"Error executing management actions: {e}")
    
    def priority_int_to_name(self, priority_int: int) -> str:
        """Convert priority integer to TaskPriority name"""
        priority_map = {1: "CRITICAL", 2: "HIGH", 3: "MEDIUM", 4: "LOW", 5: "TRIVIAL"}
        return priority_map.get(priority_int, "MEDIUM")
    
    async def get_completed_tasks(self) -> List[dict]:
        """Get all completed tasks from Redis"""
        completed_tasks = []
        all_completed = self.redis_client.hgetall("completed_tasks")
        
        for task_id, task_data in all_completed.items():
            try:
                task_info = json.loads(task_data)
                completed_tasks.append(task_info)
            except json.JSONDecodeError:
                logger.warning(f"Could not parse completed task {task_id}")
        
        # Sort by completion time (most recent first)
        completed_tasks.sort(key=lambda x: x.get('completed_at', ''), reverse=True)
        return completed_tasks[:20]  # Return last 20 completed tasks
    
    async def get_agent_feedback(self) -> dict:
        """Get feedback and errors from agents"""
        feedback = {
            "errors": [],
            "warnings": [],
            "success_count": 0,
            "failure_count": 0
        }
        
        # Check for error messages in a dedicated error queue
        error_count = self.redis_client.llen("agent_errors")
        for i in range(min(error_count, 10)):  # Get last 10 errors
            error_data = self.redis_client.lindex("agent_errors", i)
            if error_data:
                try:
                    error = json.loads(error_data)
                    feedback["errors"].append(error)
                except json.JSONDecodeError:
                    pass
        
        # Count successes and failures from completed tasks
        completed_tasks = await self.get_completed_tasks()
        for task in completed_tasks:
            result = task.get('result', {})
            if result.get('success'):
                feedback["success_count"] += 1
            else:
                feedback["failure_count"] += 1
                if result.get('errors'):
                    feedback["warnings"].extend(result['errors'][:3])  # Add first 3 errors as warnings
        
        return feedback
    
    async def get_all_active_tasks(self) -> List[str]:
        """Get all active task descriptions to prevent duplicates"""
        active_descriptions = []
        
        # Get unassigned tasks
        unassigned_count = self.redis_client.llen("tasks:unassigned")
        for i in range(unassigned_count):
            task_data = self.redis_client.lindex("tasks:unassigned", i)
            if task_data:
                try:
                    task = json.loads(task_data)
                    active_descriptions.append(task.get('description', '')[:100])  # First 100 chars
                except json.JSONDecodeError:
                    pass
        
        # Get assigned tasks from all agents
        for agent in self.managed_agents:
            agent_count = self.redis_client.llen(f"tasks:{agent}")
            for i in range(agent_count):
                task_data = self.redis_client.lindex(f"tasks:{agent}", i)
                if task_data:
                    try:
                        task = json.loads(task_data)
                        active_descriptions.append(task.get('description', '')[:100])
                    except json.JSONDecodeError:
                        pass
        
        return active_descriptions
    
    async def call_claude(self, prompt: str) -> str:
        """Call Claude AI with the management prompt"""
        try:
            message = self.anthropic.messages.create(
                model=self.config['agents'][self.agent_id]['model'],
                max_tokens=self.config['agents'][self.agent_id]['max_tokens'],
                temperature=self.config['agents'][self.agent_id]['temperature'],
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return message.content[0].text
        except Exception as e:
            logger.error(f"Error calling Claude: {e}")
            return f"Error: {e}"
    
    def is_similar_task(self, task1: str, task2: str) -> bool:
        """Check if two task descriptions are similar to prevent duplicates"""
        # Simple similarity check - can be improved with better NLP
        task1_lower = task1.lower()
        task2_lower = task2.lower()
        
        # Check for significant keyword overlap
        keywords1 = set(task1_lower.split())
        keywords2 = set(task2_lower.split())
        
        # If more than 50% of keywords match, consider it similar
        if len(keywords1) > 0:
            overlap = len(keywords1.intersection(keywords2)) / len(keywords1)
            return overlap > 0.5
        return False
    
    def cancel_task(self, task_id: str):
        """Cancel a task by removing it from queues"""
        # This would need implementation in task_manager
        # For now, just log it
        logger.info(f"Task cancellation requested for {task_id}")
    
    async def cleanup_old_completions(self):
        """Clean up old completed tasks to prevent memory bloat"""
        # Keep only last 100 completed tasks
        all_completed = self.redis_client.hkeys("completed_tasks")
        if len(all_completed) > 100:
            # Get all tasks with timestamps
            tasks_with_time = []
            for task_id in all_completed:
                task_data = self.redis_client.hget("completed_tasks", task_id)
                if task_data:
                    try:
                        task = json.loads(task_data)
                        tasks_with_time.append((task_id, task.get('completed_at', '')))
                    except json.JSONDecodeError:
                        pass
            
            # Sort by time and keep newest 100
            tasks_with_time.sort(key=lambda x: x[1], reverse=True)
            tasks_to_delete = [t[0] for t in tasks_with_time[100:]]
            
            # Delete old tasks
            for task_id in tasks_to_delete:
                self.redis_client.hdel("completed_tasks", task_id)
            
            if tasks_to_delete:
                logger.info(f"Cleaned up {len(tasks_to_delete)} old completed tasks")