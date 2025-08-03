# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Essential Development Commands

### Quick Start Commands
- `make quick-setup` - Complete setup (venv, dependencies, config, redis, staging)
- `make run` - Start the AI Dev Team orchestrator and all agents
- `make monitor` - Monitor agent activity in real-time

### Core Development Commands
- `make install` - Install Python dependencies in virtual environment
- `make configure` - Setup .env file and configuration
- `make create-tasks` - Create initial tasks for the AI agents
- `make health-check` - Verify Redis, virtual env, and API key status

### Testing Commands  
- `make test` - Run all tests (unit, integration, e2e)
- `make test-unit` - Run unit tests with pytest
- `make test-coverage` - Generate coverage report (target: 80%+)
- `make api-test` - Test API endpoints with curl/httpx
- `make mcp-test` - Test MCP server functionality

### Code Quality Commands
- `make lint` - Run black and ruff linting
- `make format` - Format code with black
- `make security-check` - Run bandit security scan

### Infrastructure Commands
- `make redis-start/stop` - Manage local Redis instance
- `make staging-start/stop` - Manage shared staging infrastructure
- `make tmux-list` - List active agent tmux sessions
- `make tmux-attach AGENT=<name>` - Attach to specific agent session

## System Architecture

### Core Components
This is an **autonomous AI development team** system that coordinates 7 specialized AI agents to build API-first applications:

1. **Orchestrator** (`orchestrator.py`) - Main coordination system using tmux sessions and Redis queues
2. **Agent Base** (`agent.py`) - Base class for all AI agents with Claude AI integration
3. **Task Manager** (`task_manager.py`) - Redis-based task queue and assignment system
4. **Monitor** (`monitor.py`) - Real-time monitoring dashboard for agent activity

### Agent Specializations
- **Lead Developer** - Coordinates teams, monitors breaking changes, ensures API consistency
- **FastAPI Developer** - Implements REST APIs, database models, OpenAPI docs
- **MCP Server Developer** - Creates Claude Desktop integration with Python 3.12 compatibility
- **Make Command Builder** - Maintains comprehensive Makefile automation
- **Documentation Developer** - Maintains README, API docs, architecture docs, changelog
- **E2E Tester** - Creates comprehensive test suites (curl, pytest, MCP CLI tests)
- **Jupyter Developer** - Creates interactive notebooks for API testing and demos

### Technology Stack
- **Python 3.12+** (required for MCP compatibility)
- **FastAPI** - RESTful API framework with Pydantic validation
- **MCP** - Model Context Protocol for Claude Desktop integration
- **Redis** - Task queues and agent communication
- **tmux** - Agent session management
- **GitIngest** - Codebase analysis and context building

### Project Structure
```
workspace/                 # AI-generated code output
├── api/                  # FastAPI backend
├── mcp_server/          # MCP server for Claude Desktop
├── tests/               # Comprehensive test suite
├── notebooks/           # Jupyter notebooks
└── docs/                # Generated documentation

# Root project files
orchestrator.py          # Main system coordinator
agent.py                # AI agent base class
task_manager.py         # Task queue management
config.yaml             # Agent configuration
requirements.txt        # Python dependencies
Makefile               # 50+ automation commands
```

## Key Development Patterns

### Agent Workflow
1. Agents poll Redis queues for assigned tasks
2. Each agent uses Claude AI to analyze tasks and generate solutions
3. Agents execute code changes, create tests, and update documentation
4. Lead Developer monitors for breaking changes and notifies affected agents
5. All changes are automatically committed to Git with structured messages

### Task Management
- Tasks are created with types: FEATURE, BUG, REFACTOR, TEST, DOCUMENTATION, OPTIMIZATION, SECURITY
- Priorities: CRITICAL (1) to TRIVIAL (5)
- Agent assignment based on specialization and availability
- Real-time status tracking through Redis

### API-First Architecture
- All functionality must be exposed via REST API endpoints
- OpenAPI documentation is automatically generated
- Consistent error responses and status codes
- Comprehensive testing of all endpoints
- MCP server provides Claude Desktop integration

## Configuration

### Environment Variables
Required in `.env` file:
- `ANTHROPIC_API_KEY=sk-ant-...` - Required for AI agents
- `PROJECT_NAME` - Your project name
- `PROJECT_DESCRIPTION` - Project description
- `REDIS_URL_LOCAL=redis://localhost:6379/1` - Local Redis
- `DATABASE_URL_LOCAL` - PostgreSQL connection string

### Agent Configuration
Edit `config.yaml` to customize:
- Agent models (default: claude-3-5-sonnet-20241022)
- Temperature settings (0.5-0.7 range)
- Max tokens (4096 default)
- Agent responsibilities and specializations

## Development Workflow

### Starting Development
1. Run `make quick-setup` for complete initialization
2. Verify with `make health-check`
3. Create initial tasks with `make create-tasks`
4. Start agents with `make run`
5. Monitor progress with `make monitor`

### Adding Custom Features
Create tasks programmatically:
```python
from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis

redis_client = Redis.from_url("redis://localhost:6379/1")
task_manager = TaskManager(redis_client)

task_manager.create_task(
    task_type=TaskType.FEATURE,
    description="Implement user authentication with JWT",
    priority=TaskPriority.HIGH
)
```

### Monitoring Agents
- Use `make tmux-list` to see all agent sessions
- Use `make tmux-attach AGENT=lead_developer` to watch specific agents
- Check `logs/` directory for detailed agent activity
- Use `make agent-status` for current status summary

## Important Notes

### Python Version Requirement
This system requires **Python 3.12+** for MCP compatibility. The agents will fail if running on older Python versions.

### Redis Dependency
The entire system depends on Redis for task queues and agent communication. Always ensure Redis is running before starting agents.

### Workspace Management
- Generated code appears in `workspace/` directory
- Use `make workspace-backup` before major changes
- Use `make workspace-clean` to reset (with confirmation prompt)

### Git Integration
- Agents automatically commit changes with structured messages
- Commits include task ID, agent name, and change description
- Monitor git history in workspace directory for agent activity

### Testing Philosophy
- Target 80%+ code coverage
- Test all API endpoints with multiple methods (pytest, curl, MCP CLI)
- Include unit, integration, and end-to-end tests
- Jupyter notebooks serve as interactive testing and documentation