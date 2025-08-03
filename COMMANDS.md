# AI Dev Team Make Commands

This document lists all available make commands for the AI Dev Team project.

## Quick Start

| Command | Description |
|---------|-------------|
| `make quick-setup` | One-command complete setup |
| `make run` | Start the AI Dev Team |

## Setup & Installation

| Command | Description |
|---------|-------------|
| `make configure` | Configure environment |
| `make install` | Install dependencies |
| `make setup` | Run initial setup |
| `make update-deps` | Update all dependencies |

## Development

| Command | Description |
|---------|-------------|
| `make create-tasks` | Create initial tasks |
| `make logs` | View system logs |
| `make monitor` | Monitor agent activity |
| `make project-ai` | AI assistant to help define project |
| `make project-ai-full` | Full-featured AI assistant |
| `make project-new` | Create new project definition |
| `make project-tasks` | Create tasks from project definition |
| `make run` | Start the orchestrator |
| `make workspace-clean` | Clean workspace directory |

## Infrastructure

| Command | Description |
|---------|-------------|
| `make redis-start` | Start local Redis |
| `make redis-stop` | Stop local Redis |
| `make staging-start` | Start staging infrastructure |
| `make staging-status` | Check staging status |
| `make staging-stop` | Stop staging infrastructure |

## Agent Management

| Command | Description |
|---------|-------------|
| `make agent-start` | Start a single agent |
| `make agent-status` | Check agent status |
| `make agents-assign` | Create task assignment for Lead Developer |
| `make agents-restart` | Restart agents (CLEARS all tasks!) |
| `make agents-restart-safe` | Restart agents (preserves tasks) |
| `make agents-start` | Start all AI agents |
| `make agents-status` | Show agent status and task counts |
| `make agents-stop` | Stop all AI agents gracefully |
| `make queues-clear` | Clear all Redis task queues |
| `make queues-status` | Show Redis queue status |
| `make tmux-attach` | Attach to specific agent (Ctrl+B,D to exit) |
| `make tmux-clean` | Clean up agent sessions |
| `make tmux-list` | List agent sessions |

## Monitoring & Logging

| Command | Description |
|---------|-------------|
| `make logs` | Tail all log files |
| `make logs-debug` | View debug-level logs |
| `make monitor` | Basic agent monitoring |
| `make monitor-enhanced` | Enhanced monitor with notifications |
| `make monitor-feedback` | Monitor task completion & errors |
| `make monitor-lead` | Monitor Lead Developer notifications |
| `make test-feedback` | Test agent feedback mechanism |
| `make test-logging` | Test enhanced logging system |
| `make test-notifications` | Test notification system |

## Testing

| Command | Description |
|---------|-------------|
| `make api-test` | Test API endpoints |
| `make mcp-test` | Test MCP server |
| `make test` | Run all tests |
| `make test-coverage` | Generate coverage report |
| `make test-e2e` | Run end-to-end tests |
| `make test-integration` | Run integration tests |
| `make test-unit` | Run unit tests |

## Documentation

| Command | Description |
|---------|-------------|
| `make api-docs` | Generate API documentation |
| `make docs` | Generate all documentation |

## Code Quality

| Command | Description |
|---------|-------------|
| `make format` | Format code |
| `make lint` | Run linting |
| `make security-check` | Run security checks |

## Deployment

| Command | Description |
|---------|-------------|
| `make docker-build` | Build Docker images |
| `make docker-push` | Push to registry |
| `make k8s-deploy` | Deploy to Kubernetes |

## Utilities

| Command | Description |
|---------|-------------|
| `make backup` | Backup workspace |
| `make clean` | Clean all generated files |
| `make commands-export` | Export commands to COMMANDS.md |
| `make health-check` | System health check |
| `make list-commands` | List all commands with details |
| `make notebook` | Start Jupyter notebook |
| `make restore` | Restore from backup |
| `make troubleshoot` | Troubleshoot issues |

## Git Operations

| Command | Description |
|---------|-------------|
| `make git-commit` | Commit changes |
| `make git-push` | Push to remote |
| `make git-setup` | Setup git repository |

## CI/CD

| Command | Description |
|---------|-------------|
| `make cd` | Run CD pipeline |
| `make ci` | Run CI pipeline |
| `make full-check` | Complete validation |

