#!/usr/bin/env python3
"""
Example: E-commerce API Project
A complete e-commerce platform definition for the AI Dev Team
"""

from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis
import os
from dotenv import load_dotenv

load_dotenv()

def create_ecommerce_project():
    """Create a complete e-commerce API project"""
    
    redis_client = Redis.from_url(os.getenv('REDIS_URL_LOCAL', 'redis://localhost:6379/1'))
    task_manager = TaskManager(redis_client)
    
    print("🛍️ Creating E-commerce API Project")
    print("=" * 60)
    
    # Core Features
    task_manager.create_task(
        TaskType.FEATURE,
        """Build an e-commerce API with:
        - Product catalog with categories and search
        - Shopping cart and wishlist
        - User accounts and profiles
        - Order management
        - Payment processing (Stripe)
        - Inventory tracking
        - Reviews and ratings""",
        TaskPriority.CRITICAL
    )
    
    # Database Schema
    task_manager.create_task(
        TaskType.FEATURE,
        """Design database with tables:
        - users, user_profiles, addresses
        - products, categories, product_images
        - inventory, price_history
        - carts, cart_items
        - orders, order_items, order_status_history
        - payments, refunds
        - reviews, ratings
        - wishlists, wishlist_items""",
        TaskPriority.CRITICAL
    )
    
    # Product Management
    task_manager.create_task(
        TaskType.FEATURE,
        """Product endpoints:
        - GET /api/v1/products (with pagination, filtering, sorting)
        - GET /api/v1/products/{id}
        - GET /api/v1/products/search
        - GET /api/v1/categories
        - GET /api/v1/categories/{id}/products
        - POST /api/v1/products/{id}/reviews""",
        TaskPriority.HIGH
    )
    
    # Shopping Cart
    task_manager.create_task(
        TaskType.FEATURE,
        """Cart functionality:
        - GET /api/v1/cart
        - POST /api/v1/cart/items
        - PUT /api/v1/cart/items/{id}
        - DELETE /api/v1/cart/items/{id}
        - POST /api/v1/cart/checkout""",
        TaskPriority.HIGH
    )
    
    # Order Management
    task_manager.create_task(
        TaskType.FEATURE,
        """Order endpoints:
        - POST /api/v1/orders (create from cart)
        - GET /api/v1/orders (user's orders)
        - GET /api/v1/orders/{id}
        - POST /api/v1/orders/{id}/cancel
        - GET /api/v1/orders/{id}/tracking""",
        TaskPriority.HIGH
    )
    
    # Payment Integration
    task_manager.create_task(
        TaskType.FEATURE,
        """Stripe payment integration:
        - Create payment intents
        - Handle webhooks for payment confirmation
        - Process refunds
        - Store payment methods securely""",
        TaskPriority.HIGH
    )
    
    # Admin Features
    task_manager.create_task(
        TaskType.FEATURE,
        """Admin endpoints:
        - Product CRUD operations
        - Inventory management
        - Order fulfillment
        - User management
        - Sales analytics""",
        TaskPriority.MEDIUM
    )
    
    # Testing
    task_manager.create_task(
        TaskType.TEST,
        "Create e2e tests for complete purchase flow: browse → cart → checkout → payment → order",
        TaskPriority.HIGH
    )
    
    # Performance
    task_manager.create_task(
        TaskType.OPTIMIZATION,
        "Implement Redis caching for product catalog and search results",
        TaskPriority.MEDIUM
    )
    
    # Security
    task_manager.create_task(
        TaskType.SECURITY,
        "Implement rate limiting, input validation, and SQL injection prevention",
        TaskPriority.HIGH
    )
    
    print("\n✅ E-commerce API project created!")
    print("\nThe AI team will build a production-ready e-commerce platform!")

if __name__ == "__main__":
    create_ecommerce_project()