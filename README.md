# AI Dev Team - Autonomous API-First Development System

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![Claude AI](https://img.shields.io/badge/Claude-Anthropic-orange.svg)](https://www.anthropic.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An autonomous AI development team that builds API-first applications using 7 specialized AI agents powered by Claude AI. The system creates production-ready FastAPI backends, MCP servers for Claude Desktop, comprehensive test suites, and complete documentation.

## 🚀 Features

- **7 Specialized AI Agents** working collaboratively:
  - Lead Developer (coordinator)
  - FastAPI Developer
  - MCP Server Developer
  - Make Command Builder
  - Documentation Developer
  - E2E Tester
  - Jupyter Notebook Developer
  
- **API-First Architecture**
  - RESTful API design with FastAPI
  - OpenAPI documentation
  - Pydantic validation
  - JWT authentication
  
- **MCP Integration**
  - Claude Desktop compatible
  - Python 3.12 optimized
  - Tool registration system
  
- **Comprehensive Testing**
  - Unit, integration, and E2E tests
  - API endpoint testing with curl
  - MCP command line testing
  - 80%+ code coverage target
  
- **Full Automation**
  - 50+ Make commands
  - Docker containerization
  - Kubernetes deployment
  - CI/CD pipelines
  
- **Shared Infrastructure**
  - Redis for caching and queues
  - PostgreSQL for persistence
  - Prometheus + Grafana monitoring
  - Distributed tracing with Tempo

## 📋 Table of Contents

- [Requirements](#requirements)
- [Quick Start](#quick-start)
- [Architecture](#architecture)
- [Agent Roles](#agent-roles)
- [Configuration](#configuration)
- [Usage](#usage)
- [Make Commands](#make-commands)
- [Project Structure](#project-structure)
- [Development Workflow](#development-workflow)
- [Testing](#testing)
- [Deployment](#deployment)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## 📦 Requirements

- Python 3.12+ (required for MCP compatibility)
- Redis 6.0+
- tmux
- Docker (optional)
- Git
- Make

### System Dependencies

```bash
# macOS
brew install python@3.12 redis tmux

# Ubuntu/Debian
sudo apt-get install python3.12 redis-server tmux

# Verify installations
python3 --version  # Should be 3.12.x
redis-cli --version
tmux -V
```

## 🚀 Quick Start

### One-Command Setup

```bash
# Clone and setup
git clone <repository-url> ai-dev-team
cd ai-dev-team

# Complete setup with one command
make quick-setup

# Start the AI team
make run
```

### Manual Setup

1. **Install dependencies:**
   ```bash
   make install
   ```

2. **Configure environment:**
   ```bash
   make configure
   # Edit .env and add your Anthropic API key
   ```

3. **Start infrastructure:**
   ```bash
   make staging-start
   make redis-start
   ```

4. **Run the system:**
   ```bash
   make run
   ```

## 🏗️ Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Orchestrator  │────▶│   Task Queue    │◀────│  Notification   │
│                 │     │    (Redis)      │     │     System      │
└────────┬────────┘     └─────────────────┘     └─────────────────┘
         │
         ├─────────────────────────────────────────────────┐
         │                                                 │
    ┌────▼────┐  ┌──────────┐  ┌─────────┐  ┌────────┐  │
    │  Lead   │  │ FastAPI  │  │   MCP   │  │  Make  │  │
    │Developer│  │Developer │  │ Server  │  │Builder │  │
    └─────────┘  └──────────┘  └─────────┘  └────────┘  │
                                                          │
    ┌─────────┐  ┌──────────┐  ┌─────────┐              │
    │  Docs   │  │   E2E    │  │ Jupyter │              │
    │Developer│  │  Tester  │  │Developer│              │
    └─────────┘  └──────────┘  └─────────┘              │
         │                                                │
         └────────────────────┬───────────────────────────┘
                              │
                    ┌─────────▼─────────┐
                    │    Workspace      │
                    │  (Git Repository) │
                    └───────────────────┘
```

### Technology Stack

- **Backend**: FastAPI, Pydantic, SQLAlchemy
- **MCP Server**: Claude Desktop integration
- **Testing**: pytest, pytest-cov, httpx
- **Task Queue**: Celery + Redis
- **Database**: PostgreSQL
- **Monitoring**: Prometheus + Grafana
- **Tracing**: OpenTelemetry + Tempo
- **Containerization**: Docker
- **Orchestration**: Kubernetes

## 👥 Agent Roles

### Lead Developer
- Coordinates all development activities
- Monitors code changes across teams
- Identifies and communicates breaking changes
- Reviews architectural decisions
- Ensures API-first principles

### FastAPI Developer
- Designs RESTful API endpoints
- Implements business logic
- Creates database models
- Adds authentication/authorization
- Generates OpenAPI documentation

### MCP Server Developer
- Implements Model Context Protocol
- Creates Claude Desktop tools
- Ensures Python 3.12 compatibility
- Handles MCP-specific errors
- Manages resource allocation

### Make Command Builder
- Creates comprehensive Makefile
- Organizes commands by category
- Ensures cross-platform compatibility
- Automates workflows
- Documents all commands

### Documentation Developer
- Maintains README.md
- Updates API documentation
- Keeps architecture docs current
- Manages changelog
- Creates quickstart guides

### E2E Tester
- Writes comprehensive test suites
- Creates curl-based API tests
- Implements MCP CLI tests
- Monitors code coverage
- Tests deployments

### Jupyter Developer
- Creates interactive notebooks
- Documents API usage
- Builds visualization tools
- Tests all endpoints
- Creates tutorials

## ⚙️ Configuration

### Environment Variables (.env)

```env
# Required
ANTHROPIC_API_KEY=sk-ant-...

# Project
PROJECT_NAME=api_first_project
PROJECT_DESCRIPTION=Your project description

# Infrastructure (local)
REDIS_URL_LOCAL=redis://localhost:6379/1
DATABASE_URL_LOCAL=postgresql://user:pass@localhost:5432/db

# Infrastructure (Docker)
REDIS_URL=redis://redis:6379/1
DATABASE_URL=postgresql://user:pass@postgres:5432/db

# Monitoring
PROMETHEUS_PUSHGATEWAY=http://localhost:9091
GRAFANA_URL=http://localhost:3000
```

### Agent Configuration (config.yaml)

```yaml
agents:
  lead_developer:
    temperature: 0.7
    max_tokens: 4096
    
tasks:
  max_queue_size: 2000
  priority_levels: 5
  
monitoring:
  enabled: true
  push_interval: 60
```

## 🎯 Usage

### Starting the System

```bash
# Quick start everything
make quick-setup
make run

# Or use AI assistant to define your project
make project-ai
make project-tasks
make run

# Or step by step
make install
make configure
make staging-start
make redis-start
make create-tasks
make run
```

### Monitoring Progress

```bash
# Real-time monitoring dashboard
make monitor

# View logs
make logs

# Check agent status
make agent-status

# List tmux sessions
make tmux-list

# Attach to specific agent
make tmux-attach AGENT=lead_developer
```

### Creating Tasks

```python
# In initial_tasks.py or custom script
from task_manager import TaskManager, TaskType, TaskPriority

task_manager.create_task(
    task_type=TaskType.FEATURE,
    description="Implement user authentication endpoints",
    priority=TaskPriority.HIGH
)
```

## 🛠️ Make Commands

### Quick Start
- `make quick-setup` - Complete one-command setup
- `make run` - Start the AI Dev Team
- `make help` - Show all available commands

### Setup & Configuration
- `make install` - Install dependencies
- `make configure` - Configure environment
- `make update-deps` - Update all dependencies

### Development
- `make create-tasks` - Create initial tasks
- `make monitor` - Monitor agent activity
- `make logs` - View system logs
- `make workspace-clean` - Clean workspace

### Infrastructure
- `make redis-start/stop` - Manage Redis
- `make staging-start/stop` - Manage staging infra
- `make staging-status` - Check infrastructure

### Agent Management
- `make tmux-list` - List agent sessions
- `make tmux-clean` - Clean up sessions
- `make tmux-attach AGENT=name` - Attach to agent
- `make agent-status` - Check status

### Testing
- `make test` - Run all tests
- `make test-unit` - Unit tests only
- `make test-e2e` - End-to-end tests
- `make test-coverage` - Coverage report
- `make api-test` - Test API endpoints
- `make mcp-test` - Test MCP server

### Code Quality
- `make lint` - Run linting
- `make format` - Format code
- `make security-check` - Security scan

### Documentation
- `make docs` - Generate all docs
- `make api-docs` - API documentation

### Deployment
- `make docker-build` - Build images
- `make docker-push` - Push to registry
- `make k8s-deploy` - Deploy to K8s

### Utilities
- `make notebook` - Start Jupyter
- `make health-check` - System health
- `make troubleshoot` - Debug issues
- `make backup` - Backup workspace
- `make clean` - Clean generated files

## 📁 Project Structure

```
ai-dev-team/
├── .env                    # Environment configuration
├── config.yaml             # Agent configuration
├── Makefile               # Comprehensive make commands
├── requirements.txt       # Python dependencies
├── orchestrator.py        # Main orchestrator
├── agent.py              # Agent implementation
├── task_manager.py       # Task queue management
├── monitor.py            # Monitoring dashboard
├── docs/                 # Documentation
│   └── prompt_enhanced.md # API-first guidelines
├── scripts/              # Utility scripts
├── tests/                # Test suites
└── workspace/            # Generated code
    ├── api/             # FastAPI backend
    ├── mcp_server/      # MCP server
    ├── tests/           # Generated tests
    ├── notebooks/       # Jupyter notebooks
    └── docs/            # Generated docs
```

## 🔄 Development Workflow

1. **Task Creation**: Tasks are created and queued in Redis
2. **Agent Assignment**: Orchestrator assigns tasks to specialized agents
3. **Code Generation**: Agents use Claude AI to generate code
4. **Notification**: Lead developer notifies agents of breaking changes
5. **Testing**: E2E tester validates all changes
6. **Documentation**: Docs are automatically updated
7. **Git Integration**: Changes are committed automatically

## 🧪 Testing

The system generates comprehensive test suites:

```bash
# Run all tests
make test

# Specific test types
make test-unit
make test-integration
make test-e2e

# Generate coverage report
make test-coverage

# Test API endpoints
make api-test

# Test MCP functionality
make mcp-test
```

### Test Coverage Goals
- Unit Tests: 80%+ coverage
- API Tests: All endpoints tested
- Integration: Database and Redis
- E2E: Full workflows

## 🚢 Deployment

### Docker Deployment

```bash
# Build and run locally
make docker-build
docker run -p 8000:8000 ai-dev-team:latest

# Push to registry
make docker-push
```

### Kubernetes Deployment

```bash
# Deploy to cluster
make k8s-deploy

# Check deployment
kubectl get pods -n ai-dev-team
```

## 📊 Monitoring

The system integrates with shared monitoring infrastructure:

- **Metrics**: Prometheus + Grafana dashboards
- **Logs**: Structured logging to Loki
- **Traces**: Distributed tracing with Tempo
- **Alerts**: Configurable alerting rules

Access monitoring:
- Grafana: http://localhost:3000
- Prometheus: http://localhost:9090

## 🔧 Troubleshooting

### Common Issues

1. **Redis Connection Error**
   ```bash
   # For local Redis installation
   make redis-start
   make health-check
   ```
   
   **For Docker/Staging Redis Protected Mode Issue:**
   ```bash
   # Fix protected mode in staging infrastructure
   cd /path/to/create_staging
   # Edit config/redis/redis.conf: change "protected-mode yes" to "protected-mode no"
   docker-compose restart redis
   
   # Or disable temporarily
   docker exec staging_redis redis-cli config set protected-mode no
   ```

2. **API Key Not Found**
   ```bash
   # Check .env file
   grep ANTHROPIC_API_KEY .env
   ```

3. **tmux Sessions Stuck**
   ```bash
   make tmux-clean
   make tmux-list
   ```

4. **Module Import Errors**
   ```bash
   source venv/bin/activate
   make update-deps
   ```

### Debug Commands

```bash
# Full system check
make full-check

# Detailed troubleshooting
make troubleshoot

# Health status
make health-check
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `make test`
5. Submit a pull request

### Development Guidelines

- Follow API-first principles
- Maintain 80%+ test coverage
- Update documentation
- Use semantic versioning
- Add make commands for new features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Anthropic](https://www.anthropic.com/) for Claude AI
- [FastAPI](https://fastapi.tiangolo.com/) for the web framework
- [MCP](https://github.com/anthropics/mcp) for Claude Desktop integration

---

Built with ❤️ by AI Dev Team - Automating the future of software development