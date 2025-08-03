# AI Dev Team Makefile - Comprehensive API-First Development

.PHONY: help setup install configure quick-setup clean redis-start redis-stop \
        staging-start staging-stop staging-status run create-tasks monitor logs \
        tmux-list tmux-clean tmux-attach agent-status test test-unit test-integration \
        test-e2e test-coverage api-test mcp-test notebook docker-build docker-push \
        k8s-deploy docs api-docs update-deps lint format security-check \
        backup restore health-check troubleshoot full-check ci cd \
        workspace-clean workspace-backup git-setup git-commit git-push \
        monitor-enhanced monitor-lead monitor-feedback logs-debug test-logging \
        test-notifications test-feedback agents-start agent-start agents-stop \
        agents-restart agents-restart-safe agents-status agents-assign \
        queues-clear queues-status project-new project-ai project-ai-full \
        project-tasks list-commands commands-export

# Color definitions
GREEN := \033[0;32m
YELLOW := \033[1;33m
RED := \033[0;31m
NC := \033[0m # No Color

# Default target
help:
	@echo "$(GREEN)AI Dev Team - Comprehensive API-First Development Commands$(NC)"
	@echo ""
	@echo "$(YELLOW)Quick Start:$(NC)"
	@echo "  make quick-setup         - One-command complete setup"
	@echo "  make run                 - Start the AI Dev Team"
	@echo ""
	@echo "$(YELLOW)Setup & Installation:$(NC)"
	@echo "  make setup               - Run initial setup"
	@echo "  make install             - Install dependencies"
	@echo "  make configure           - Configure environment"
	@echo "  make update-deps         - Update all dependencies"
	@echo ""
	@echo "$(YELLOW)Development:$(NC)"
	@echo "  make run                 - Start the orchestrator"
	@echo "  make create-tasks        - Create initial tasks"
	@echo "  make project-new         - Create new project definition"
	@echo "  make project-tasks       - Create tasks from project definition"
	@echo "  make project-ai          - AI assistant to help define project"
	@echo "  make project-ai-full     - Full-featured AI assistant"
	@echo "  make monitor             - Monitor agent activity"
	@echo "  make logs                - View system logs"
	@echo "  make workspace-clean     - Clean workspace directory"
	@echo ""
	@echo "$(YELLOW)Infrastructure:$(NC)"
	@echo "  make redis-start         - Start local Redis"
	@echo "  make redis-stop          - Stop local Redis"
	@echo "  make staging-start       - Start staging infrastructure"
	@echo "  make staging-stop        - Stop staging infrastructure"
	@echo "  make staging-status      - Check staging status"
	@echo ""
	@echo "$(YELLOW)Agent Management:$(NC)"
	@echo "  make agents-start        - Start all AI agents"
	@echo "  make agent-start AGENT=X - Start a single agent"
	@echo "  make agents-stop         - Stop all AI agents gracefully"
	@echo "  make agents-restart      - Restart agents (CLEARS all tasks!)"
	@echo "  make agents-restart-safe - Restart agents (preserves tasks)"
	@echo "  make agents-status       - Show agent status and task counts"
	@echo "  make agents-assign       - Create task assignment for Lead Developer"
	@echo "  make view-agent          - View agent terminal (interactive menu)"
	@echo "  make view-agent NUM=1    - View specific agent (1-7)"
	@echo "  make tmux-list           - List agent sessions"
	@echo "  make tmux-clean          - Clean up agent sessions"
	@echo "  make tmux-attach AGENT=X - Attach to specific agent (Ctrl+B,D to exit)"
	@echo "  make agent-status        - Check agent status"
	@echo "  make queues-clear        - Clear all Redis task queues"
	@echo "  make queues-status       - Show Redis queue status"
	@echo ""
	@echo "$(YELLOW)Monitoring & Logging:$(NC)"
	@echo "  make monitor             - Interactive monitor (1-7: view agents, C: clean duplicates)"
	@echo "  make monitor-simple      - Non-interactive monitor (no keyboard shortcuts)"
	@echo "  make monitor-lead        - Monitor Lead Developer notifications only"
	@echo "  make clean-duplicates    - Remove duplicate tasks from queues"
	@echo "  make logs                - Tail all log files"
	@echo "  make logs-debug          - View debug-level logs"
	@echo "  make test-feedback       - Test agent feedback mechanism"
	@echo "  make test-logging        - Test enhanced logging system"
	@echo "  make test-notifications  - Test notification system"
	@echo ""
	@echo "$(YELLOW)Testing:$(NC)"
	@echo "  make test                - Run all tests"
	@echo "  make test-unit           - Run unit tests"
	@echo "  make test-integration    - Run integration tests"
	@echo "  make test-e2e            - Run end-to-end tests"
	@echo "  make test-coverage       - Generate coverage report"
	@echo "  make api-test            - Test API endpoints"
	@echo "  make mcp-test            - Test MCP server"
	@echo ""
	@echo "$(YELLOW)Documentation:$(NC)"
	@echo "  make docs                - Generate all documentation"
	@echo "  make api-docs            - Generate API documentation"
	@echo ""
	@echo "$(YELLOW)Code Quality:$(NC)"
	@echo "  make lint                - Run linting"
	@echo "  make format              - Format code"
	@echo "  make security-check      - Run security checks"
	@echo ""
	@echo "$(YELLOW)Deployment:$(NC)"
	@echo "  make docker-build        - Build Docker images"
	@echo "  make docker-push         - Push to registry"
	@echo "  make k8s-deploy          - Deploy to Kubernetes"
	@echo ""
	@echo "$(YELLOW)Utilities:$(NC)"
	@echo "  make notebook            - Start Jupyter notebook"
	@echo "  make health-check        - System health check"
	@echo "  make troubleshoot        - Troubleshoot issues"
	@echo "  make backup              - Backup workspace"
	@echo "  make restore             - Restore from backup"
	@echo "  make clean               - Clean all generated files"
	@echo "  make list-commands       - List all commands with details"
	@echo "  make commands-export     - Export commands to COMMANDS.md"
	@echo ""
	@echo "$(YELLOW)Git Operations:$(NC)"
	@echo "  make git-setup           - Setup git repository"
	@echo "  make git-commit MSG=...  - Commit changes"
	@echo "  make git-push            - Push to remote"
	@echo ""
	@echo "$(YELLOW)CI/CD:$(NC)"
	@echo "  make ci                  - Run CI pipeline"
	@echo "  make cd                  - Run CD pipeline"
	@echo "  make full-check          - Complete validation"

# Quick setup - one command to set everything up
quick-setup: install configure staging-start redis-start
	@echo "$(GREEN)✅ AI Dev Team setup complete!$(NC)"
	@echo ""
	@echo "$(YELLOW)Define your project:$(NC)"
	@echo "  make project-ai      - AI assistant helps you define project (recommended)"
	@echo "  make project-new     - Create project definition from template"
	@echo "  ./quick_task.py      - Add tasks interactively"
	@echo ""
	@echo "$(YELLOW)Or use examples:$(NC)"
	@echo "  ./examples/todo_api_project.py      - Todo list API"
	@echo "  ./examples/ecommerce_project.py     - E-commerce platform"
	@echo ""
	@echo "$(GREEN)Then run 'make agents-start' to start the AI agents$(NC)"

# Setup environment
setup:
	@echo "$(YELLOW)Running initial setup...$(NC)"
	python3 setup.py
	@echo "$(GREEN)✅ Setup complete$(NC)"

# Install dependencies
install:
	@echo "$(YELLOW)Creating virtual environment...$(NC)"
	python3 -m venv venv
	@echo "$(YELLOW)Installing dependencies...$(NC)"
	./venv/bin/pip install --upgrade pip
	./venv/bin/pip install -r requirements.txt
	@echo "$(GREEN)✅ Dependencies installed$(NC)"

# Configure environment
configure:
	@echo "$(YELLOW)Configuring environment...$(NC)"
	@if [ ! -f .env ]; then \
		echo "$(RED)⚠️  .env file not found!$(NC)"; \
		echo "Creating from template..."; \
		cp .env.example .env; \
		echo "$(YELLOW)Please edit .env and add your API keys$(NC)"; \
	else \
		echo "$(GREEN)✅ .env file exists$(NC)"; \
	fi
	@if [ -f config_customized.yaml ]; then \
		cp config_customized.yaml config.yaml; \
		echo "$(GREEN)✅ Custom config applied$(NC)"; \
	fi

# Update dependencies
update-deps:
	@echo "$(YELLOW)Updating dependencies...$(NC)"
	./venv/bin/pip install --upgrade -r requirements.txt
	@echo "$(GREEN)✅ Dependencies updated$(NC)"

# Run the orchestrator
run: health-check
	@echo "$(YELLOW)Starting AI Dev Team orchestrator...$(NC)"
	./venv/bin/python orchestrator.py

# Create initial tasks
create-tasks:
	@echo "$(YELLOW)Creating initial tasks...$(NC)"
	@if [ -f project_definition.py ]; then \
		echo "$(GREEN)Using custom project definition$(NC)"; \
		./venv/bin/python project_definition.py; \
	elif [ -f initial_tasks.py ]; then \
		./venv/bin/python initial_tasks.py; \
	else \
		./venv/bin/python example.py; \
	fi
	@echo "$(GREEN)✅ Initial tasks created$(NC)"

# Create project from template
project-new:
	@echo "$(YELLOW)Creating new project definition from template...$(NC)"
	@cp project_template.py project_definition.py
	@echo "$(GREEN)✅ Created project_definition.py$(NC)"
	@echo "$(YELLOW)Edit project_definition.py to define your project, then run:$(NC)"
	@echo "  make project-tasks"
	@echo "  make run"

# AI assistant for project definition
project-ai:
	@echo "$(YELLOW)🚀 Starting AI Project Assistant...$(NC)"
	@echo "This will help you define your project through conversation."
	@./venv/bin/python project_ai_simple.py

# Full-featured AI assistant for project definition
project-ai-full:
	@echo "$(YELLOW)🚀 Starting Full-Featured AI Project Assistant...$(NC)"
	@echo "This version includes advanced formatting and section-by-section capture."
	@./venv/bin/python project_ai_assistant.py

# Create tasks from project definition
project-tasks:
	@echo "$(YELLOW)Creating tasks from project definition...$(NC)"
	@if [ -f project_definition.py ]; then \
		./venv/bin/python project_definition.py; \
	else \
		echo "$(RED)❌ No project_definition.py found!$(NC)"; \
		echo "Run 'make project-new' to create one"; \
		exit 1; \
	fi

# Monitor agent activity (with interactive features and Lead Developer notifications)
monitor:
	@echo "$(YELLOW)Starting AI Dev Team Monitor...$(NC)"
	@echo "$(GREEN)✨ Interactive monitor with keyboard shortcuts and Lead Developer notifications$(NC)"
	@echo "$(GREEN)🎮 Press 1-7 to view agent terminals, C to clean duplicates, H for help, Q to quit$(NC)"
	./venv/bin/python monitor.py

# Legacy interactive monitor (deprecated - use 'make monitor' instead)
monitor-interactive:
	@echo "$(YELLOW)Note: Interactive features are now integrated into main monitor$(NC)"
	@echo "$(GREEN)Running 'make monitor' instead...$(NC)"
	@make monitor

# Simple monitor (non-interactive fallback version)
monitor-simple:
	@echo "$(YELLOW)Starting simple monitor (non-interactive mode)...$(NC)"
	@echo "$(GREEN)This runs the main monitor without keyboard shortcuts$(NC)"
	./venv/bin/python monitor.py --no-interactive

# Monitor agent feedback and completion (deprecated - integrated into main monitor)
monitor-feedback:
	@echo "$(YELLOW)Note: Feedback features are now integrated into main monitor$(NC)"
	@echo "$(GREEN)Running 'make monitor' instead...$(NC)"
	@make monitor

# Enhanced monitoring with notifications (deprecated - integrated into main monitor)
monitor-enhanced:
	@echo "$(YELLOW)Note: Enhanced features are now integrated into main monitor$(NC)"
	@echo "$(GREEN)Running 'make monitor' instead...$(NC)"
	@make monitor

# Monitor Lead Developer notifications
monitor-lead:
	@echo "$(YELLOW)Monitoring Lead Developer notifications...$(NC)"
	@./venv/bin/python scripts/check_lead_notifications.py

# View debug-level logs
logs-debug:
	@mkdir -p logs
	@echo "$(YELLOW)Viewing debug-level logs...$(NC)"
	@echo "$(GREEN)Tip: Set LOG_LEVEL=DEBUG in .env for more detailed logs$(NC)"
	@tail -f logs/*.log 2>/dev/null | grep -E "DEBUG|WARNING|ERROR" --color=always || echo "No logs yet"

# Test enhanced logging system
test-logging:
	@echo "$(YELLOW)Testing enhanced logging system...$(NC)"
	@echo "$(GREEN)This will create test tasks with descriptions and verify logging$(NC)"
	./venv/bin/python test_enhanced_logging.py

# Test notification system
test-notifications:
	@echo "$(YELLOW)Testing Lead Developer notification system...$(NC)"
	@./venv/bin/python -c "from test_enhanced_logging import test_notification_system; test_notification_system()"

# Clean duplicate tasks from queues
clean-duplicates:
	@echo "$(YELLOW)🧹 Scanning for duplicate tasks...$(NC)"
	@./venv/bin/python scripts/clean_duplicate_tasks.py

# View agent terminal
view-agent:
	@if [ -z "$(NUM)" ]; then \
		echo "$(YELLOW)🤖 View Agent Terminal$(NC)"; \
		./venv/bin/python scripts/view_agent.py; \
	else \
		./venv/bin/python scripts/view_agent.py $(NUM); \
	fi

# View logs
logs:
	@mkdir -p logs
	@echo "$(YELLOW)Tailing logs...$(NC)"
	tail -f logs/*.log 2>/dev/null || echo "No logs yet"

# Redis management
redis-start:
	@echo "$(YELLOW)Starting Redis...$(NC)"
	@if command -v redis-server >/dev/null 2>&1; then \
		redis-server --daemonize yes; \
		echo "$(GREEN)✅ Redis started$(NC)"; \
	else \
		echo "$(RED)❌ Redis not installed. Install with: brew install redis$(NC)"; \
		exit 1; \
	fi

redis-stop:
	@echo "$(YELLOW)Stopping Redis...$(NC)"
	redis-cli shutdown 2>/dev/null || echo "Redis not running"
	@echo "$(GREEN)✅ Redis stopped$(NC)"

# Staging infrastructure
staging-start:
	@echo "$(YELLOW)Starting shared staging infrastructure...$(NC)"
	@if [ -d "/Users/petermager/Downloads/code/create_staging" ]; then \
		cd /Users/petermager/Downloads/code/create_staging && make up; \
	else \
		echo "$(RED)❌ Staging infrastructure not found$(NC)"; \
	fi

staging-stop:
	@echo "$(YELLOW)Stopping staging infrastructure...$(NC)"
	@if [ -d "/Users/petermager/Downloads/code/create_staging" ]; then \
		cd /Users/petermager/Downloads/code/create_staging && make down; \
	else \
		echo "$(RED)❌ Staging infrastructure not found$(NC)"; \
	fi

staging-status:
	@echo "$(YELLOW)Checking staging infrastructure status...$(NC)"
	@docker ps | grep staging || echo "No staging containers running"

# tmux management
tmux-list:
	@echo "$(YELLOW)Active tmux sessions:$(NC)"
	@tmux list-sessions 2>/dev/null || echo "No tmux sessions"
	@echo ""
	@echo "$(GREEN)📌 To attach: make tmux-attach AGENT=<name>$(NC)"
	@echo "$(GREEN)📌 To detach: Press Ctrl+B then D (exit safely)$(NC)"
	@echo "$(RED)   DO NOT press Ctrl+C (kills the session!)$(NC)"

tmux-clean:
	@echo "$(YELLOW)Cleaning tmux sessions...$(NC)"
	@tmux list-sessions 2>/dev/null | grep "ai_agent" | cut -d: -f1 | xargs -I {} tmux kill-session -t {} || true
	@echo "$(GREEN)✅ tmux sessions cleaned$(NC)"

tmux-attach:
	@if [ -z "$(AGENT)" ]; then \
		echo "$(RED)Usage: make tmux-attach AGENT=lead_developer$(NC)"; \
		echo "Available agents: lead_developer, fastapi_developer, mcp_server_developer, make_command_builder, documentation_developer, e2e_tester, jupyter_developer"; \
	else \
		echo "$(YELLOW)═══════════════════════════════════════════════════════════$(NC)"; \
		echo "$(GREEN)📌 IMPORTANT: To exit without killing the session:$(NC)"; \
		echo "$(GREEN)   Press Ctrl+B then D to detach$(NC)"; \
		echo "$(RED)   DO NOT press Ctrl+C (kills the session!)$(NC)"; \
		echo "$(YELLOW)═══════════════════════════════════════════════════════════$(NC)"; \
		echo ""; \
		tmux attach -t ai_agent_$(AGENT) || echo "$(RED)Agent session not found - run 'make agents-restart' to restart$(NC)"; \
	fi

# Agent status
agent-status:
	@echo "$(YELLOW)Checking agent status...$(NC)"
	@./venv/bin/python -c "from monitor import check_agent_status; check_agent_status()" 2>/dev/null || echo "Monitor not available"

# Testing
test: test-unit test-integration test-e2e
	@echo "$(GREEN)✅ All tests completed$(NC)"

test-unit:
	@echo "$(YELLOW)Running unit tests...$(NC)"
	./venv/bin/pytest tests/unit -v

test-integration:
	@echo "$(YELLOW)Running integration tests...$(NC)"
	./venv/bin/pytest tests/integration -v

test-e2e:
	@echo "$(YELLOW)Running end-to-end tests...$(NC)"
	./venv/bin/pytest tests/e2e -v

test-coverage:
	@echo "$(YELLOW)Generating test coverage...$(NC)"
	./venv/bin/pytest --cov=. --cov-report=html --cov-report=term tests/
	@echo "$(GREEN)✅ Coverage report generated in htmlcov/$(NC)"

api-test:
	@echo "$(YELLOW)Testing API endpoints...$(NC)"
	@cd workspace && ./venv/bin/python -m pytest tests/test_api.py -v || echo "API tests not yet created"

mcp-test:
	@echo "$(YELLOW)Testing MCP server...$(NC)"
	@cd workspace && ./venv/bin/python -m pytest tests/test_mcp.py -v || echo "MCP tests not yet created"

# Jupyter notebook
notebook:
	@echo "$(YELLOW)Starting Jupyter notebook...$(NC)"
	./venv/bin/jupyter notebook --port=8888

# Documentation
docs: api-docs
	@echo "$(YELLOW)Generating documentation...$(NC)"
	@cd workspace && ./venv/bin/python scripts/generate_docs.py || echo "Doc generator not yet created"
	@echo "$(GREEN)✅ Documentation generated$(NC)"

api-docs:
	@echo "$(YELLOW)Generating API documentation...$(NC)"
	@cd workspace && ./venv/bin/python scripts/generate_api_docs.py || echo "API doc generator not yet created"

# Code quality
lint:
	@echo "$(YELLOW)Running linting...$(NC)"
	./venv/bin/black --check .
	./venv/bin/ruff check .

format:
	@echo "$(YELLOW)Formatting code...$(NC)"
	./venv/bin/black .
	@echo "$(GREEN)✅ Code formatted$(NC)"

security-check:
	@echo "$(YELLOW)Running security checks...$(NC)"
	./venv/bin/bandit -r . -ll || echo "Install bandit: pip install bandit"

# Docker operations
docker-build:
	@echo "$(YELLOW)Building Docker images...$(NC)"
	docker build -t ai-dev-team:latest .
	@echo "$(GREEN)✅ Docker image built$(NC)"

docker-push:
	@echo "$(YELLOW)Pushing to registry...$(NC)"
	docker push ai-dev-team:latest

k8s-deploy:
	@echo "$(YELLOW)Deploying to Kubernetes...$(NC)"
	kubectl apply -f k8s/

# Health check
health-check:
	@echo "$(YELLOW)Running health check...$(NC)"
	@echo -n "Redis: "
	@redis-cli ping >/dev/null 2>&1 && echo "$(GREEN)✅ Running$(NC)" || echo "$(RED)❌ Not running$(NC)"
	@echo -n "Virtual env: "
	@[ -d "venv" ] && echo "$(GREEN)✅ Exists$(NC)" || echo "$(RED)❌ Not found$(NC)"
	@echo -n "API key: "
	@grep -q "sk-ant" .env 2>/dev/null && echo "$(GREEN)✅ Configured$(NC)" || echo "$(RED)❌ Not configured$(NC)"

# Troubleshooting
troubleshoot:
	@echo "$(YELLOW)Troubleshooting common issues...$(NC)"
	@./venv/bin/python scripts/troubleshoot.py || echo "Create troubleshoot.py script"

# Workspace management
workspace-clean:
	@echo "$(YELLOW)Cleaning workspace...$(NC)"
	@read -p "Are you sure? This will delete all generated code [y/N]: " confirm && \
	[ "$$confirm" = "y" ] && rm -rf workspace/* || echo "Cancelled"

workspace-backup:
	@echo "$(YELLOW)Backing up workspace...$(NC)"
	@mkdir -p backups
	tar -czf backups/workspace-$(shell date +%Y%m%d-%H%M%S).tar.gz workspace/
	@echo "$(GREEN)✅ Workspace backed up$(NC)"

# Git operations
git-setup:
	@echo "$(YELLOW)Setting up git repository...$(NC)"
	@cd workspace && git init && git add . && git commit -m "Initial commit by AI Dev Team"

git-commit:
	@if [ -z "$(MSG)" ]; then \
		echo "$(RED)Usage: make git-commit MSG='your commit message'$(NC)"; \
	else \
		cd workspace && git add . && git commit -m "$(MSG)"; \
	fi

git-push:
	@cd workspace && git push origin main

# CI/CD
ci:
	@echo "$(YELLOW)Running CI pipeline...$(NC)"
	make lint
	make test
	make security-check
	@echo "$(GREEN)✅ CI pipeline passed$(NC)"

cd:
	@echo "$(YELLOW)Running CD pipeline...$(NC)"
	make docker-build
	make docker-push
	make k8s-deploy
	@echo "$(GREEN)✅ CD pipeline completed$(NC)"

# Full system check
full-check: health-check lint test-coverage
	@echo "$(GREEN)✅ Full system check completed$(NC)"

# Backup and restore
backup: workspace-backup
	@echo "$(YELLOW)Backing up configuration...$(NC)"
	@mkdir -p backups
	cp .env backups/.env.backup
	cp config.yaml backups/config.yaml.backup
	@echo "$(GREEN)✅ Backup completed$(NC)"

restore:
	@echo "$(YELLOW)Restoring from backup...$(NC)"
	@ls -la backups/
	@echo "Use: tar -xzf backups/workspace-TIMESTAMP.tar.gz to restore"

# AI Agent Management Commands
agents-start:
	@echo "$(YELLOW)🚀 Starting all AI agents...$(NC)"
	@./venv/bin/python launch_agents.py --all
	@echo "$(GREEN)✅ All AI agents started$(NC)"
	@echo "$(YELLOW)Use 'make agents-status' to check their status$(NC)"

# Start a single agent
agent-start:
	@if [ -z "$(AGENT)" ]; then \
		echo "$(RED)Usage: make agent-start AGENT=fastapi_developer$(NC)"; \
		echo "Available agents: lead_developer, fastapi_developer, mcp_server_developer, make_command_builder, documentation_developer, e2e_tester, jupyter_developer"; \
	else \
		echo "$(YELLOW)🚀 Starting agent: $(AGENT)...$(NC)"; \
		./venv/bin/python launch_agents.py $(AGENT); \
		echo "$(GREEN)✅ Agent $(AGENT) started$(NC)"; \
	fi

agents-stop:
	@echo "$(YELLOW)🛑 Stopping all AI agents gracefully...$(NC)"
	@tmux list-sessions 2>/dev/null | grep "ai_agent" | cut -d: -f1 | xargs -I {} tmux kill-session -t {} 2>/dev/null || true
	@echo "$(GREEN)✅ All AI agents stopped$(NC)"

# Clear Redis queues
queues-clear:
	@echo "$(YELLOW)🧹 Clearing Redis task queues...$(NC)"
	@./venv/bin/python clear_queues.py
	@echo "$(GREEN)✅ Redis queues cleared$(NC)"

# Show queue status
queues-status:
	@echo "$(YELLOW)📊 Redis Queue Status$(NC)"
	@redis-cli -n 1 keys "*" | sort | while read key; do \
		if [ "$$key" != "" ]; then \
			type=$$(redis-cli -n 1 type $$key); \
			if [ "$$type" = "list" ]; then \
				count=$$(redis-cli -n 1 llen $$key); \
			elif [ "$$type" = "hash" ]; then \
				count=$$(redis-cli -n 1 hlen $$key); \
			else \
				count="1"; \
			fi; \
			echo "  $$key ($$type): $$count items"; \
		fi; \
	done

agents-restart: agents-stop queues-clear
	@echo "$(YELLOW)🔄 Restarting AI agents...$(NC)"
	@sleep 2
	@make agents-start
	@echo "$(GREEN)✅ AI agents restarted$(NC)"
	@echo "$(YELLOW)⚠️  NOTE: All tasks were cleared! Run 'make create-tasks' to add new tasks$(NC)"

# Restart agents WITHOUT clearing queues (preserves tasks)
agents-restart-safe: agents-stop
	@echo "$(YELLOW)🔄 Restarting AI agents (preserving tasks)...$(NC)"
	@sleep 2
	@make agents-start
	@echo "$(GREEN)✅ AI agents restarted (tasks preserved)$(NC)"
	@make queues-status

agents-status:
	@echo "$(YELLOW)📊 AI Agent Status Report$(NC)"
	@echo "$(YELLOW)========================$(NC)"
	@echo ""
	@echo "$(YELLOW)🔧 Active tmux sessions:$(NC)"
	@tmux list-sessions 2>/dev/null | grep "ai_agent" || echo "  No agent sessions running"
	@echo ""
	@echo "$(YELLOW)📋 Task queue status:$(NC)"
	@echo "  Lead Developer:     $$(redis-cli -h localhost -p 6379 -n 1 LLEN tasks:lead_developer 2>/dev/null || echo '0') tasks"
	@echo "  FastAPI Developer:  $$(redis-cli -h localhost -p 6379 -n 1 LLEN tasks:fastapi_developer 2>/dev/null || echo '0') tasks"
	@echo "  E2E Tester:         $$(redis-cli -h localhost -p 6379 -n 1 LLEN tasks:e2e_tester 2>/dev/null || echo '0') tasks"
	@echo "  MCP Developer:      $$(redis-cli -h localhost -p 6379 -n 1 LLEN tasks:mcp_server_developer 2>/dev/null || echo '0') tasks"
	@echo "  Documentation:      $$(redis-cli -h localhost -p 6379 -n 1 LLEN tasks:documentation_developer 2>/dev/null || echo '0') tasks"
	@echo "  Jupyter Developer:  $$(redis-cli -h localhost -p 6379 -n 1 LLEN tasks:jupyter_developer 2>/dev/null || echo '0') tasks"
	@echo "  Unassigned:         $$(redis-cli -h localhost -p 6379 -n 1 LLEN tasks:unassigned 2>/dev/null || echo '0') tasks"
	@echo ""
	@echo "$(YELLOW)💡 Quick commands:$(NC)"
	@echo "  make agents-restart     - Restart all agents"
	@echo "  make tmux-attach AGENT=lead_developer - Connect to specific agent"
	@echo "  make monitor            - Real-time monitoring dashboard"
	@echo ""
	@echo "$(GREEN)📌 When viewing agents: Press Ctrl+B then D to detach (exit safely)$(NC)"
	@echo "$(RED)   DO NOT press Ctrl+C (this kills the session!)$(NC)"

agents-assign:
	@echo "$(YELLOW)🎯 Creating task assignment for Lead Developer...$(NC)"
	@if [ $$(redis-cli -h localhost -p 6379 -n 1 LLEN tasks:unassigned 2>/dev/null || echo '0') -gt 0 ]; then \
		PYTHONPATH=. ./venv/bin/python create_assignment_task.py; \
		echo "$(GREEN)✅ Assignment task created for Lead Developer$(NC)"; \
	else \
		echo "$(YELLOW)ℹ️  No unassigned tasks found$(NC)"; \
	fi

# Clean up
# Test feedback mechanism
test-feedback:
	@echo "$(YELLOW)🧪 Testing agent feedback mechanism...$(NC)"
	./venv/bin/python test_feedback.py

# List all commands with details
list-commands:
	@echo "$(YELLOW)📋 Listing all available commands...$(NC)"
	@./venv/bin/python scripts/list_commands.py || echo "Run 'make install' first"

# Export commands to markdown
commands-export:
	@echo "$(YELLOW)📄 Exporting commands to COMMANDS.md...$(NC)"
	@./venv/bin/python scripts/list_commands.py --export-only 2>/dev/null || \
		(echo "$(YELLOW)Creating simple command list...$(NC)" && \
		 make help > COMMANDS.md && \
		 echo "$(GREEN)✅ Commands exported to COMMANDS.md$(NC)")

# Clean up
clean:
	@echo "$(YELLOW)Cleaning up...$(NC)"
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	rm -f .coverage
	rm -rf htmlcov/
	rm -rf logs/*.log
	@echo "$(GREEN)✅ Cleanup completed$(NC)"