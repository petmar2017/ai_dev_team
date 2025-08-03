#!/usr/bin/env python3
"""
AI Agent Base Class
Base implementation for AI agents in the development team
"""

import os
import json
import asyncio
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
from pathlib import Path

from anthropic import Anthropic
from redis import Redis
import git

logger = logging.getLogger(__name__)

class AIAgent:
    """Base class for AI development agents"""
    
    def __init__(self, agent_id: str, config: dict, redis_client: Redis):
        self.agent_id = agent_id
        self.config = config
        self.redis_client = redis_client
        self.anthropic = Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
        self.workspace_path = Path(config['system']['workspace_dir'])
        self.status = "idle"
        self.current_task = None
        
    async def run(self):
        """Main agent loop"""
        logger.info(f"Agent {self.agent_id} starting...")
        
        while True:
            try:
                # Check for new tasks
                task = await self.get_next_task()
                
                if task:
                    self.status = "working"
                    self.current_task = task
                    
                    try:
                        # Process the task
                        result = await self.process_task(task)
                    except Exception as task_error:
                        # If task processing fails, report the error
                        logger.error(f"Task processing failed: {task_error}")
                        result = {
                            "success": False,
                            "errors": [str(task_error)],
                            "changes": []
                        }
                    
                    # Report completion (including failures)
                    await self.complete_task(task, result)
                    
                    self.status = "idle"
                    self.current_task = None
                else:
                    # No tasks available, wait
                    await asyncio.sleep(5)
                    
            except Exception as e:
                logger.error(f"Agent {self.agent_id} error: {e}")
                await asyncio.sleep(10)
                
    async def get_next_task(self) -> Optional[dict]:
        """Get the next task from the queue"""
        task_data = self.redis_client.lpop(f"tasks:{self.agent_id}")
        if task_data:
            return json.loads(task_data)
        return None
        
    async def process_task(self, task: dict) -> dict:
        """Process a task using Claude AI"""
        task_desc = task.get('description', 'No description')[:100]
        logger.info(f"Agent {self.agent_id} processing task: {task['id']} - {task_desc}")
        
        # Build context for Claude
        context = await self.build_context(task)
        
        # Create prompt for Claude
        prompt = self.create_prompt(task, context)
        
        # Get Claude's response
        response = await self.query_claude(prompt)
        
        # Execute the suggested actions
        result = await self.execute_actions(response, task)
        
        return result
        
    async def build_context(self, task: dict) -> dict:
        """Build context for the task"""
        context = {
            "task": task,
            "codebase": await self.analyze_codebase(),
            "recent_changes": await self.get_recent_changes(),
            "agent_role": self.config['agents'][self.agent_id]['role']
        }
        return context
        
    def create_prompt(self, task: dict, context: dict) -> str:
        """Create a prompt for Claude based on the task and context"""
        prompt = f"""You are {self.config['agents'][self.agent_id]['name']}, {self.config['agents'][self.agent_id]['role']}.

Task: {task['description']}
Task Type: {task['type']}
Priority: {task['priority']}

Current Codebase Overview:
{json.dumps(context['codebase'], indent=2)}

Recent Changes:
{json.dumps(context['recent_changes'], indent=2)}

Please analyze this task and provide:
1. A detailed implementation plan
2. The actual code changes needed
3. Any tests that should be written
4. Documentation updates required

Format your response as JSON with the following structure:
{{
    "plan": "detailed implementation plan",
    "code_changes": [
        {{
            "file": "path/to/file",
            "action": "create|modify|delete",
            "content": "file content or changes"
        }}
    ],
    "tests": [
        {{
            "file": "path/to/test",
            "content": "test content"
        }}
    ],
    "documentation": "documentation updates needed"
}}
"""
        return prompt
        
    async def query_claude(self, prompt: str) -> dict:
        """Query Claude AI and parse the response"""
        try:
            # Get agent's specific config
            agent_config = self.config['agents'].get(self.agent_id, {})
            
            # Log the query for debugging
            task_id = self.current_task.get('id') if self.current_task else 'unknown'
            logger.debug(f"Querying Claude for task {task_id} with model {agent_config.get('model', 'claude-3-5-sonnet-20241022')}")
            
            message = self.anthropic.messages.create(
                model=agent_config.get('model', 'claude-3-5-sonnet-20241022'),
                max_tokens=agent_config.get('max_tokens', 4096),
                temperature=agent_config.get('temperature', 0.7),
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            # Parse JSON response
            response_text = message.content[0].text
            
            # Log successful LLM response
            logger.debug(f"Received Claude response for task {task_id}, length: {len(response_text)} chars")
            
            # Try to extract JSON from the response
            # Sometimes Claude includes explanatory text around the JSON
            try:
                # First try direct parsing
                return json.loads(response_text)
            except json.JSONDecodeError:
                # Try to find JSON block in the response
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    try:
                        return json.loads(json_match.group())
                    except json.JSONDecodeError:
                        pass
                
                # If no JSON found, return a basic structure
                logger.warning(f"Could not parse JSON from Claude response for task {self.current_task.get('id') if self.current_task else 'unknown'}, using fallback")
                # Log a snippet of the actual response for debugging
                logger.debug(f"Claude response excerpt: {response_text[:500]}...")
                return {
                    "plan": response_text,
                    "code_changes": [],
                    "tests": [],
                    "documentation": "Response could not be parsed as JSON"
                }
            
        except Exception as e:
            logger.error(f"Claude query error: {e}")
            raise
            
    async def execute_actions(self, response: dict, task: dict) -> dict:
        """Execute the actions suggested by Claude"""
        results = {
            "success": True,
            "changes": [],
            "errors": []
        }
        
        # Execute code changes
        for change in response.get('code_changes', []):
            try:
                result = await self.apply_code_change(change)
                results['changes'].append(result)
            except Exception as e:
                results['errors'].append(str(e))
                results['success'] = False
                
        # Create tests
        for test in response.get('tests', []):
            try:
                result = await self.create_test_file(test)
                results['changes'].append(result)
            except Exception as e:
                results['errors'].append(str(e))
                
        # Commit changes if successful
        if results['success'] and self.config['git']['auto_commit']:
            await self.commit_changes(task, results['changes'])
            
        return results
        
    async def apply_code_change(self, change: dict) -> dict:
        """Apply a code change to the filesystem"""
        file_path = self.workspace_path / change['file']
        action = change['action']
        
        if action == 'create' or action == 'modify':
            file_path.parent.mkdir(parents=True, exist_ok=True)
            with open(file_path, 'w') as f:
                f.write(change['content'])
            return {"file": str(file_path), "action": action}
            
        elif action == 'delete':
            if file_path.exists():
                file_path.unlink()
            return {"file": str(file_path), "action": action}
            
    async def create_test_file(self, test: dict) -> dict:
        """Create a test file"""
        test_path = self.workspace_path / test['file']
        test_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(test_path, 'w') as f:
            f.write(test['content'])
            
        return {"file": str(test_path), "action": "create_test"}
        
    async def commit_changes(self, task: dict, changes: List[dict]):
        """Commit changes to Git"""
        try:
            repo = git.Repo(self.workspace_path)
            
            # Add changed files
            for change in changes:
                repo.index.add([change['file']])
                
            # Create commit message
            commit_message = f"{task['type']}: {task['description']}\n\n"
            commit_message += f"Task ID: {task['id']}\n"
            commit_message += f"Agent: {self.agent_id}\n"
            commit_message += f"Changes:\n"
            for change in changes:
                commit_message += f"- {change['action']} {change['file']}\n"
                
            # Commit
            repo.index.commit(commit_message)
            task_desc = task.get('description', 'No description')[:100]
            logger.info(f"Committed changes for task {task['id']} - {task_desc}")
            
        except Exception as e:
            logger.error(f"Git commit error: {e}")
            raise
            
    async def complete_task(self, task: dict, result: dict):
        """Mark a task as complete and report results"""
        task_desc = task.get('description', 'No description')[:100]
        completion_data = {
            "task_id": task['id'],
            "agent_id": self.agent_id,
            "completed_at": datetime.now().isoformat(),
            "result": result,
            "task_type": task.get('type'),
            "task_description": task.get('description', '')[:200]  # First 200 chars
        }
        
        # Store completion in Redis
        self.redis_client.hset(
            f"completed_tasks",
            task['id'],
            json.dumps(completion_data)
        )
        
        # Notify Lead Developer of all task completions
        lead_notification = {
            "agent_id": self.agent_id,
            "task_id": task['id'],
            "task_type": task.get('type'),
            "task_description": task.get('description', ''),
            "timestamp": datetime.now().isoformat(),
            "success": result.get('success', False),
            "errors": result.get('errors', []),
            "changes": result.get('changes', [])
        }
        
        # Push to Lead Developer notification queue
        self.redis_client.lpush("lead_developer_notifications", json.dumps(lead_notification))
        self.redis_client.ltrim("lead_developer_notifications", 0, 99)  # Keep last 100 notifications
        
        # If there were errors, also report to error queue for Lead Developer
        if not result.get('success') or result.get('errors'):
            error_report = {
                "agent_id": self.agent_id,
                "task_id": task['id'],
                "timestamp": datetime.now().isoformat(),
                "errors": result.get('errors', []),
                "task_description": task.get('description', '')[:100]
            }
            
            # Add to error queue (FIFO, keep last 50 errors)
            self.redis_client.lpush("agent_errors", json.dumps(error_report))
            self.redis_client.ltrim("agent_errors", 0, 49)  # Keep only last 50 errors
            
            logger.warning(f"Task {task['id']} ({task_desc}) completed with errors by {self.agent_id}")
        else:
            logger.info(f"Task {task['id']} ({task_desc}) completed successfully by {self.agent_id}")
        
    async def analyze_codebase(self) -> dict:
        """Analyze the current codebase structure"""
        # TODO: Implement GitIngest integration
        return {"files": [], "structure": {}}
        
    async def get_recent_changes(self) -> List[dict]:
        """Get recent changes from Git history"""
        # TODO: Implement Git history analysis
        return []
