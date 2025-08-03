#!/usr/bin/env python3
"""
Redis Queue Cleanup Script
Clears all Redis task queues for AI Dev Team system
"""

import os
import sys
from dotenv import load_dotenv
from redis import Redis
from task_manager import TaskManager
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    """Clear all Redis queues"""
    load_dotenv()
    
    try:
        # Connect to Redis
        redis_client = Redis(
            host='localhost', 
            port=6379, 
            db=1, 
            decode_responses=True
        )
        
        # Test connection
        redis_client.ping()
        logger.info("✅ Connected to Redis")
        
        # Create task manager and clear queues
        task_manager = TaskManager(redis_client)
        
        # Show current status
        logger.info("📊 Current queue status:")
        status = task_manager.get_queue_status()
        for queue, count in status.items():
            if count > 0:
                logger.info(f"  {queue}: {count} items")
        
        # Clear all queues
        task_manager.clear_all_queues()
        
        # Verify cleanup
        logger.info("📊 Post-cleanup queue status:")
        status_after = task_manager.get_queue_status()
        total_items = sum(status_after.values())
        
        if total_items == 0:
            logger.info("✅ All queues successfully cleared")
        else:
            logger.warning(f"⚠️  {total_items} items remaining after cleanup")
            
    except Exception as e:
        logger.error(f"❌ Error clearing queues: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()