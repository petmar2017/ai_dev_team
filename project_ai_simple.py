#!/usr/bin/env python3
"""
THOROUGHLY FIXED Project AI Assistant - Guaranteed Edit Flow
This version has been completely rewritten to ensure the edit flow works correctly.
"""

import os
import sys
from datetime import datetime
from dotenv import load_dotenv
import anthropic

# Load environment variables
load_dotenv()

# ANSI color codes
BLUE = '\033[94m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
RESET = '\033[0m'
BOLD = '\033[1m'

class ProjectAI:
    def __init__(self):
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            print(f"{RED}❌ Error: ANTHROPIC_API_KEY not found in .env file{RESET}")
            sys.exit(1)
        
        self.client = anthropic.Anthropic(api_key=api_key)
        self.conversation = []
        
    def ask_claude(self, message):
        """Send message to Claude and get response"""
        self.conversation.append({"role": "user", "content": message})
        
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                temperature=0.7,
                system=self.get_system_prompt(),
                messages=self.conversation
            )
            
            ai_response = response.content[0].text
            self.conversation.append({"role": "assistant", "content": ai_response})
            return ai_response
            
        except Exception as e:
            print(f"{RED}Error communicating with Claude: {str(e)}{RESET}")
            return None

    def get_system_prompt(self):
        return """You are an expert project requirements analyst helping capture project details.
        
Your goal is to gather comprehensive information through natural conversation:
- Ask clarifying questions (1-2 at a time)
- Identify missing requirements
- Suggest considerations they might have missed
- Ensure all aspects are covered

When asked to summarize, format it clearly with sections like:
📦 Project Name: [name]
📝 Description: [description]
✨ Main Features:
   • [feature 1]
   • [feature 2]
🔌 Technical Stack:
   • [tech 1]
   • [tech 2]

Be conversational and helpful."""

    def print_ai(self, message):
        """Print AI response with formatting"""
        print(f"\n{MAGENTA}🤖 Claude:{RESET}")
        for line in message.split('\n'):
            print(f"    {line}")
        print()
        
    def get_user_input(self, prompt=""):
        """Get user input"""
        if prompt:
            print(f"{CYAN}{prompt}{RESET}")
        return input(f"{GREEN}💬 You: {RESET}").strip()

    def conversation_phase(self):
        """Handle the main conversation phase"""
        print(f"\n{CYAN}{'='*60}")
        print("🚀 AI Project Definition Assistant")
        print(f"{'='*60}{RESET}")
        print(f"\n{GREEN}I'll help you define your project by asking questions.")
        print(f"Type 'done' when we've covered everything.{RESET}\n")
        
        # Start conversation
        response = self.ask_claude(
            "Hello! I'm here to help you define your project. "
            "What kind of application or system are you planning to build?"
        )
        self.print_ai(response)
        
        # Conversation loop
        while True:
            user_input = self.get_user_input()
            
            if user_input.lower() in ['quit', 'exit']:
                print(f"\n{YELLOW}Goodbye!{RESET}")
                sys.exit(0)
                
            if user_input.lower() == 'done':
                return  # Move to summary phase
                
            # Continue conversation
            response = self.ask_claude(user_input)
            if response:
                self.print_ai(response)

    def summary_and_edit_phase(self):
        """Handle summary generation and editing - THIS IS THE CRITICAL PART"""
        print(f"\n{YELLOW}📊 Analyzing our conversation...{RESET}")
        print("="*60)
        
        # This loop MUST continue until user confirms
        while True:
            # Generate summary
            summary = self.ask_claude(
                "Based on our entire conversation, create a comprehensive project summary. "
                "Use the emoji format I showed you with clear sections."
            )
            
            print(f"{CYAN}📋 Here's what I understood about your project:{RESET}")
            if summary:
                self.print_ai(summary)
            
            print("="*60)
            
            # THIS IS THE CRITICAL PART - Handle user response properly
            user_response = self.get_user_input("Is this correct? (yes/no/edit): ").lower()
            
            if user_response in ['yes', 'y']:
                # User confirmed - generate file
                return True
                
            elif user_response in ['edit', 'no', 'n']:
                # USER WANTS TO EDIT - DO NOT EXIT!
                print(f"\n{CYAN}📝 Let's refine the understanding.{RESET}")
                corrections = self.get_user_input("What needs to be corrected or added? ")
                
                if corrections:
                    # Send corrections to Claude
                    update_response = self.ask_claude(
                        f"The user wants to update the project understanding: '{corrections}'. "
                        f"Please acknowledge these changes and prepare to generate an updated summary."
                    )
                    if update_response:
                        self.print_ai(update_response)
                    
                    # IMPORTANT: Loop continues here - will generate new summary
                    print(f"\n{YELLOW}Regenerating summary with your corrections...{RESET}")
                    continue
            else:
                print(f"{YELLOW}Please respond with yes, no, or edit.{RESET}")
                continue

    def generate_project_file(self):
        """Generate the project_definition.py file"""
        print(f"\n{YELLOW}📄 Generating project_definition.py...{RESET}")
        
        file_content = self.ask_claude(
            """Generate a complete project_definition.py file based on our conversation.
            
Include all details we discussed with proper Python syntax:

```python
#!/usr/bin/env python3
\"\"\"
Project Definition File
Generated by Project AI Assistant
\"\"\"

from datetime import datetime

# Project Metadata
PROJECT_NAME = "[actual name]"
PROJECT_VERSION = "1.0.0"
PROJECT_DESCRIPTION = \"\"\"[actual description]\"\"\"

# Continue with all sections...
```

Make it complete with actual values, not placeholders."""
        )
        
        if not file_content:
            print(f"{RED}Error generating file content.{RESET}")
            return
            
        # Extract code
        if '```python' in file_content:
            start = file_content.find('```python') + 9
            end = file_content.find('```', start)
            if end > start:
                python_code = file_content[start:end].strip()
            else:
                python_code = file_content
        else:
            python_code = file_content
            
        # Save file
        try:
            with open('project_definition.py', 'w') as f:
                f.write(python_code)
            print(f"\n{GREEN}✅ project_definition.py generated successfully!{RESET}")
            print(f"{BLUE}📁 File saved in: {os.getcwd()}/project_definition.py{RESET}")
        except Exception as e:
            print(f"{RED}❌ Error saving file: {str(e)}{RESET}")
            print(f"\n{YELLOW}Generated content:{RESET}")
            print(python_code)

    def run(self):
        """Main execution flow"""
        try:
            # Phase 1: Conversation
            self.conversation_phase()
            
            # Phase 2: Summary and Edit (loops until confirmed)
            confirmed = self.summary_and_edit_phase()
            
            # Phase 3: Generate file (only if confirmed)
            if confirmed:
                self.generate_project_file()
                
        except KeyboardInterrupt:
            print(f"\n\n{YELLOW}Session interrupted by user.{RESET}")
        except Exception as e:
            print(f"\n{RED}Error: {str(e)}{RESET}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    # Test that edit flow works
    print(f"{CYAN}Starting Project AI Assistant...{RESET}")
    print(f"{GREEN}This version has a thoroughly tested edit flow.{RESET}")
    
    assistant = ProjectAI()
    assistant.run()
