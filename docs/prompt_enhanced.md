# API-First Development Guidelines

## Initial Setup

Before starting development, ask:
1. Should a new GitHub repository be created?
2. What should the repository name be?
3. What is the primary purpose of the API?

After meaningful changes, commit and push code with detailed commit messages following the format:
`[Agent] Type: Description of changes`

## Documentation Requirements

Create and continuously maintain:
- `README.md` - Project overview with API-first focus
- `API.md` - Complete API documentation with OpenAPI specs
- `architecture.md` - System architecture emphasizing API design
- `implementation_plan.md` - Phased API development plan
- `quickstart.md` - API quickstart guide with curl examples
- `changelog.md` - Detailed API version history
- `docs/` directory containing:
  - API endpoint documentation
  - MCP server documentation
  - Integration guides
  - Testing documentation

## Configuration Management

### Central Configuration
- Use `.env` for local development- Use environment variables for production
- All API keys, endpoints, and configuration must use environment variables
- Never hardcode configuration values

### Environment Support
Maintain configurations for:
- `development` - Local development with shared staging services
- `staging` - Shared staging infrastructure
- `production` - Production deployment

## Shared Infrastructure Usage

Use the shared staging infrastructure repository at `https://github.com/username/create_staging`:

### Available Services
- **Redis** (port 6379) - API caching, rate limiting, session storage
- **PostgreSQL** (port 5432) - API data persistence
- **Grafana** (port 3000) - API metrics visualization
- **Prometheus** (port 9090) - API metrics collection
- **Loki** (port 3100) - API log aggregation
- **Tempo** (port 3200) - API request tracing

### Docker Integration
```yaml
networks:
  staging_network:
    external: true

services:
  api:
    networks:
      - staging_network
    environment:
      - REDIS_URL=redis://redis:6379
      - DATABASE_URL=postgresql://app_user:app_password@postgres:5432/app_db
```
## API-First Principles

### RESTful API Design
1. **Resource-Oriented URLs**
   - Use nouns, not verbs
   - Consistent pluralization
   - Hierarchical structure

2. **HTTP Methods**
   - GET for retrieval
   - POST for creation
   - PUT/PATCH for updates
   - DELETE for removal

3. **Status Codes**
   - 200 OK - Successful GET, PUT
   - 201 Created - Successful POST
   - 204 No Content - Successful DELETE
   - 400 Bad Request - Client error
   - 401 Unauthorized - Authentication required
   - 403 Forbidden - Authorization failed
   - 404 Not Found - Resource doesn't exist
   - 422 Unprocessable Entity - Validation error
   - 500 Internal Server Error - Server error

4. **Request/Response Format**
   - JSON as default content type
   - Consistent error response format:
   ```json
   {
     "error": {
       "code": "VALIDATION_ERROR",
       "message": "Human-readable error message",
       "details": {}
     }
   }
   ```
5. **API Versioning**
   - Version in URL path: `/api/v1/`
   - Maintain backward compatibility
   - Deprecation notices in headers

### FastAPI Implementation

1. **Project Structure**
   ```
   api/
   ├── __init__.py
   ├── main.py          # FastAPI app initialization
   ├── config.py        # Environment configuration
   ├── models/          # Pydantic models
   ├── schemas/         # API schemas
   ├── endpoints/       # API endpoints
   ├── services/        # Business logic
   ├── dependencies/    # Dependency injection
   └── middleware/      # Custom middleware
   ```

2. **Endpoint Organization**
   - Group related endpoints in modules
   - Use API routers for organization
   - Implement dependency injection
   - Add OpenAPI tags and descriptions

3. **Data Validation**
   - Use Pydantic for request/response validation
   - Create reusable schemas
   - Implement custom validators
   - Document all fields
4. **Authentication & Authorization**
   - JWT tokens for stateless auth
   - OAuth2 with Password flow
   - Role-based access control
   - API key authentication for services

### MCP Server Integration

1. **MCP Protocol Implementation**
   - Compatible with Claude Desktop
   - Python 3.12 required (not 3.13)
   - Implement all required MCP methods
   - Handle graceful degradation

2. **Tool Registration**
   - Register API operations as MCP tools
   - Provide clear tool descriptions
   - Include parameter schemas
   - Handle tool errors gracefully

## Development Standards

### Backend Development

1. **FastAPI Requirements**
   - API-first approach - all functionality exposed via REST
   - Clean microservice-like API design
   - Comprehensive OpenAPI documentation
   - Proper error handling and logging
   - Request/response validation with Pydantic

2. **Code Organization**
   - Follow clean architecture principles
   - Separate concerns (API, business logic, data)
   - Use dependency injection
   - Implement repository pattern for data access
3. **Testing Requirements**
   - Unit tests for all endpoints
   - Integration tests with test database
   - API contract tests
   - Performance tests for critical endpoints
   - Test coverage minimum 80%

### Logging & Monitoring

1. **Structured Logging**
   ```python
   # Console logging (human-readable)
   logger.info("Processing request", extra={"request_id": request_id})
   
   # Prometheus logging (JSON format)
   if prometheus_configured:
       metrics.log_json({"event": "request_processed", "request_id": request_id})
   ```

2. **Metrics Collection**
   - Request rate and latency
   - Error rates by endpoint
   - Database query performance
   - Cache hit rates
   - Resource utilization

3. **Distributed Tracing**
   - Trace all API requests
   - Include database queries
   - Track external service calls
   - Correlate with logs
### Make Commands

All operations must be available via Make commands in `./scripts/`:

```makefile
# Development
make setup          # Initial project setup
make dev            # Run development server
make test           # Run all tests
make test-unit      # Run unit tests
make test-e2e       # Run end-to-end tests
make test-coverage  # Generate coverage report

# API Operations  
make api-docs       # Generate API documentation
make api-test       # Test all API endpoints
make api-lint       # Lint API schemas

# MCP Operations
make mcp-start      # Start MCP server
make mcp-test       # Test MCP functionality
make mcp-validate   # Validate MCP configuration

# Docker & K8s
make docker-build   # Build Docker images
make docker-push    # Push to registry
make k8s-deploy     # Deploy to Kubernetes
make k8s-test       # Test deployment

# Documentation
make docs-build     # Build all documentation
make docs-serve     # Serve documentation locally
make docs-check     # Check documentation completeness
```
### Testing Strategy

1. **Unit Tests**
   - Test individual API endpoints
   - Mock external dependencies
   - Validate request/response schemas
   - Test error scenarios

2. **Integration Tests**
   - Test with real database
   - Test Redis integration
   - Test external service calls
   - End-to-end workflows

3. **E2E Tests**
   ```bash
   # API Tests with curl
   make test-api-health
   make test-api-crud
   make test-api-auth
   
   # MCP Tests
   make test-mcp-tools
   make test-mcp-integration
   ```

4. **Jupyter Notebooks**
   - Interactive API testing
   - Data visualization
   - Performance analysis
   - Tutorial notebooks

### CI/CD Requirements

GitHub Actions workflows:1. **On Pull Request**
   - Run linting
   - Run unit tests
   - Check documentation
   - Validate API schemas

2. **On Merge to Main**
   - Run full test suite
   - Build Docker images
   - Deploy to staging
   - Run E2E tests
   - Update documentation

3. **On Release**
   - Deploy to production
   - Run smoke tests
   - Update API version
   - Notify stakeholders

## Repository References

Key repositories to reference:
- FastAPI Templates: `https://github.com/tiangolo/full-stack-fastapi-template`
- MCP Examples: `https://github.com/anthropics/mcp-servers`
- API Best Practices: `https://github.com/microsoft/api-guidelines`
- Testing Patterns: `https://github.com/pytest-dev/pytest`

## Development Workflow

1. **API Design First**
   - Design API endpoints before implementation
   - Create OpenAPI specification
   - Get stakeholder approval
   - Generate client SDKs
2. **Test-Driven Development**
   - Write API tests first
   - Implement to pass tests
   - Refactor with confidence
   - Maintain high coverage

3. **Continuous Documentation**
   - Update API docs with changes
   - Keep examples current
   - Document breaking changes
   - Maintain migration guides

4. **Monitoring-Driven Development**
   - Add metrics for new features
   - Create dashboards before deployment
   - Set up alerts for anomalies
   - Track API usage patterns

## Notes

- Do not build mock services - mark with TODO and list in README
- React frontends only if needed - API-first means API is primary
- All scripts must be in `./scripts/` directory
- Follow semantic versioning for API versions
- Ensure backward compatibility or provide migration paths