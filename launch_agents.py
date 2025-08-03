#!/usr/bin/env python3
"""
tmux Agent Launcher
Launches AI agents in tmux sessions with proper environment
"""

import os
import sys
import subprocess
import click
from pathlib import Path

def create_agent_session(agent_id: str, agent_name: str):
    """Create a tmux session for an agent"""
    session_name = f"ai_agent_{agent_id}"
    
    # Check if session already exists
    check_cmd = ["tmux", "has-session", "-t", session_name]
    result = subprocess.run(check_cmd, capture_output=True)
    
    if result.returncode == 0:
        print(f"Session {session_name} already exists")
        return
    
    # Create tmux session with agent script
    agent_script = f"""#!/bin/bash
cd {Path.cwd()}
source venv/bin/activate
source .env 2>/dev/null || true
export AGENT_ID={agent_id}
export AGENT_NAME="{agent_name}"
echo "Starting {agent_name} (ID: {agent_id})"
echo "Waiting for tasks..."
./venv/bin/python start_agent.py {agent_id}
# Keep session alive if agent exits
echo "Agent exited. Press Ctrl+C to close session."
while true; do sleep 60; done
"""
    
    # Create tmux session
    tmux_cmd = [
        "tmux", "new-session", "-d", "-s", session_name,
        "bash", "-c", agent_script
    ]
    
    subprocess.run(tmux_cmd)
    print(f"Created tmux session: {session_name}")

@click.command()
@click.argument('agent_id', required=False)
@click.option('--all', is_flag=True, help='Launch all agents')
@click.option('--attach', is_flag=True, help='Attach to session after creating')
def main(agent_id: str, all: bool, attach: bool):
    """Launch AI agents in tmux sessions"""
    
    agents = {
        "lead_developer": "Lead Developer",
        "fastapi_developer": "FastAPI Developer",
        "mcp_server_developer": "MCP Server Developer",
        "make_command_builder": "Make Command Builder",
        "documentation_developer": "Documentation Developer",
        "e2e_tester": "E2E Tester",
        "jupyter_developer": "Jupyter Notebook Developer"
    }
    
    if all:
        # Launch all agents
        for aid, name in agents.items():
            create_agent_session(aid, name)
    elif agent_id:
        # Launch specific agent
        if agent_id in agents:
            create_agent_session(agent_id, agents[agent_id])
            
            if attach:
                subprocess.run(["tmux", "attach-session", "-t", f"ai_agent_{agent_id}"])
        else:
            print(f"Unknown agent: {agent_id}")
            print(f"Available agents: {', '.join(agents.keys())}")
    else:
        print("Usage: launch_agents.py [AGENT_ID] or --all")
        print(f"Available agents: {', '.join(agents.keys())}")

if __name__ == "__main__":
    main()
