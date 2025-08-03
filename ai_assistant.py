#!/usr/bin/env python3
"""
AI Project Assistant - Interactive project definition creator
Uses Claude to help define your project through natural conversation
"""

import os
import sys
import json
from datetime import datetime
from typing import Dict, List
import anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ProjectAssistant:
    def __init__(self):
        self.api_key = os.getenv('ANTHROPIC_API_KEY')
        if not self.api_key:
            print("\n❌ Error: ANTHROPIC_API_KEY not found in .env file")
            print("Please add your API key to the .env file")
            sys.exit(1)
            
        self.client = anthropic.Anthropic(api_key=self.api_key)
        self.messages = []
        
    def print_claude(self, message: str):
        """Print Claude's message with formatting"""
        print(f"\n🤖 Claude: {message}")
        
    def print_separator(self):
        """Print a visual separator"""
        print("\n" + "="*60 + "\n")
        
    def get_user_input(self, prompt: str = "You: ") -> str:
        """Get input from user with prompt"""
        return input(f"\n💬 {prompt}")
        
    def have_conversation(self) -> Dict:
        """Have a conversation with the user to gather project requirements"""
        
        print("\n🚀 AI Project Definition Assistant")
        print("="*60)
        print("I'll help you define your project by asking questions.")
        print("Type 'done' when we've covered everything.\n")
        
        # Start the conversation
        self.messages = [{
            "role": "user",
            "content": """You are helping me define a software project. Start by asking what kind of project I want to build. 
            Be conversational and friendly. Ask follow-up questions to get specific details about:
            - Main features and functionality
            - Technical requirements (database, authentication, etc.)
            - API endpoints needed
            - Testing requirements
            - Any special considerations
            
            Keep your responses concise but thorough. Start now by greeting me and asking about my project."""
        }]
        
        # Get initial response
        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=500,
            temperature=0.7,
            messages=self.messages
        )
        
        claude_message = response.content[0].text
        self.print_claude(claude_message)
        self.messages.append({"role": "assistant", "content": claude_message})
        
        # Conversation loop
        while True:
            user_input = self.get_user_input()
            
            if user_input.lower() in ['done', 'quit', 'exit']:
                break
                
            # Add user message
            self.messages.append({"role": "user", "content": user_input})
            
            # Get Claude's response
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=500,
                temperature=0.7,
                messages=self.messages
            )
            
            claude_message = response.content[0].text
            self.print_claude(claude_message)
            self.messages.append({"role": "assistant", "content": claude_message})
            
        return self.extract_project_info()
        
    def extract_project_info(self) -> Dict:
        """Extract structured project information from the conversation"""
        
        print("\n📊 Analyzing our conversation...")
        
        extraction_prompt = """Based on our conversation, extract all the project details into this JSON structure:
{
    "project_name": "Name of the project",
    "description": "Detailed description of what the project does",
    "main_features": ["List", "of", "main", "features"],
    "api_endpoints": [
        {"method": "GET", "path": "/api/v1/example", "description": "What it does"},
        {"method": "POST", "path": "/api/v1/example", "description": "What it does"}
    ],
    "database_needs": ["Tables or models needed", "Relationships"],
    "authentication": "Authentication requirements (JWT, OAuth, etc.)",
    "testing_needs": ["Types of tests needed"],
    "technical_stack": ["Technologies to use"],
    "additional_requirements": ["Any other important details"]
}

Fill in as much as was discussed. Use empty lists/strings for items not mentioned.
Return ONLY the JSON, no other text."""
        
        # Add extraction request
        extraction_messages = self.messages + [{
            "role": "user", 
            "content": extraction_prompt
        }]
        
        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2000,
            temperature=0.3,
            messages=extraction_messages
        )
        
        try:
            json_text = response.content[0].text.strip()
            # Clean up if wrapped in markdown
            if "```" in json_text:
                json_text = json_text.split("```")[1].replace("json", "").strip()
                if "```" in json_text:
                    json_text = json_text.split("```")[0]
                    
            return json.loads(json_text)
        except Exception as e:
            print(f"⚠️  Warning: Could not parse extracted details: {e}")
            return {}
            
    def confirm_understanding(self, project_info: Dict) -> bool:
        """Show extracted info and confirm with user"""
        
        self.print_separator()
        print("📋 Here's what I understood about your project:\n")
        
        print(f"📦 Project Name: {project_info.get('project_name', 'Not specified')}")
        print(f"📝 Description: {project_info.get('description', 'Not specified')}\n")
        
        if project_info.get('main_features'):
            print("✨ Main Features:")
            for feature in project_info['main_features']:
                print(f"   • {feature}")
                
        if project_info.get('api_endpoints'):
            print("\n🔌 API Endpoints:")
            for endpoint in project_info['api_endpoints']:
                print(f"   • {endpoint.get('method', 'GET')} {endpoint.get('path', '/unknown')}")
                if endpoint.get('description'):
                    print(f"     {endpoint['description']}")
                    
        if project_info.get('database_needs'):
            print("\n💾 Database Requirements:")
            for need in project_info['database_needs']:
                print(f"   • {need}")
                
        if project_info.get('authentication'):
            print(f"\n🔐 Authentication: {project_info['authentication']}")
            
        if project_info.get('technical_stack'):
            print("\n🛠️  Technical Stack:")
            for tech in project_info['technical_stack']:
                print(f"   • {tech}")
                
        self.print_separator()
        
        response = input("Is this correct? (yes/no/edit): ").lower()
        return response in ['yes', 'y']
        
    def generate_project_file(self, project_info: Dict) -> str:
        """Generate the project_definition.py content"""
        
        print("\n🔨 Generating project definition file...")
        
        # Create task definitions based on project info
        tasks = []
        
        # Main project task
        tasks.append({
            "type": "FEATURE",
            "description": f"Create {project_info.get('project_name', 'the project')}: {project_info.get('description', 'A new application')}",
            "priority": "CRITICAL"
        })
        
        # Feature tasks
        for feature in project_info.get('main_features', []):
            tasks.append({
                "type": "FEATURE",
                "description": f"Implement {feature}",
                "priority": "HIGH"
            })
            
        # Database tasks
        if project_info.get('database_needs'):
            db_desc = "Design and implement database schema with: " + ", ".join(project_info['database_needs'])
            tasks.append({
                "type": "FEATURE",
                "description": db_desc,
                "priority": "CRITICAL"
            })
            
        # API endpoint tasks
        if project_info.get('api_endpoints'):
            endpoints_by_resource = {}
            for endpoint in project_info['api_endpoints']:
                path = endpoint.get('path', '/unknown')
                resource = path.split('/')[3] if len(path.split('/')) > 3 else 'main'
                if resource not in endpoints_by_resource:
                    endpoints_by_resource[resource] = []
                endpoints_by_resource[resource].append(endpoint)
                
            for resource, endpoints in endpoints_by_resource.items():
                endpoint_list = []
                for ep in endpoints:
                    endpoint_list.append(f"{ep.get('method', 'GET')} {ep.get('path', '/unknown')}")
                desc = f"Implement {resource} endpoints: " + ", ".join(endpoint_list)
                tasks.append({
                    "type": "FEATURE",
                    "description": desc,
                    "priority": "HIGH"
                })
                
        # Authentication task
        if project_info.get('authentication'):
            tasks.append({
                "type": "FEATURE",
                "description": f"Implement {project_info['authentication']} authentication system",
                "priority": "HIGH"
            })
            
        # Testing tasks
        if project_info.get('testing_needs'):
            for test_type in project_info['testing_needs']:
                tasks.append({
                    "type": "TEST",
                    "description": f"Create {test_type}",
                    "priority": "MEDIUM"
                })
        else:
            # Default testing task
            tasks.append({
                "type": "TEST",
                "description": "Create comprehensive test suite with unit and integration tests",
                "priority": "HIGH"
            })
            
        # Generate Python code
        code = '''#!/usr/bin/env python3
"""
Project Definition: {project_name}
Generated by AI Project Assistant on {date}
"""

from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis
import os
from dotenv import load_dotenv

load_dotenv()

def define_project():
    """Define the {project_name} project"""
    
    redis_client = Redis.from_url(os.getenv('REDIS_URL_LOCAL', 'redis://localhost:6379/1'))
    task_manager = TaskManager(redis_client)
    
    print("📋 Creating {project_name} Project")
    print("=" * 60)
    
    # Project tasks
    tasks = {tasks_json}
    
    # Create all tasks
    created_count = 0
    for task in tasks:
        try:
            task_type_map = {{
                "FEATURE": TaskType.FEATURE,
                "TEST": TaskType.TEST,
                "DOCUMENTATION": TaskType.DOCUMENTATION,
                "BUG": TaskType.BUG,
                "OPTIMIZATION": TaskType.OPTIMIZATION,
                "SECURITY": TaskType.SECURITY
            }}
            
            priority_map = {{
                "CRITICAL": TaskPriority.CRITICAL,
                "HIGH": TaskPriority.HIGH,
                "MEDIUM": TaskPriority.MEDIUM,
                "LOW": TaskPriority.LOW
            }}
            
            task_id = task_manager.create_task(
                task_type=task_type_map[task["type"]],
                description=task["description"],
                priority=priority_map[task["priority"]]
            )
            
            print(f"✅ Created: {{task['description'][:60]}}...")
            created_count += 1
            
        except Exception as e:
            print(f"❌ Error creating task: {{e}}")
            
    print(f"\\n🎉 Created {{created_count}} tasks for the AI Dev Team!")
    print("\\nRun 'make run' to start development!")

if __name__ == "__main__":
    define_project()
'''.format(
            project_name=project_info.get('project_name', 'My Project'),
            date=datetime.now().strftime('%Y-%m-%d'),
            tasks_json=json.dumps(tasks, indent=4)
        )
        
        return code
        
    def run(self):
        """Main execution flow"""
        try:
            # Have conversation
            project_info = self.have_conversation()
            
            if not project_info:
                print("\n⚠️  Could not extract project information. Please try again.")
                return
                
            # Confirm understanding
            if not self.confirm_understanding(project_info):
                print("\n📝 Please run the assistant again to refine your project definition.")
                return
                
            # Generate file
            code = self.generate_project_file(project_info)
            
            # Save files
            with open("project_definition.py", 'w') as f:
                f.write(code)
                
            # Save backup with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"project_definition_{timestamp}.py"
            with open(backup_filename, 'w') as f:
                f.write(code)
                
            print(f"\n✅ Project definition saved!")
            print(f"   • project_definition.py (active)")
            print(f"   • {backup_filename} (backup)")
            
            print("\n🚀 Next steps:")
            print("   1. Review project_definition.py")
            print("   2. Run: make project-tasks")
            print("   3. Run: make run")
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Project definition cancelled.")
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")


def main():
    assistant = ProjectAssistant()
    assistant.run()


if __name__ == "__main__":
    main()