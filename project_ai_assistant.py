#!/usr/bin/env python3
"""
Project AI Assistant - Interactive CLI for capturing project requirements using Claude API
"""

import os
import sys
import json
from datetime import datetime
from typing import Dict, List, Optional, Any
from dotenv import load_dotenv
import anthropic
from colorama import init, Fore, Style
import textwrap

# Initialize colorama for cross-platform colored output
init(autoreset=True)

# Load environment variables
load_dotenv()

class ProjectAIAssistant:
    """Interactive AI assistant for capturing comprehensive project requirements"""
    
    def __init__(self):
        """Initialize the AI assistant with Claude API"""
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            self.error("ANTHROPIC_API_KEY not found in .env file")
            sys.exit(1)
        
        self.client = anthropic.Anthropic(api_key=api_key)
        self.conversation_history = []
        self.project_data = {
            'name': '',
            'description': '',
            'type': '',
            'technologies': [],
            'requirements': {
                'functional': [],
                'non_functional': [],
                'technical': []
            },
            'constraints': [],
            'deliverables': [],
            'timeline': {},
            'team': {},
            'dependencies': [],
            'risks': [],
            'success_criteria': [],
            'metadata': {
                'created_at': datetime.now().isoformat(),
                'version': '1.0.0'
            }
        }
        
    def print_header(self):
        """Print welcome header"""
        print(f"\n{Fore.CYAN}{'='*70}")
        print(f"{Fore.CYAN}🤖 Project AI Assistant - Powered by Claude")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")
        print(f"{Fore.GREEN}I'll help you capture all the requirements for your project.")
        print(f"{Fore.GREEN}I'll ask follow-up questions to ensure we have everything needed.\n")
        
    def print_section(self, title: str):
        """Print a section header"""
        print(f"\n{Fore.YELLOW}{'─'*50}")
        print(f"{Fore.YELLOW}📋 {title}")
        print(f"{Fore.YELLOW}{'─'*50}{Style.RESET_ALL}\n")
        
    def info(self, message: str):
        """Print info message"""
        print(f"{Fore.BLUE}ℹ️  {message}{Style.RESET_ALL}")
        
    def success(self, message: str):
        """Print success message"""
        print(f"{Fore.GREEN}✅ {message}{Style.RESET_ALL}")
        
    def error(self, message: str):
        """Print error message"""
        print(f"{Fore.RED}❌ {message}{Style.RESET_ALL}")
        
    def warning(self, message: str):
        """Print warning message"""
        print(f"{Fore.YELLOW}⚠️  {message}{Style.RESET_ALL}")
        
    def get_user_input(self, prompt: str = "") -> str:
        """Get user input with colored prompt"""
        if prompt:
            print(f"{Fore.CYAN}{prompt}{Style.RESET_ALL}")
        return input(f"{Fore.GREEN}You: {Style.RESET_ALL}").strip()
    
    def display_ai_response(self, response: str):
        """Display AI response with formatting"""
        print(f"\n{Fore.MAGENTA}Claude: {Style.RESET_ALL}")
        wrapped_text = textwrap.fill(response, width=70, subsequent_indent="        ")
        print(f"        {wrapped_text}\n")
        
    def ask_claude(self, user_message: str, system_prompt: Optional[str] = None) -> str:
        """Send message to Claude and get response"""
        try:
            # Add user message to history
            self.conversation_history.append({"role": "user", "content": user_message})
            
            # Prepare messages for API
            messages = self.conversation_history.copy()
            
            # Create system prompt if not provided
            if not system_prompt:
                system_prompt = self._get_system_prompt()
            
            # Make API call
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1500,
                temperature=0.7,
                system=system_prompt,
                messages=messages
            )
            
            # Extract response text
            ai_response = response.content[0].text
            
            # Add AI response to history
            self.conversation_history.append({"role": "assistant", "content": ai_response})
            
            return ai_response
            
        except Exception as e:
            self.error(f"Error communicating with Claude: {str(e)}")
            return ""
    
    def _get_system_prompt(self) -> str:
        """Get the system prompt for project requirements gathering"""
        return """You are an expert project requirements analyst helping to capture comprehensive project details.
        
Your role is to:
1. Ask clarifying questions to understand the project thoroughly
2. Identify missing or vague requirements
3. Suggest additional considerations the user might have missed
4. Ensure all critical aspects are covered

Current project data collected so far:
""" + json.dumps(self.project_data, indent=2) + """

Be conversational but focused. Ask one or two questions at a time to avoid overwhelming the user.
When you believe you have enough information for a section, confirm with the user before moving on.
If the user's response is vague or incomplete, ask specific follow-up questions.
"""

    def capture_basic_info(self):
        """Capture basic project information"""
        self.print_section("Basic Project Information")
        
        # Get project name
        user_input = self.get_user_input("Let's start with the basics. What's the name of your project?")
        response = self.ask_claude(f"The user wants to name their project: '{user_input}'. Is this name clear and appropriate? If yes, acknowledge it. If it could be improved, suggest alternatives while respecting their choice.")
        self.display_ai_response(response)
        
        # Confirm name
        confirm = self.get_user_input("Should we proceed with this project name? (yes/no)")
        if confirm.lower() == 'yes':
            self.project_data['name'] = user_input
            self.success(f"Project name set to: {user_input}")
        else:
            new_name = self.get_user_input("What would you like to name the project?")
            self.project_data['name'] = new_name
            self.success(f"Project name set to: {new_name}")
            
    def capture_description_and_type(self):
        """Capture project description and type"""
        self.print_section("Project Description & Type")
        
        # Get description
        user_input = self.get_user_input("Please describe your project. What problem does it solve?")
        response = self.ask_claude(f"The user described their project as: '{user_input}'. Based on this description, ask 1-2 clarifying questions to better understand the project scope and identify what type of project this is (web app, CLI tool, API, library, etc.).")
        self.display_ai_response(response)
        
        # Get clarification
        clarification = self.get_user_input()
        response = self.ask_claude(f"Based on their clarification: '{clarification}', summarize the project description and suggest the project type.")
        self.display_ai_response(response)
        
        # Confirm understanding
        confirm = self.get_user_input("Does this accurately capture your project? (yes/no)")
        if confirm.lower() == 'yes':
            self.project_data['description'] = user_input + " " + clarification
            self.success("Project description captured")
            
    def capture_technologies(self):
        """Capture technology stack"""
        self.print_section("Technology Stack")
        
        user_input = self.get_user_input("What technologies, languages, or frameworks do you plan to use?")
        response = self.ask_claude(f"The user mentioned these technologies: '{user_input}'. Based on their project type, are there any other technologies they should consider? Ask about specific versions if important.")
        self.display_ai_response(response)
        
        # Get additional tech details
        additional = self.get_user_input()
        response = self.ask_claude(f"Given their technology choices and additions: '{additional}', create a comprehensive list of technologies for this project.")
        self.display_ai_response(response)
        
        self.success("Technology stack captured")
        
    def capture_requirements(self):
        """Capture detailed requirements"""
        self.print_section("Project Requirements")
        
        # Functional requirements
        self.info("Let's capture the functional requirements (what the system should do)")
        user_input = self.get_user_input("What are the main features or functionalities?")
        response = self.ask_claude(f"The user listed these features: '{user_input}'. Ask about 2-3 specific details or edge cases for the most important features.")
        self.display_ai_response(response)
        
        details = self.get_user_input()
        response = self.ask_claude(f"Based on their feature list and details: '{details}', identify any missing functional requirements they should consider.")
        self.display_ai_response(response)
        
        # Non-functional requirements
        self.info("\nNow let's discuss non-functional requirements (performance, security, usability)")
        user_input = self.get_user_input("What are your performance, security, or usability requirements?")
        response = self.ask_claude(f"They mentioned: '{user_input}'. Ask specific questions about scale, security needs, and user experience expectations.")
        self.display_ai_response(response)
        
        self.success("Requirements captured")
        
    def capture_constraints_and_timeline(self):
        """Capture constraints and timeline"""
        self.print_section("Constraints & Timeline")
        
        user_input = self.get_user_input("Are there any constraints or limitations (budget, time, resources)?")
        response = self.ask_claude(f"They mentioned these constraints: '{user_input}'. Ask about timeline and any technical or business constraints they haven't mentioned.")
        self.display_ai_response(response)
        
        timeline = self.get_user_input()
        response = self.ask_claude(f"Based on their constraints and timeline: '{timeline}', create a realistic project timeline with key milestones.")
        self.display_ai_response(response)
        
        self.success("Constraints and timeline captured")
        
    def generate_confirmation_summary(self):
        """Generate a comprehensive summary for confirmation"""
        self.print_section("Project Summary")
        
        summary_prompt = """Based on our entire conversation, create a comprehensive project summary that includes:
        1. Project name and description
        2. Technology stack
        3. Key functional requirements
        4. Non-functional requirements
        5. Constraints and timeline
        6. Any risks or dependencies identified
        
        Format it clearly for the user to review."""
        
        response = self.ask_claude(summary_prompt)
        self.display_ai_response(response)
        
        return response
        
    def generate_project_definition(self):
        """Generate the project_definition.py file"""
        self.print_section("Generating Project Definition")
        
        # Ask Claude to generate the Python file content
        generation_prompt = """Based on our entire conversation, generate a complete project_definition.py file that includes:
        
        1. Project metadata (name, version, description)
        2. Technology stack configuration
        3. Requirements specification
        4. Development phases and milestones
        5. Testing strategy
        6. Deployment configuration
        7. Documentation structure
        
        The file should be well-commented and follow Python best practices.
        Make it comprehensive based on everything we discussed."""
        
        response = self.ask_claude(generation_prompt)
        
        # Extract the Python code from the response
        self.info("Generating project_definition.py...")
        
        # Save the generated file
        try:
            with open('project_definition.py', 'w') as f:
                f.write(response)
            self.success("project_definition.py has been generated!")
            self.info("You can find it in the current directory")
        except Exception as e:
            self.error(f"Error saving file: {str(e)}")
            
    def run(self):
        """Run the interactive session"""
        self.print_header()
        
        try:
            # Capture all project information
            self.capture_basic_info()
            self.capture_description_and_type()
            self.capture_technologies()
            self.capture_requirements()
            self.capture_constraints_and_timeline()
            
            # Generate and confirm summary
            summary_confirmed = False
            while not summary_confirmed:
                self.generate_confirmation_summary()
                
                # Ask for confirmation
                confirm = self.get_user_input("\nIs this understanding correct? (yes/no/edit)")
                
                if confirm.lower() in ['yes', 'y']:
                    summary_confirmed = True
                elif confirm.lower() in ['no', 'n', 'edit']:
                    # Allow corrections
                    self.warning("Let's correct the understanding.")
                    corrections = self.get_user_input("What needs to be corrected or added? Please provide details:")
                    
                    # Send corrections to Claude
                    response = self.ask_claude(
                        f"The user wants to correct the project understanding: '{corrections}'. "
                        f"Update our understanding and acknowledge the changes."
                    )
                    self.display_ai_response(response)
                    
                    # Continue to regenerate summary
                    continue
                else:
                    self.info("Please respond with yes, no, or edit.")
                    continue
            
            # Final confirmation for file generation
            confirm = self.get_user_input("\nShould I generate the project_definition.py file based on this? (yes/no)")
            if confirm.lower() in ['yes', 'y']:
                self.generate_project_definition()
            else:
                self.info("Project definition not generated. You can run the assistant again when ready.")
                    
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}Session interrupted by user.{Style.RESET_ALL}")
        except Exception as e:
            self.error(f"An error occurred: {str(e)}")
            
        print(f"\n{Fore.CYAN}Thank you for using Project AI Assistant!{Style.RESET_ALL}\n")


if __name__ == "__main__":
    assistant = ProjectAIAssistant()
    assistant.run()
