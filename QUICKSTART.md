# AI Dev Team - Quick Start Guide

Get your autonomous AI development team up and running in minutes! This guide will walk you through the fastest path to having 7 AI agents building your API-first application.

## 🚀 Prerequisites

Before starting, ensure you have:

```bash
# Check Python version (must be 3.12+)
python3 --version

# Check other requirements
redis-cli --version
tmux -V
git --version
make --version
```

If missing any prerequisites:
```bash
# macOS
brew install python@3.12 redis tmux

# Ubuntu/Debian
sudo apt-get install python3.12 redis-server tmux make
```

## ⚡ Fastest Setup (2 Minutes)

### Option 1: One-Command Magic ✨

```bash
# Clone the repository
git clone <repository-url> ai-dev-team
cd ai-dev-team

# Run complete setup
make quick-setup

# Start the AI team
make run
```

That's it! Your AI team is now building your application.

### Option 2: Using the Setup Script

```bash
cd ai-dev-team
chmod +x start_ai_team.sh
./start_ai_team.sh
```

## 📋 Step-by-Step Setup

If you prefer to understand each step:

### 1. Install Dependencies

```bash
# Create virtual environment and install packages
make install
```

This installs:
- All Python packages
- GitIngest for code analysis
- Jupyter for notebooks
- Testing frameworks
- MCP dependencies

### 2. Configure Environment

```bash
# Set up configuration
make configure
```

If you haven't added your API key yet:
```bash
# Edit .env file
nano .env
# Add your Anthropic API key: ANTHROPIC_API_KEY=sk-ant-...
```

### 3. Start Infrastructure

```bash
# Start shared staging services (if available)
make staging-start

# Start Redis
make redis-start

# Verify everything is running
make health-check
```

### 4. Create Initial Tasks

```bash
# Create starter tasks for the agents
make create-tasks
```

This creates tasks for:
- FastAPI project structure
- MCP server setup
- Documentation creation
- Testing framework
- Makefile automation

### 5. Launch the AI Team

```bash
# Start the orchestrator and all agents
make run
```

## 👀 Monitor Your AI Team

### Real-Time Monitoring

In a new terminal:
```bash
cd ai-dev-team
source venv/bin/activate
make monitor
```

This shows:
- Active agents and their status
- Current tasks being worked on
- Completed tasks
- System metrics

### View Individual Agents

See what each agent is doing:
```bash
# List all agent sessions
make tmux-list

# Attach to a specific agent
make tmux-attach AGENT=lead_developer
make tmux-attach AGENT=fastapi_developer
make tmux-attach AGENT=mcp_server_developer

# Available agents:
# - lead_developer
# - fastapi_developer
# - mcp_server_developer
# - make_command_builder
# - documentation_developer
# - e2e_tester
# - jupyter_developer
```

### Check Logs

```bash
# View system logs
make logs

# View specific agent logs
tail -f logs/lead_developer.log
tail -f logs/fastapi_developer.log
```

## 📁 Where's My Code?

The AI agents generate code in the `workspace/` directory:

```
workspace/
├── api/                  # FastAPI backend
│   ├── main.py          # Application entry point
│   ├── endpoints/       # API endpoints
│   ├── models/          # Database models
│   └── schemas/         # Pydantic schemas
├── mcp_server/          # MCP server for Claude
│   ├── server.py        # MCP server implementation
│   └── tools.py         # Registered tools
├── tests/               # Comprehensive test suite
│   ├── test_api.py      # API tests
│   ├── test_mcp.py      # MCP tests
│   └── test_e2e.py      # End-to-end tests
├── notebooks/           # Jupyter notebooks
│   └── api_testing.ipynb
└── docs/                # Generated documentation
    ├── API.md
    └── architecture.md
```

## 🎯 Common Tasks

### Define Your Project with AI Assistant

The easiest way to define your project is using the AI assistant:

```bash
# Have a conversation with Claude to define your project
make project-ai

# Create the tasks
make project-tasks

# Start building
make run
```

### Add New Features Manually

Create custom tasks for the agents:

```python
# Create a file: custom_tasks.py
from task_manager import TaskManager, TaskType, TaskPriority
from redis import Redis

redis_client = Redis.from_url("redis://localhost:6379/1")
task_manager = TaskManager(redis_client)

# Add a new feature task
task_manager.create_task(
    task_type=TaskType.FEATURE,
    description="Add user authentication with JWT tokens",
    priority=TaskPriority.HIGH
)

# Add a testing task
task_manager.create_task(
    task_type=TaskType.TESTING,
    description="Create integration tests for auth endpoints",
    priority=TaskPriority.MEDIUM
)
```

Run it:
```bash
./venv/bin/python custom_tasks.py
```

### Test the Generated Code

```bash
# Run all tests
make test

# Test API endpoints
make api-test

# Test MCP server
make mcp-test

# Generate coverage report
make test-coverage
```

### Work with Jupyter Notebooks

```bash
# Start Jupyter
make notebook

# Open browser at http://localhost:8888
# Navigate to workspace/notebooks/
```

## 🛠️ Useful Commands

### Development

```bash
make run              # Start AI team
make monitor          # Monitor agents
make logs             # View logs
make workspace-clean  # Clean generated code
make workspace-backup # Backup workspace
```

### Testing

```bash
make test             # Run all tests
make test-unit        # Unit tests only
make test-e2e         # End-to-end tests
make api-test         # API endpoint tests
make test-coverage    # Coverage report
```

### Infrastructure

```bash
make health-check     # System health
make redis-start      # Start Redis
make staging-status   # Check staging
make tmux-list        # List agents
make agent-status     # Agent status
```

### Code Quality

```bash
make lint             # Check code style
make format           # Format code
make security-check   # Security scan
```

## 🔧 Troubleshooting

### Issue: Redis Connection Error

```bash
# Solution
make redis-start
make health-check
```

### Issue: No API Key

```bash
# Solution
echo "Check your .env file:"
grep ANTHROPIC_API_KEY .env

# If missing, add it:
echo "ANTHROPIC_API_KEY=sk-ant-..." >> .env
```

### Issue: Agents Not Starting

```bash
# Solution
make tmux-clean
make tmux-list
make run
```

### Issue: Import Errors

```bash
# Solution
source venv/bin/activate
make update-deps
```

### Full System Check

```bash
# Run comprehensive diagnostics
make troubleshoot
make full-check
```

## 📊 What Happens Next?

Once running, the AI agents will:

1. **Create Project Structure** (5-10 min)
   - FastAPI application scaffold
   - MCP server structure
   - Test directories

2. **Implement Core Features** (15-30 min)
   - Health check endpoint
   - Basic CRUD operations
   - MCP tool registration

3. **Add Testing** (10-20 min)
   - Unit test setup
   - API test framework
   - Coverage configuration

4. **Generate Documentation** (5-10 min)
   - README updates
   - API documentation
   - Architecture diagrams

5. **Create Automation** (5-10 min)
   - Makefile commands
   - Docker configuration
   - CI/CD pipelines

## 🎉 Success Checklist

You'll know your AI team is working when you see:

- [ ] ✅ Multiple tmux sessions running (`make tmux-list`)
- [ ] ✅ Tasks being processed in monitor (`make monitor`)
- [ ] ✅ Code appearing in `workspace/` directory
- [ ] ✅ Logs showing agent activity (`make logs`)
- [ ] ✅ Git commits in workspace (`cd workspace && git log`)

## 🚀 Next Steps

1. **Monitor Progress**: Keep `make monitor` running to watch your agents work

2. **Explore Generated Code**: Check the `workspace/` directory regularly

3. **Run Tests**: Use `make test` to verify the generated code works

4. **Read Documentation**: Agents create docs in `workspace/docs/`

5. **Customize**: Add your own tasks and requirements

## 💡 Pro Tips

1. **Watch the Lead Developer**: This agent coordinates everything
   ```bash
   make tmux-attach AGENT=lead_developer
   ```

2. **Check Breaking Changes**: The notification system alerts agents
   ```bash
   grep "breaking change" logs/*.log
   ```

3. **Speed Up Development**: Add more specific tasks
   ```bash
   ./venv/bin/python custom_tasks.py
   ```

4. **Save Your Work**: Backup regularly
   ```bash
   make workspace-backup
   ```

## 🆘 Getting Help

- **Documentation**: See `README.md` for detailed information
- **Logs**: Check `logs/` directory for detailed agent activity
- **Health Check**: Run `make health-check` for system status
- **Troubleshoot**: Use `make troubleshoot` for automated fixes

---

Ready to see AI agents build your application? Run `make quick-setup && make run` and enjoy the show! 🎬