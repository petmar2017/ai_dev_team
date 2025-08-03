#!/usr/bin/env python3
"""
Start a single AI agent
"""

import os
import sys
import asyncio
import yaml
import logging
from pathlib import Path
from dotenv import load_dotenv
from redis import Redis

# Setup logging
logging.basicConfig(
    level=os.getenv('LOG_LEVEL', 'INFO'),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Start an AI agent"""
    if len(sys.argv) < 2:
        print("Usage: start_agent.py <agent_id>")
        sys.exit(1)
    
    agent_id = sys.argv[1]
    
    # Load environment
    load_dotenv()
    
    # Load config
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    
    # Check if agent exists in config
    if agent_id not in config['agents']:
        logger.error(f"Agent {agent_id} not found in config.yaml")
        sys.exit(1)
    
    agent_config = config['agents'][agent_id]
    agent_name = agent_config['name']
    
    logger.info(f"Starting {agent_name} (ID: {agent_id})")
    
    try:
        # Create Redis client
        redis_client = Redis(host='localhost', port=6379, db=1, decode_responses=True)
        redis_client.ping()
        logger.info("Connected to Redis")
        
        # Import agent class based on type
        if agent_id == 'lead_developer':
            from lead_developer_agent import LeadDeveloperAgent
            agent = LeadDeveloperAgent(agent_id, config, redis_client)
            logger.info("🤖 Starting Enhanced Lead Developer")
        else:
            from agent import AIAgent
            agent = AIAgent(agent_id, config, redis_client)
            logger.info(f"🤖 Starting {agent_name}")
        
        # Run the agent
        asyncio.run(agent.run())
        
    except KeyboardInterrupt:
        logger.info(f"Agent {agent_name} shutting down...")
    except Exception as e:
        logger.error(f"Error running agent {agent_name}: {e}")
        # Keep session alive for debugging
        import time
        logger.info("Keeping session alive for debugging. Press Ctrl+C to exit.")
        try:
            while True:
                time.sleep(60)
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    main()