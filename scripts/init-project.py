#!/usr/bin/env python3
"""
AI Project Initializer
Initialize a new project with AI-powered code generation
"""

import os
import sys
import json
import shutil
import subprocess
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

class AIProjectInitializer:
    """Initialize projects with AI assistance"""
    
    # Project type configurations
    PROJECT_STACKS = {
        "web": {
            "name": "Web Application (Next.js 15 + Self-hosted Supabase)",
            "stack": "Next.js 15, TypeScript, Tailwind CSS, Self-hosted Supabase, Traefik, Zitadel",
            "modules": ["auth", "billing", "admin", "analytics"],
            "services": ["postgresql", "redis", "minio", "traefik", "zitadel"],
            "ports": {"app": 3000, "db": 5432, "redis": 6379, "minio": 9000, "traefik": 80, "zitadel": 8080}
        },
        "api": {
            "name": "API Service (FastAPI + Self-hosted Stack)",
            "stack": "FastAPI 0.115+, PostgreSQL, SQLAlchemy, Alembic, Traefik, Zitadel, MinIO",
            "modules": ["auth", "core", "webhooks", "automation"],
            "services": ["postgresql", "redis", "minio", "traefik", "zitadel", "n8n"],
            "ports": {"app": 8000, "db": 5432, "redis": 6379, "minio": 9000, "traefik": 80, "zitadel": 8080, "n8n": 5678}
        },
        "mobile": {
            "name": "Mobile App (React Native CLI + Self-hosted)",
            "stack": "React Native CLI 3.2+, TypeScript, Self-hosted Supabase, Zitadel",
            "modules": ["auth", "offline-sync", "push-notifications", "file-upload"],
            "services": ["supabase", "minio", "zitadel"],
            "ports": {"metro": 8081, "supabase": 54321, "minio": 9000, "zitadel": 8080}
        },
        "desktop": {
            "name": "Desktop Application (Electron + Self-hosted)",
            "stack": "Electron, React, TypeScript, Self-hosted Supabase, MinIO",
            "modules": ["auth", "local-storage", "auto-updater", "file-sync"],
            "services": ["supabase", "minio"],
            "ports": {"app": 3000, "supabase": 54321, "minio": 9000}
        },
        "cli": {
            "name": "CLI Tool (Python + Self-hosted APIs)",
            "stack": "Python 3.12+, Click, Rich, Self-hosted APIs, MinIO",
            "modules": ["commands", "config", "output", "file-operations"],
            "services": ["minio"],
            "ports": {"minio": 9000}
        },
        "microservice": {
            "name": "Microservice (Node.js + Self-hosted Stack)",
            "stack": "Node.js 20.5+, Express, PostgreSQL, Redis, Traefik, Zitadel",
            "modules": ["api", "queue", "events", "auth"],
            "services": ["postgresql", "redis", "traefik", "zitadel"],
            "ports": {"app": 3000, "db": 5432, "redis": 6379, "traefik": 80, "zitadel": 8080}
        },
        "self-hosted": {
            "name": "Complete Self-Hosted Stack",
            "stack": "Ubuntu, Traefik 3.0, Zitadel 2.0, FastAPI, Next.js 15, React Native CLI, Supabase Self-hosted, n8n Self-hosted, Redis, MinIO, Loki, Prometheus",
            "modules": ["auth", "api", "web", "mobile", "automation", "monitoring", "storage"],
            "services": ["traefik", "zitadel", "supabase", "n8n", "redis", "minio", "loki", "prometheus", "grafana"],
            "ports": {"traefik": 80, "zitadel": 8080, "supabase": 54321, "n8n": 5678, "redis": 6379, "minio": 9000, "loki": 3100, "prometheus": 9090, "grafana": 3001}
        }
    }
    
    def __init__(self, project_name: str, project_type: str = "web"):
        """Initialize the project initializer"""
        self.project_name = project_name
        self.project_type = project_type
        self.root_path = Path(project_name)
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if project_type not in self.PROJECT_STACKS:
            print(f"❌ Unknown project type: {project_type}")
            print(f"Available types: {', '.join(self.PROJECT_STACKS.keys())}")
            sys.exit(1)
    
    def create_directory_structure(self):
        """Create the complete project directory structure"""
        directories = [
            # Root directories
            "src",
            "tests",
            "docs",
            "scripts",
            "config",
            
            # Source structure
            "src/modules",
            "src/shared",
            "src/shared/ui",
            "src/shared/utils",
            "src/shared/types",
            "src/shared/constants",
            "src/infrastructure",
            "src/infrastructure/database",
            "src/infrastructure/monitoring",
            "src/infrastructure/queue",
            
            # Module directories
            *[f"src/modules/{module}" for module in self.PROJECT_STACKS[self.project_type]["modules"]],
            
            # Development
            ".ai",
            ".ai/prompts",
            ".ai/sessions",
            ".github",
            ".github/workflows",
            ".vscode",
            
            # Assets
            "public",
            "assets",
            
            # Deployment
            "deployment",
            "deployment/docker",
            "deployment/k8s",
            "deployment/terraform",
        ]
        
        for directory in directories:
            dir_path = self.root_path / directory
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"📁 Created: {directory}")
    
    def create_base_files(self):
        """Create base configuration files"""
        files = {
            "README.md": self._generate_readme(),
            "ROADMAP.md": self._generate_roadmap(),
            "IMPLEMENTATION.md": self._generate_implementation(),
            "DECISIONS.md": self._generate_decisions(),
            "OPERATIONS.md": self._generate_operations(),
            ".gitignore": self._generate_gitignore(),
            ".env.example": self._generate_env_example(),
            "Makefile": self._generate_makefile(),
            "docker-compose.yml": self._generate_docker_compose(),
            "docker-compose.prod.yml": self._generate_docker_compose_prod(),
            "docker-compose.monitoring.yml": self._generate_docker_compose_monitoring(),
            ".cursorrules": self._generate_cursor_rules(),
            ".ai/context.md": self._generate_ai_context(),
        }
        
        for filename, content in files.items():
            file_path = self.root_path / filename
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.write_text(content)
            print(f"📄 Created: {filename}")
    
    def _generate_readme(self) -> str:
        """Generate README.md content"""
        stack = self.PROJECT_STACKS[self.project_type]
        return f"""# {self.project_name}

## 📋 Overview
{stack['name']} built with {stack['stack']}

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 20+ (for web/mobile projects)
- Python 3.11+ (for Python projects)
- Make

### Setup
```bash
# Clone the repository
git clone <repository-url>
cd {self.project_name}

# Copy environment variables
cp .env.example .env

# Install dependencies and start services
make install
make dev
```

The application will be available at:
- Application: http://localhost:{stack['ports'].get('app', 3000)}
{self._generate_service_urls()}

## 🏗️ Architecture

### Technology Stack
- **Stack**: {stack['stack']}
- **Modules**: {', '.join(stack['modules'])}
- **Services**: {', '.join(stack['services']) if stack['services'] else 'None (standalone)'}

### Project Structure
```
{self.project_name}/
├── src/                 # Application source code
│   ├── modules/        # Feature modules
│   ├── shared/         # Shared utilities and components
│   └── infrastructure/ # Infrastructure code
├── tests/              # Test suites
├── docs/               # Documentation
├── scripts/            # Utility scripts
├── deployment/         # Deployment configurations
└── config/            # Configuration files
```

## 📚 Documentation
- [Roadmap](./ROADMAP.md) - Project vision and milestones
- [Implementation](./IMPLEMENTATION.md) - Current sprint details
- [Architecture Decisions](./DECISIONS.md) - ADRs
- [Operations](./OPERATIONS.md) - Deployment and monitoring

## 🧪 Testing
```bash
# Run all tests
make test

# Run with coverage
make test-coverage

# Run specific test file
make test-file FILE=path/to/test
```

## 🚢 Deployment
```bash
# Build for production
make build

# Deploy to staging
make deploy-staging

# Deploy to production
make deploy-production
```

## 📊 Monitoring
- Grafana: http://localhost:3001
- Prometheus: http://localhost:9090
- Logs: `make logs`

## 🤝 Contributing
Please read [CONTRIBUTING.md](./CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.
"""
    
    def _generate_roadmap(self) -> str:
        """Generate ROADMAP.md content"""
        return f"""# {self.project_name} Roadmap

## 🎯 Vision
[Describe the long-term vision for this project]

## 📅 90-Day Plan

### Month 1: Foundation (Days 1-30)
#### Week 1-2: Setup & Infrastructure
- [ ] Complete project setup and configuration
- [ ] Set up CI/CD pipeline
- [ ] Configure monitoring and logging
- [ ] Set up development environment documentation

#### Week 3-4: Core Features
- [ ] Implement authentication module
- [ ] Create basic CRUD operations
- [ ] Set up database schema and migrations
- [ ] Implement error handling and logging

### Month 2: Feature Development (Days 31-60)
#### Week 5-6: Business Logic
- [ ] Implement core business features
- [ ] Add payment processing (if applicable)
- [ ] Create admin dashboard
- [ ] Implement notification system

#### Week 7-8: Integration & Testing
- [ ] External service integrations
- [ ] Comprehensive testing suite
- [ ] Performance optimization
- [ ] Security audit

### Month 3: Polish & Launch (Days 61-90)
#### Week 9-10: Beta Testing
- [ ] Internal beta testing
- [ ] Bug fixes and improvements
- [ ] Documentation completion
- [ ] Load testing

#### Week 11-12: Production Launch
- [ ] Production deployment
- [ ] Monitoring setup
- [ ] Launch communications
- [ ] Post-launch support

## 🏁 Milestones

### Milestone 1: MVP (Week 4)
- Core functionality working
- Basic authentication
- Database operations
- Minimal UI/API

### Milestone 2: Beta (Week 8)
- All features implemented
- Testing complete
- Documentation ready
- Performance acceptable

### Milestone 3: Production (Week 12)
- Production deployed
- Monitoring active
- Users onboarded
- Support processes in place

## 📊 Success Metrics
- [ ] Response time <200ms (p95)
- [ ] 99.9% uptime
- [ ] Zero critical security issues
- [ ] 80%+ test coverage
- [ ] 100 active users (first month)

## 🔄 Future Phases

### Phase 2 (Months 4-6)
- Advanced features
- Mobile app (if applicable)
- API v2
- International expansion

### Phase 3 (Months 7-12)
- Scale to 10,000 users
- Enterprise features
- Advanced analytics
- AI/ML features

## 📝 Notes
- Priorities may shift based on user feedback
- Security and performance are non-negotiable
- Focus on user experience throughout
"""
    
    def _generate_implementation(self) -> str:
        """Generate IMPLEMENTATION.md content"""
        return f"""# Current Sprint Implementation

## Sprint: Foundation Setup
**Duration**: 2 weeks
**Started**: {datetime.now().strftime("%Y-%m-%d")}

## 🎯 Sprint Goals
1. Complete project setup
2. Implement authentication
3. Create basic CRUD operations
4. Set up monitoring

## 📋 Tasks

### In Progress
- [ ] Set up authentication module
  - [ ] JWT implementation
  - [ ] User registration
  - [ ] Login/logout
  - [ ] Password reset
- [ ] Database schema design
  - [ ] User model
  - [ ] Core entities
  - [ ] Migrations setup

### To Do
- [ ] API endpoints
- [ ] Error handling
- [ ] Logging setup
- [ ] Docker configuration
- [ ] CI/CD pipeline
- [ ] Unit tests
- [ ] Integration tests
- [ ] Documentation

### Done
- [x] Project initialization
- [x] Directory structure
- [x] Base configuration files

## 🏗️ Architecture Decisions

### Authentication Strategy
**Decision**: Use JWT with refresh tokens
**Reasoning**: Stateless, scalable, works well with microservices
**Alternatives considered**: Sessions, OAuth only

### Database Choice
**Decision**: PostgreSQL
**Reasoning**: ACID compliance, JSON support, strong ecosystem
**Alternatives considered**: MySQL, MongoDB

### Deployment Strategy
**Decision**: Docker containers with orchestration
**Reasoning**: Consistent environments, easy scaling
**Alternatives considered**: Serverless, VMs

## 🐛 Known Issues
- [ ] Issue #1: [Description]
- [ ] Issue #2: [Description]

## 📝 Notes
- Focus on getting authentication right first
- Keep modules loosely coupled
- Write tests as you go
- Document API endpoints immediately

## 📊 Sprint Metrics
- Story points completed: 0/21
- Test coverage: 0%
- Technical debt items: 0

## 🔄 Next Sprint Planning
- Advanced features
- Performance optimization
- Security hardening
- User feedback incorporation
"""
    
    def _generate_decisions(self) -> str:
        """Generate DECISIONS.md for Architecture Decision Records"""
        return f"""# Architecture Decision Records

## ADR-001: Monolithic Modular Architecture
**Date**: {datetime.now().strftime("%Y-%m-%d")}
**Status**: Accepted

### Context
Starting a new project that needs to be developed quickly but may need to scale in the future.

### Decision
We will use a modular monolithic architecture that can be split into microservices later.

### Consequences
- **Positive**: Faster initial development, easier debugging, simpler deployment
- **Negative**: May need refactoring for scale, all modules in same process
- **Neutral**: Need to maintain module boundaries strictly

---

## ADR-002: TypeScript/Python for Type Safety
**Date**: {datetime.now().strftime("%Y-%m-%d")}
**Status**: Accepted

### Context
Need to reduce runtime errors and improve developer experience.

### Decision
Use TypeScript for JavaScript projects and Python with type hints.

### Consequences
- **Positive**: Catch errors at compile time, better IDE support, self-documenting code
- **Negative**: Slight learning curve, more verbose code
- **Neutral**: Need to maintain type definitions

---

## ADR-003: PostgreSQL as Primary Database
**Date**: {datetime.now().strftime("%Y-%m-%d")}
**Status**: Accepted

### Context
Need a reliable, feature-rich database that supports both relational and JSON data.

### Decision
Use PostgreSQL for all persistent storage needs.

### Consequences
- **Positive**: ACID compliance, JSON support, extensions available, strong community
- **Negative**: May be overkill for simple use cases
- **Neutral**: Need to tune for performance

---

## ADR-004: Docker for Development and Deployment
**Date**: {datetime.now().strftime("%Y-%m-%d")}
**Status**: Accepted

### Context
Need consistent environments across development, staging, and production.

### Decision
Use Docker containers for all services and Docker Compose for orchestration.

### Consequences
- **Positive**: Environment consistency, easy scaling, isolation
- **Negative**: Learning curve, resource overhead
- **Neutral**: Need to maintain Dockerfiles

---

## Template for New ADRs

## ADR-XXX: [Title]
**Date**: YYYY-MM-DD
**Status**: Proposed | Accepted | Deprecated | Superseded

### Context
[What is the issue that we're seeing that is motivating this decision?]

### Decision
[What is the decision that we're making?]

### Consequences
- **Positive**: [What becomes easier or more possible?]
- **Negative**: [What becomes harder or less possible?]
- **Neutral**: [What doesn't change significantly but is worth noting?]

### Alternatives Considered
1. [Alternative 1]: [Why not chosen]
2. [Alternative 2]: [Why not chosen]
"""
    
    def _generate_operations(self) -> str:
        """Generate OPERATIONS.md content"""
        return f"""# Operations Guide

## 🚀 Deployment

### Prerequisites
- Docker and Docker Compose installed
- Access to deployment servers
- Environment variables configured
- SSL certificates ready

### Deployment Process

#### 1. Staging Deployment
```bash
# Build and test
make build
make test

# Deploy to staging
make deploy-staging

# Run smoke tests
make test-staging
```

#### 2. Production Deployment
```bash
# Create release tag
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0

# Deploy to production
make deploy-production

# Verify deployment
make health-check-production
```

### Rollback Process
```bash
# Quick rollback to previous version
make rollback

# Or specify version
make rollback VERSION=v1.0.0
```

## 📊 Monitoring

### Key Metrics
- **Response Time**: Target <200ms p95
- **Error Rate**: Target <0.1%
- **Availability**: Target 99.9%
- **CPU Usage**: Alert if >80%
- **Memory Usage**: Alert if >80%
- **Disk Usage**: Alert if >85%

### Dashboards
- **Grafana**: http://localhost:3001
  - System Overview
  - Application Metrics
  - Business Metrics
  - Error Analysis

### Alerts
Critical alerts are sent to:
- Slack: #alerts channel
- Email: ops-team@example.com
- PagerDuty: for on-call rotation

## 🔍 Troubleshooting

### Common Issues

#### High Memory Usage
```bash
# Check memory usage
docker stats

# Restart affected service
docker-compose restart [service]

# Check for memory leaks
make profile-memory
```

#### Slow Database Queries
```bash
# Check slow query log
make db-slow-queries

# Analyze query plan
make db-explain QUERY="SELECT ..."

# Update statistics
make db-analyze
```

#### High Error Rate
```bash
# Check error logs
make logs-errors

# Check Sentry for details
open https://sentry.io/organizations/[org]/issues/
```

## 🔄 Maintenance

### Regular Tasks

#### Daily
- [ ] Check monitoring dashboards
- [ ] Review error logs
- [ ] Verify backups completed

#### Weekly
- [ ] Update dependencies
- [ ] Security scan
- [ ] Performance review
- [ ] Clean up old logs

#### Monthly
- [ ] Disaster recovery test
- [ ] Security audit
- [ ] Performance benchmarking
- [ ] Documentation review

### Backup and Recovery

#### Backup Schedule
- **Database**: Every 6 hours
- **Files**: Daily
- **Full System**: Weekly

#### Backup Verification
```bash
# Test backup restoration
make backup-test

# Verify backup integrity
make backup-verify
```

#### Recovery Process
```bash
# Restore database
make db-restore BACKUP=backup_20250101_120000.sql

# Restore files
make files-restore BACKUP=files_20250101.tar.gz
```

## 🔐 Security

### Security Checklist
- [ ] SSL certificates valid
- [ ] Security headers configured
- [ ] Dependencies up to date
- [ ] No known vulnerabilities
- [ ] Access logs reviewed
- [ ] Firewall rules correct

### Incident Response

#### 1. Detection
- Monitor alerts
- Check logs
- User reports

#### 2. Containment
```bash
# Isolate affected service
make isolate SERVICE=[name]

# Block suspicious IPs
make firewall-block IP=[address]
```

#### 3. Investigation
```bash
# Gather logs
make incident-logs INCIDENT_ID=[id]

# Create timeline
make incident-timeline INCIDENT_ID=[id]
```

#### 4. Recovery
```bash
# Apply fixes
git checkout -b hotfix/security-issue

# Deploy fix
make deploy-hotfix
```

#### 5. Post-Mortem
- Document what happened
- Identify root cause
- Create prevention plan
- Update runbooks

## 📈 Scaling

### Horizontal Scaling
```bash
# Scale service replicas
docker-compose up -d --scale app=3

# Or with Kubernetes
kubectl scale deployment app --replicas=3
```

### Performance Tuning
```bash
# Database optimization
make db-optimize

# Cache warming
make cache-warm

# CDN cache purge
make cdn-purge
```

## 📞 On-Call

### On-Call Responsibilities
1. Monitor alerts
2. First response within 15 minutes
3. Escalate if needed
4. Document actions taken

### Escalation Path
1. On-call engineer
2. Team lead
3. Engineering manager
4. CTO

### Contact Information
- On-call phone: +1-xxx-xxx-xxxx
- Slack: #oncall
- PagerDuty: [link]

## 📝 Runbooks

### Service Restart
```bash
# Graceful restart
make restart-graceful SERVICE=[name]

# Hard restart
docker-compose restart [service]
```

### Database Migration
```bash
# Run migration
make db-migrate

# Rollback if needed
make db-rollback
```

### Cache Clear
```bash
# Clear all caches
make cache-clear

# Clear specific cache
make cache-clear-key KEY=[pattern]
```

## 🔧 Tools

### Useful Commands
```bash
# View logs
make logs SERVICE=[name]

# SSH to container
make shell SERVICE=[name]

# Database console
make db-console

# Redis CLI
make redis-cli
```

### Debugging
```bash
# Enable debug mode
export DEBUG=true
make dev

# Profile performance
make profile

# Memory dump
make heap-dump
```
"""
    
    def _generate_env_example(self) -> str:
        """Generate .env.example file"""
        stack = self.PROJECT_STACKS[self.project_type]
        return f"""# Environment Configuration
# Copy this file to .env and update values

# Application
NODE_ENV=development
APP_NAME={self.project_name}
APP_URL=http://localhost:{stack['ports'].get('app', 3000)}
PORT={stack['ports'].get('app', 3000)}
LOG_LEVEL=debug

# Security
JWT_SECRET=your-secret-key-change-in-production
JWT_EXPIRE=7d
REFRESH_TOKEN_SECRET=your-refresh-secret
ENCRYPTION_KEY=your-encryption-key

# Database
DATABASE_URL=postgresql://user:password@localhost:{stack['ports'].get('db', 5432)}/{self.project_name}
DATABASE_POOL_MIN=2
DATABASE_POOL_MAX=10

# Redis (if applicable)
REDIS_URL=redis://localhost:{stack['ports'].get('redis', 6379)}/0

# Email
SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_USER=
SMTP_PASSWORD=
EMAIL_FROM=noreply@example.com

# External Services
STRIPE_API_KEY=
STRIPE_WEBHOOK_SECRET=
SENTRY_DSN=
POSTHOG_API_KEY=

# Feature Flags
ENABLE_ANALYTICS=true
ENABLE_BETA_FEATURES=false
ENABLE_DEBUG_MODE=true

# Rate Limiting
RATE_LIMIT_WINDOW=15m
RATE_LIMIT_MAX=100

# Monitoring
PROMETHEUS_PORT=9090
GRAFANA_PORT=3001
"""
    
    def _generate_gitignore(self) -> str:
        """Generate .gitignore file"""
        return """# Dependencies
node_modules/
vendor/
venv/
.venv/
env/
*.egg-info/
dist/
build/

# Environment
.env
.env.local
.env.*.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store
Thumbs.db

# Build outputs
*.log
*.pid
*.seed
*.pid.lock
.cache/
.next/
.nuxt/
.output/
out/
dist/
build/
*.pyc
__pycache__/

# Testing
coverage/
.coverage
.pytest_cache/
.phpunit.result.cache
test-results/
*.lcov

# Database
*.db
*.sqlite
*.sqlite3

# Logs
logs/
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
pnpm-debug.log*

# Runtime
.pnp
.pnp.js
.yarn/cache
.yarn/unplugged
.yarn/build-state.yml
.yarn/install-state.gz

# Misc
.dockerignore
*.bak
*.tmp
*.temp
.terraform/
*.tfstate
*.tfstate.backup

# OS
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Project specific
uploads/
temp/
cache/
sessions/
"""
    
    def _generate_makefile(self) -> str:
        """Generate Makefile with common commands"""
        return """# Makefile for project automation

.PHONY: help
help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \\033[36m%-20s\\033[0m %s\\n", $$1, $$2}'

.PHONY: install
install: ## Install all dependencies
	@echo "Installing dependencies..."
	@if [ -f package.json ]; then npm install; fi
	@if [ -f requirements.txt ]; then pip install -r requirements.txt; fi
	@if [ -f Gemfile ]; then bundle install; fi
	@echo "Dependencies installed!"

.PHONY: dev
dev: ## Start development environment
	@echo "Starting development environment..."
	docker-compose up -d
	@echo "Development environment started!"
	@echo "Application: http://localhost:3000"

.PHONY: stop
stop: ## Stop development environment
	@echo "Stopping development environment..."
	docker-compose down
	@echo "Development environment stopped!"

.PHONY: restart
restart: stop dev ## Restart development environment

.PHONY: build
build: ## Build for production
	@echo "Building for production..."
	docker-compose -f docker-compose.prod.yml build
	@echo "Production build complete!"

.PHONY: test
test: ## Run all tests
	@echo "Running tests..."
	@if [ -f package.json ]; then npm test; fi
	@if [ -f pytest.ini ]; then pytest; fi
	@echo "Tests complete!"

.PHONY: test-coverage
test-coverage: ## Run tests with coverage
	@echo "Running tests with coverage..."
	@if [ -f package.json ]; then npm run test:coverage; fi
	@if [ -f pytest.ini ]; then pytest --cov; fi
	@echo "Coverage report generated!"

.PHONY: lint
lint: ## Run linters
	@echo "Running linters..."
	@if [ -f package.json ]; then npm run lint; fi
	@if [ -f .pylintrc ]; then pylint src/; fi
	@echo "Linting complete!"

.PHONY: format
format: ## Format code
	@echo "Formatting code..."
	@if [ -f package.json ]; then npm run format; fi
	@if [ -f .black ]; then black .; fi
	@echo "Formatting complete!"

.PHONY: clean
clean: ## Clean build artifacts
	@echo "Cleaning build artifacts..."
	rm -rf dist/ build/ *.egg-info/ .coverage coverage/ .pytest_cache/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	@echo "Clean complete!"

.PHONY: db-migrate
db-migrate: ## Run database migrations
	@echo "Running database migrations..."
	docker-compose exec app npm run migrate
	@echo "Migrations complete!"

.PHONY: db-seed
db-seed: ## Seed database with test data
	@echo "Seeding database..."
	docker-compose exec app npm run seed
	@echo "Database seeded!"

.PHONY: db-reset
db-reset: ## Reset database
	@echo "Resetting database..."
	docker-compose exec app npm run db:reset
	@echo "Database reset!"

.PHONY: logs
logs: ## View application logs
	docker-compose logs -f app

.PHONY: logs-all
logs-all: ## View all container logs
	docker-compose logs -f

.PHONY: shell
shell: ## Open shell in app container
	docker-compose exec app /bin/bash

.PHONY: db-console
db-console: ## Open database console
	docker-compose exec db psql -U postgres -d app

.PHONY: monitor
monitor: ## Open monitoring dashboards
	@echo "Opening monitoring dashboards..."
	open http://localhost:3001  # Grafana
	open http://localhost:9090  # Prometheus

.PHONY: deploy-staging
deploy-staging: ## Deploy to staging
	@echo "Deploying to staging..."
	./scripts/deploy.sh staging
	@echo "Staging deployment complete!"

.PHONY: deploy-production
deploy-production: ## Deploy to production
	@echo "Deploying to production..."
	@read -p "Are you sure? [y/N] " confirm && [ "$$confirm" = "y" ] || exit 1
	./scripts/deploy.sh production
	@echo "Production deployment complete!"

.PHONY: backup
backup: ## Create backup
	@echo "Creating backup..."
	./scripts/backup.sh
	@echo "Backup complete!"

.PHONY: restore
restore: ## Restore from backup
	@echo "Restoring from backup..."
	./scripts/restore.sh
	@echo "Restore complete!"
"""
    
    def _generate_docker_compose(self) -> str:
        """Generate docker-compose.yml"""
        stack = self.PROJECT_STACKS[self.project_type]
        services = []
        
        # Add database service if needed
        if "postgresql" in stack["services"]:
            services.append("""
  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: ${DB_NAME:-app}
      POSTGRES_USER: ${DB_USER:-postgres}
      POSTGRES_PASSWORD: ${DB_PASSWORD:-postgres}
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5
""")
        
        # Add Redis if needed
        if "redis" in stack["services"]:
            services.append("""
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5
""")
        
        # Add RabbitMQ if needed
        if "rabbitmq" in stack["services"]:
            services.append("""
  rabbitmq:
    image: rabbitmq:3-management-alpine
    ports:
      - "5672:5672"
      - "15672:15672"
    environment:
      RABBITMQ_DEFAULT_USER: ${RABBITMQ_USER:-admin}
      RABBITMQ_DEFAULT_PASS: ${RABBITMQ_PASS:-admin}
    volumes:
      - rabbitmq_data:/var/lib/rabbitmq
""")
        
        volumes_section = """
volumes:"""
        if "postgresql" in stack["services"]:
            volumes_section += "\n  postgres_data:"
        if "redis" in stack["services"]:
            volumes_section += "\n  redis_data:"
        if "rabbitmq" in stack["services"]:
            volumes_section += "\n  rabbitmq_data:"
        
        return f"""version: '3.8'

services:
  app:
    build:
      context: .
      dockerfile: Dockerfile.dev
    ports:
      - "{stack['ports'].get('app', 3000)}:{stack['ports'].get('app', 3000)}"
    environment:
      - NODE_ENV=development
      - DATABASE_URL=${{DATABASE_URL}}
      - REDIS_URL=${{REDIS_URL}}
    volumes:
      - .:/app
      - /app/node_modules
    depends_on:
      - db
      - redis
    command: npm run dev
{"".join(services)}
{volumes_section}

networks:
  default:
    name: {self.project_name}_network
"""
    
    def _generate_docker_compose_prod(self) -> str:
        """Generate docker-compose.prod.yml"""
        return """version: '3.8'

services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
      args:
        - NODE_ENV=production
    ports:
      - "${PORT:-3000}:${PORT:-3000}"
    environment:
      - NODE_ENV=production
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:${PORT:-3000}/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
"""
    
    def _generate_docker_compose_monitoring(self) -> str:
        """Generate docker-compose.monitoring.yml"""
        return """version: '3.8'

services:
  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./config/prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
    restart: unless-stopped

  grafana:
    image: grafana/grafana:latest
    ports:
      - "3001:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=${GRAFANA_PASSWORD:-admin}
      - GF_INSTALL_PLUGINS=redis-datasource
    volumes:
      - grafana_data:/var/lib/grafana
      - ./config/grafana/provisioning:/etc/grafana/provisioning
    depends_on:
      - prometheus
    restart: unless-stopped

  loki:
    image: grafana/loki:latest
    ports:
      - "3100:3100"
    volumes:
      - ./config/loki-config.yml:/etc/loki/local-config.yaml
      - loki_data:/loki
    command: -config.file=/etc/loki/local-config.yaml
    restart: unless-stopped

  promtail:
    image: grafana/promtail:latest
    volumes:
      - ./config/promtail-config.yml:/etc/promtail/config.yml
      - /var/log:/var/log
      - /var/lib/docker/containers:/var/lib/docker/containers:ro
    command: -config.file=/etc/promtail/config.yml
    restart: unless-stopped

  node-exporter:
    image: prom/node-exporter:latest
    ports:
      - "9100:9100"
    restart: unless-stopped

  cadvisor:
    image: gcr.io/cadvisor/cadvisor:latest
    ports:
      - "8080:8080"
    volumes:
      - /:/rootfs:ro
      - /var/run:/var/run:ro
      - /sys:/sys:ro
      - /var/lib/docker/:/var/lib/docker:ro
      - /dev/disk/:/dev/disk:ro
    privileged: true
    restart: unless-stopped

volumes:
  prometheus_data:
  grafana_data:
  loki_data:
"""
    
    def _generate_cursor_rules(self) -> str:
        """Generate .cursorrules file"""
        return """# Cursor AI Assistant Rules for this Project

## Project Context
This is a production-ready application built with modern best practices.
Follow these rules when generating or modifying code.

## Code Quality Standards
1. Every function must have error handling
2. Include TypeScript types or Python type hints
3. Write unit tests alongside implementation
4. Add comprehensive documentation
5. Follow functional programming where appropriate
6. Keep functions under 50 lines
7. Keep files under 300 lines

## Security Requirements
1. Always validate input
2. Use parameterized queries
3. Implement rate limiting
4. Add audit logging for sensitive operations
5. Never log sensitive data
6. Use environment variables for secrets

## Performance Guidelines
1. Implement pagination (default: 20 items)
2. Add caching where appropriate
3. Optimize database queries
4. Use indexes for frequent queries
5. Implement lazy loading
6. Monitor response times

## Project-Specific Patterns
- Use dependency injection
- Follow repository pattern for data access
- Implement service layer for business logic
- Use feature flags for new features
- Emit events for important state changes

## Testing Requirements
- Minimum 80% code coverage
- Test happy path, edge cases, and errors
- Mock external dependencies
- Include integration tests for critical paths

## When Modifying Code
1. Understand the impact before changing
2. Preserve existing functionality
3. Update tests to match changes
4. Update documentation
5. Consider backward compatibility

## AI Collaboration
- Explain complex logic with comments
- Flag potential issues or trade-offs
- Suggest simpler alternatives when possible
- Generate code in small, testable chunks
"""
    
    def _generate_ai_context(self) -> str:
        """Generate AI context file"""
        stack = self.PROJECT_STACKS[self.project_type]
        return f"""# AI Context for {self.project_name}

## Project Overview
**Type**: {stack['name']}
**Stack**: {stack['stack']}
**Created**: {datetime.now().strftime("%Y-%m-%d")}

## Architecture
- Modular monolithic architecture
- Repository pattern for data access
- Service layer for business logic
- Event-driven communication between modules
- Docker-based deployment

## Key Modules
{chr(10).join(f"- **{module}**: [Description needed]" for module in stack['modules'])}

## Development Workflow
1. All code must pass linting and tests
2. Use feature branches and pull requests
3. Require code review before merging
4. Deploy to staging before production
5. Monitor after deployment

## Testing Strategy
- Unit tests for all business logic
- Integration tests for API endpoints
- E2E tests for critical user flows
- Performance tests before major releases

## Deployment
- Staging: Automatic on main branch
- Production: Manual trigger with approval
- Rollback: Automated with previous version

## Standards and Conventions
- Use conventional commits
- Follow REST API conventions
- Use semantic versioning
- Document all architectural decisions
- Keep dependencies up to date

## Performance Targets
- Response time: <200ms p95
- Uptime: 99.9%
- Error rate: <0.1%
- Test coverage: >80%

## Security Requirements
- All data encrypted in transit and at rest
- Authentication required for all endpoints
- Rate limiting on all public endpoints
- Regular security audits
- Dependency scanning in CI/CD

## Current Focus
[Add current sprint goals and priorities]

## Known Issues
[List any known issues or technical debt]

## Future Improvements
[List planned enhancements and features]
"""
    
    def _generate_service_urls(self) -> str:
        """Generate service URLs for README"""
        stack = self.PROJECT_STACKS[self.project_type]
        urls = []
        
        if "postgresql" in stack["services"]:
            urls.append(f"- Database: postgresql://localhost:{stack['ports'].get('db', 5432)}")
        if "redis" in stack["services"]:
            urls.append(f"- Redis: redis://localhost:{stack['ports'].get('redis', 6379)}")
        if "rabbitmq" in stack["services"]:
            urls.append("- RabbitMQ Management: http://localhost:15672")
        
        return "\n".join(urls)
    
    def generate_ai_prompt(self) -> str:
        """Generate the AI prompt for project initialization"""
        stack = self.PROJECT_STACKS[self.project_type]
        
        prompt = f"""
Create a complete {stack['name']} project named '{self.project_name}' with the following specifications:

## Technology Stack
{stack['stack']}

## Required Modules
{', '.join(stack['modules'])}

## Project Structure
Use the modular monolithic architecture pattern with clear separation of concerns.
Each module should be independently extractable for future microservices migration.

## Implementation Requirements

1. **Setup Complete Application Structure**:
   - Create all necessary directories
   - Generate all configuration files
   - Set up Docker environment
   - Configure CI/CD pipeline
   - Initialize git repository

2. **Implement Core Modules**:
{chr(10).join(f"   - {module}: Complete implementation with service, repository, controller, and tests" for module in stack['modules'])}

3. **Database Setup**:
   - Design schema with audit fields
   - Create migration files
   - Implement soft deletes
   - Add necessary indexes
   - Include seed data

4. **API Implementation**:
   - RESTful endpoints for all modules
   - Input validation on all endpoints
   - Comprehensive error handling
   - API documentation (OpenAPI/Swagger)
   - Rate limiting
   - Authentication and authorization

5. **Testing Suite**:
   - Unit tests (>80% coverage)
   - Integration tests
   - E2E tests for critical paths
   - Performance tests
   - Security tests

6. **Monitoring & Observability**:
   - Prometheus metrics
   - Structured logging
   - Health check endpoints
   - Grafana dashboards
   - Error tracking with Sentry

7. **Security Implementation**:
   - JWT authentication with refresh tokens
   - Role-based access control
   - Input sanitization
   - SQL injection prevention
   - XSS protection
   - CSRF protection
   - Security headers

8. **Performance Optimization**:
   - Database query optimization
   - Caching strategy
   - Pagination on all lists
   - Lazy loading
   - Response compression

9. **Documentation**:
   - README with setup instructions
   - API documentation
   - Architecture diagrams
   - Deployment guide
   - Contributing guidelines

10. **DevOps & Deployment**:
    - Dockerfile with multi-stage build
    - Docker Compose for local development
    - CI/CD with GitHub Actions
    - Environment-specific configurations
    - Automated testing in pipeline
    - Security scanning
    - Automated deployment to staging

## Specific Features to Include

### Authentication Module
- User registration with email verification
- Login/logout with JWT
- Password reset flow
- OAuth integration ready
- Multi-factor authentication ready
- Session management

### Error Handling
- Centralized error handler
- Custom error classes
- User-friendly error messages
- Error logging and tracking
- Graceful degradation

### Feature Flags
- Environment-based flags
- User-specific flags
- Gradual rollout capability
- A/B testing ready
- Kill switches

### Business Logic
- Transaction support
- Event emission for state changes
- Audit logging
- Business rule validation
- Data consistency checks

## Code Quality Requirements
- TypeScript strict mode or Python type hints
- ESLint/Prettier or Black/isort configuration
- Pre-commit hooks
- Code review checklist
- Conventional commits
- Semantic versioning

## Performance Targets
- Response time <200ms (p95)
- Support 1000 req/s
- 99.9% uptime
- <0.1% error rate

## Generate These Files

### Core Files
1. Complete source code for all modules
2. Comprehensive test suites
3. Database migrations and seeds
4. API documentation
5. Docker configurations
6. CI/CD workflows
7. Monitoring configurations
8. Deployment scripts

### Configuration Files
- package.json / requirements.txt
- tsconfig.json / pyproject.toml
- .eslintrc.js / .pylintrc
- jest.config.js / pytest.ini
- docker-compose.yml (dev, prod, monitoring)
- Kubernetes manifests (optional)
- Terraform configurations (optional)

### Documentation
- README.md
- CONTRIBUTING.md
- API.md
- DEPLOYMENT.md
- TROUBLESHOOTING.md

Make this production-ready from day one. Include all best practices, security measures, and operational excellence patterns. The code should be clean, well-documented, and thoroughly tested.
"""
        
        return prompt
    
    def save_ai_prompt(self):
        """Save the AI prompt to a file"""
        prompt = self.generate_ai_prompt()
        prompt_file = self.root_path / f"initialize_{self.timestamp}.md"
        prompt_file.write_text(prompt)
        print(f"📝 AI prompt saved to: {prompt_file}")
        return prompt_file
    
    def initialize(self):
        """Run the complete initialization process"""
        print(f"\n🚀 Initializing {self.project_name} as {self.PROJECT_STACKS[self.project_type]['name']}")
        print("=" * 60)
        
        # Create project structure
        print("\n📁 Creating project structure...")
        self.create_directory_structure()
        
        # Create base files
        print("\n📄 Creating configuration files...")
        self.create_base_files()
        
        # Generate and save AI prompt
        print("\n🤖 Generating AI prompt...")
        prompt_file = self.save_ai_prompt()
        
        # Initialize git repository
        print("\n🔧 Initializing git repository...")
        subprocess.run(["git", "init"], cwd=self.root_path, capture_output=True)
        subprocess.run(["git", "add", "."], cwd=self.root_path, capture_output=True)
        subprocess.run(["git", "commit", "-m", "Initial project setup"], cwd=self.root_path, capture_output=True)
        
        print("\n✅ Project initialization complete!")
        print("=" * 60)
        print("\n📋 Next steps:")
        print(f"1. cd {self.project_name}")
        print(f"2. Review and update .env file")
        print(f"3. Run the AI prompt with: claude-code < {prompt_file.name}")
        print("4. Run: make install && make dev")
        
        if self.project_type == "self-hosted":
            print("\n🚀 Self-Hosted Stack Setup:")
            print("1. Copy templates/self-hosted/ to your project")
            print("2. Update domain names in configuration files")
            print("3. Generate SSL certificates and update secrets")
            print("4. Run: docker network create traefik")
            print("5. Run: docker-compose -f complete-stack.yml up -d")
            print("6. Access services:")
            print("   - Web App: https://yourdomain.com")
            print("   - API: https://api.yourdomain.com")
            print("   - Auth: https://auth.yourdomain.com")
            print("   - Storage: https://storage.yourdomain.com")
            print("   - Automation: https://automation.yourdomain.com")
            print("   - Monitoring: https://monitor.yourdomain.com")
        
        print("\n🎯 Your project is ready for AI-powered development!")


def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage: python init-project.py <project-name> [project-type]")
        print("\nAvailable project types:")
        for key, value in AIProjectInitializer.PROJECT_STACKS.items():
            print(f"  - {key}: {value['name']}")
        sys.exit(1)
    
    project_name = sys.argv[1]
    project_type = sys.argv[2] if len(sys.argv) > 2 else "web"
    
    # Check if project directory already exists
    if Path(project_name).exists():
        response = input(f"⚠️  Directory '{project_name}' already exists. Overwrite? (y/N): ")
        if response.lower() != 'y':
            print("Initialization cancelled.")
            sys.exit(0)
        shutil.rmtree(project_name)
    
    # Initialize the project
    initializer = AIProjectInitializer(project_name, project_type)
    initializer.initialize()


if __name__ == "__main__":
    main()
