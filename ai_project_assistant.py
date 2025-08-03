#!/usr/bin/env python3
"""
AI Project Definition Assistant
Uses Claude to help you define your project through conversation
"""

import os
import sys
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime
import json
import anthropic
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.markdown import Markdown
from task_manager import TaskType, TaskPriority

# Load environment variables
load_dotenv()

console = Console()

class ProjectDefinitionAssistant:
    def __init__(self):
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            console.print("[red]Error: ANTHROPIC_API_KEY not found in .env file[/red]")
            sys.exit(1)
            
        self.client = anthropic.Anthropic(api_key=api_key)
        self.conversation_history = []
        self.project_details = {
            "name": "",
            "description": "",
            "features": [],
            "technical_requirements": [],
            "api_endpoints": [],
            "database_schema": [],
            "testing_requirements": [],
            "infrastructure": [],
            "additional_notes": ""
        }
        
    def add_to_conversation(self, role: str, content: str):
        """Add a message to conversation history"""
        self.conversation_history.append({"role": role, "content": content})
        
    def get_claude_response(self, user_input: str) -> str:
        """Get Claude's response based on conversation context"""
        
        # Add user input to history
        self.add_to_conversation("user", user_input)
        
        # Prepare the system prompt
        system_prompt = """You are an AI assistant helping to define software projects for an AI development team. 
Your goal is to extract complete project requirements through conversation.

You should:
1. Ask clarifying questions to get specific details
2. Ensure you understand all technical requirements
3. Ask about API endpoints, database needs, authentication, testing, etc.
4. Probe for missing details that developers would need
5. Be friendly but thorough
6. Summarize what you understand periodically

Current project details gathered so far:
""" + json.dumps(self.project_details, indent=2)
        
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1000,
                temperature=0.7,
                system=system_prompt,
                messages=self.conversation_history
            )
            
            assistant_response = response.content[0].text
            self.add_to_conversation("assistant", assistant_response)
            
            return assistant_response
            
        except Exception as e:
            return f"Error communicating with Claude: {str(e)}"
            
    def extract_project_details(self) -> bool:
        """Extract project details from conversation"""
        
        extraction_prompt = f"""Based on our conversation, extract the complete project details.
Return a JSON object with these exact fields:
{{
    "name": "project name",
    "description": "detailed description",
    "features": ["list", "of", "main", "features"],
    "technical_requirements": ["database", "auth", "caching", "etc"],
    "api_endpoints": ["GET /api/v1/resource", "POST /api/v1/resource", "etc"],
    "database_schema": ["users table with fields...", "products table...", "etc"],
    "testing_requirements": ["unit tests", "integration tests", "etc"],
    "infrastructure": ["Docker", "Redis", "PostgreSQL", "etc"],
    "additional_notes": "any other important details"
}}

Conversation history:
{json.dumps(self.conversation_history, indent=2)}

Return ONLY the JSON object, no other text."""
        
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                temperature=0.3,
                messages=[{"role": "user", "content": extraction_prompt}]
            )
            
            json_text = response.content[0].text.strip()
            # Try to extract JSON if it's wrapped in markdown
            if "```json" in json_text:
                json_text = json_text.split("```json")[1].split("```")[0].strip()
            elif "```" in json_text:
                json_text = json_text.split("```")[1].split("```")[0].strip()
                
            self.project_details = json.loads(json_text)
            return True
            
        except Exception as e:
            console.print(f"[red]Error extracting project details: {str(e)}[/red]")
            return False
            
    def generate_project_definition(self) -> str:
        """Generate the project_definition.py file content"""
        
        generation_prompt = f"""Generate a complete project_definition.py file for the following project:

{json.dumps(self.project_details, indent=2)}

The file should:
1. Import required modules (task_manager, Redis, etc.)
2. Create detailed tasks for all features
3. Include proper task types (FEATURE, TEST, DOCUMENTATION, etc.)
4. Set appropriate priorities (CRITICAL, HIGH, MEDIUM, LOW)
5. Be well-commented and organized
6. Include database design tasks
7. Include API endpoint implementation tasks
8. Include testing tasks
9. Include infrastructure setup tasks
10. Follow the same structure as the examples

Return the complete Python code."""
        
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=4000,
                temperature=0.5,
                messages=[{"role": "user", "content": generation_prompt}]
            )
            
            code = response.content[0].text
            
            # Clean up the code if wrapped in markdown
            if "```python" in code:
                code = code.split("```python")[1].split("```")[0]
            elif "```" in code:
                code = code.split("```")[1].split("```")[0]
                
            return code.strip()
            
        except Exception as e:
            return f"# Error generating code: {str(e)}"
            
    def run(self):
        """Run the interactive project definition assistant"""
        
        console.print(Panel.fit(
            "[bold blue]AI Project Definition Assistant[/bold blue]\n"
            "I'll help you define your project through conversation.\n"
            "I'll ask questions to understand exactly what you want to build.",
            border_style="blue"
        ))
        
        # Initial greeting
        initial_response = self.get_claude_response(
            "Hello! I'm here to help you define your software project. "
            "Let's start with the basics. What kind of application do you want to build? "
            "Please describe your project idea."
        )
        
        console.print(f"\n[cyan]Claude:[/cyan] {initial_response}\n")
        
        # Conversation loop
        while True:
            # Get user input
            user_input = Prompt.ask("[green]You[/green]")
            
            if user_input.lower() in ['quit', 'exit', 'done']:
                break
                
            # Get Claude's response
            response = self.get_claude_response(user_input)
            console.print(f"\n[cyan]Claude:[/cyan] {response}\n")
            
            # Check if we have enough information
            if len(self.conversation_history) >= 8:  # After some back and forth
                if Confirm.ask("\nDo you feel I have enough information to create your project definition?"):
                    break
                    
        # Extract project details
        console.print("\n[yellow]Analyzing conversation to extract project details...[/yellow]")
        
        if self.extract_project_details():
            # Show extracted details
            console.print("\n[bold]Here's what I understood about your project:[/bold]\n")
            console.print(Panel(json.dumps(self.project_details, indent=2), 
                              title="Project Details", 
                              border_style="green"))
            
            # Confirm details
            if Confirm.ask("\nDo these details look correct?"):
                # Generate project definition
                console.print("\n[yellow]Generating project_definition.py...[/yellow]")
                
                code = self.generate_project_definition()
                
                # Save to file
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"project_definition_{timestamp}.py"
                
                with open(filename, 'w') as f:
                    f.write(code)
                    
                # Also save as project_definition.py
                with open("project_definition.py", 'w') as f:
                    f.write(code)
                    
                console.print(f"\n[green]✅ Project definition saved to:[/green]")
                console.print(f"  - project_definition.py (active)")
                console.print(f"  - {filename} (backup)")
                
                console.print("\n[bold green]Next steps:[/bold green]")
                console.print("1. Review project_definition.py")
                console.print("2. Run: make project-tasks")
                console.print("3. Run: make run")
                
            else:
                console.print("\n[yellow]Please run the assistant again to refine your project.[/yellow]")
        else:
            console.print("\n[red]Failed to extract project details. Please try again.[/red]")


def main():
    """Main entry point"""
    assistant = ProjectDefinitionAssistant()
    
    try:
        assistant.run()
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Project definition cancelled.[/yellow]")
    except Exception as e:
        console.print(f"\n[red]Error: {str(e)}[/red]")
        

if __name__ == "__main__":
    main()