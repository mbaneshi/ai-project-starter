# 🚀 AI Project Starter Kit

A comprehensive, production-ready project initialization system designed for solo developers using AI-powered development tools like Cursor and Claude Code.

## 🎯 Overview

This starter kit embodies the best practices for building modern software in 2025, optimized for:
- **Solo developers** managing multiple startups
- **AI-first development** (80% AI-generated code)
- **Rapid iteration** with production-ready quality
- **Modular architecture** that scales from monolith to microservices

## ✨ Features

### 📋 Complete Project Templates
- Web Applications (Next.js 15 + Self-hosted Supabase)
- API Services (FastAPI 0.115+ + Self-hosted Stack)
- Mobile Apps (React Native CLI 3.2+ + Self-hosted)
- Desktop Applications (Electron + Self-hosted)
- CLI Tools (Python 3.12+ + Self-hosted APIs)
- Microservices (Node.js 20.5+ + Self-hosted Stack)
- **Complete Self-Hosted Stack** (Ubuntu, Traefik 3.0, Zitadel 2.0, Supabase Self-hosted, n8n Self-hosted, Redis, MinIO, Loki, Prometheus)

### 🤖 AI-Optimized
- Comprehensive prompt library
- Cursor IDE integration (`.cursorrules`)
- Claude Code compatibility
- Structured AI context management
- Reusable prompt templates

### 🏗️ Architecture Patterns
- Modular monolithic design
- Repository pattern
- Service layer architecture
- Event-driven communication
- Domain-driven design principles

### 📊 Built-in Monitoring
- Prometheus metrics
- Grafana dashboards
- Loki log aggregation
- Distributed tracing with Tempo
- Error tracking with Sentry
- Uptime monitoring

### 🔒 Security First
- Authentication & authorization templates
- Security headers configuration
- Input validation patterns
- Rate limiting
- Audit logging

### 🚢 DevOps Ready
- Docker containerization
- CI/CD pipelines (GitHub Actions)
- Environment management
- Automated testing
- Deployment scripts

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Docker & Docker Compose
- Git
- Node.js 20+ (for web projects)
- Make

### Installation

1. **Clone the starter kit**:
```bash
git clone https://github.com/yourusername/ai-project-starter.git
cd ai-project-starter
```

2. **Make the initialization script executable**:
```bash
chmod +x scripts/init-project.py
```

3. **Create a new project**:
```bash
python scripts/init-project.py my-awesome-app web
```

Available project types:
- `web` - Web Application (Next.js 15 + Self-hosted Supabase)
- `api` - API Service (FastAPI 0.115+ + Self-hosted Stack)
- `mobile` - Mobile App (React Native CLI 3.2+ + Self-hosted)
- `desktop` - Desktop Application (Electron + Self-hosted)
- `cli` - CLI Tool (Python 3.12+ + Self-hosted APIs)
- `microservice` - Microservice (Node.js 20.5+ + Self-hosted Stack)
- `self-hosted` - Complete Self-Hosted Stack (Ubuntu, Traefik 3.0, Zitadel 2.0, Supabase Self-hosted, n8n Self-hosted, Redis, MinIO, Loki, Prometheus)

4. **Navigate to your new project**:
```bash
cd my-awesome-app
```

5. **Use AI to generate the implementation**:
```bash
# With Claude Code
claude-code < initialize_*.md

# Or with Cursor
# Open the project in Cursor and use the PROJECT_INIT.md prompt
```

6. **Start developing**:
```bash
cp .env.example .env
make install
make dev
```

## 📁 Starter Kit Structure

```
ai-project-starter/
├── .ai/                          # AI configurations and prompts
│   ├── PROJECT_INIT.md          # Master initialization prompt
│   ├── ARCHITECTURE_RULES.md    # Architecture guidelines
│   └── prompts/                 # Reusable prompt templates
│       ├── generate-module.md   # Module generation prompt
│       ├── setup-monitoring.md  # Monitoring setup prompt
│       └── ...
├── templates/                    # Project type templates
│   ├── monolith-modular/
│   ├── nextjs-supabase/
│   ├── fastapi-postgres/
│   └── mobile-react-native/
├── scripts/                      # Utility scripts
│   └── init-project.py          # Project initialization script
├── .cursorrules                 # Cursor IDE rules
├── DAY_ZERO.md                  # Project checklist
└── README.md                    # This file
```

## 🎯 What Gets Generated

When you initialize a new project, you get:

### Project Structure
```
my-app/
├── src/                  # Application source
│   ├── modules/         # Feature modules
│   ├── shared/          # Shared utilities
│   └── infrastructure/ # Infrastructure code
├── tests/               # Test suites
├── docs/                # Documentation
├── deployment/          # Deployment configs
├── .ai/                 # AI prompts
├── docker-compose.yml   # Local development
├── Makefile            # Common commands
└── [config files]      # Various configurations
```

### Key Files Generated
- ✅ Complete Docker setup (dev, prod, monitoring)
- ✅ Comprehensive test configuration
- ✅ CI/CD pipeline (GitHub Actions)
- ✅ Monitoring stack (Prometheus, Grafana, Loki)
- ✅ Security configurations
- ✅ API documentation setup
- ✅ Database migrations
- ✅ Environment configuration

### Documentation
- README with setup instructions
- ROADMAP with 90-day plan
- IMPLEMENTATION for sprint tracking
- DECISIONS for architecture records
- OPERATIONS for deployment guide

## 💡 Usage Patterns

### Starting a New Feature
```bash
# Use the module generator prompt
cat .ai/prompts/generate-module.md | claude-code
```

### Setting Up Monitoring
```bash
# Use the monitoring setup prompt
cat .ai/prompts/setup-monitoring.md | claude-code
```

### Daily Workflow
```bash
# Morning: Review and plan
make monitor           # Check dashboards
git pull origin main   # Get latest changes

# Development
make dev              # Start environment
make test-watch       # Run tests continuously
make lint            # Check code quality

# Evening: Commit and push
make test            # Final test run
git add .
git commit -m "feat: your feature"
git push origin feature-branch
```

## 📊 Monitoring & Observability

Access your monitoring stack:
- **Grafana**: http://localhost:3001
- **Prometheus**: http://localhost:9090
- **Application**: http://localhost:3000

Pre-configured dashboards:
- System Overview
- Application Metrics
- Business KPIs
- Error Analysis
- Database Performance

## 🔧 Customization

### Adding a New Project Type

1. Edit `scripts/init-project.py`
2. Add your type to `PROJECT_STACKS`
3. Define stack, modules, and services
4. Create a template in `/templates`

### Modifying AI Prompts

1. Edit prompts in `.ai/prompts/`
2. Update `PROJECT_INIT.md` for initialization
3. Adjust `.cursorrules` for IDE integration

### Changing Architecture Patterns

1. Update `ARCHITECTURE_RULES.md`
2. Modify module templates
3. Adjust generation prompts

## 🏆 Best Practices

### For Solo Developers
- Use AI for 80% of code generation
- Focus on architecture and business logic
- Let AI handle boilerplate
- Review all generated code
- Maintain comprehensive tests

### Architecture
- Start with modular monolith
- Keep modules loosely coupled
- Use events for cross-module communication
- Design for eventual microservices
- Implement proper boundaries

### Development
- Use feature flags for all new features
- Deploy to staging first
- Monitor after deployment
- Keep documentation current
- Regular dependency updates

### Security
- Never commit secrets
- Use environment variables
- Implement rate limiting
- Audit log sensitive operations
- Regular security scans

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Update documentation
6. Submit a pull request

## 📚 Resources

### Documentation
- [AI Development Best Practices](./docs/AI_DEVELOPMENT_BEST_PRACTICES.md) - Comprehensive guide for AI-assisted development with SOLID principles, TDD, and quality standards
- [Architecture Patterns](./docs/architecture.md)
- [AI Development Guide](./docs/ai-development.md)
- [Security Best Practices](./docs/security.md)
- [Deployment Guide](./docs/deployment.md)

### External Resources
- [Claude Documentation](https://docs.anthropic.com)
- [Cursor IDE](https://cursor.sh)
- [Docker Documentation](https://docs.docker.com)
- [Kubernetes Documentation](https://kubernetes.io/docs)

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 🙏 Acknowledgments

This starter kit incorporates best practices from:
- The cloud-native community
- Modern DevOps practices
- AI-assisted development pioneers
- The open-source ecosystem
- [Template Starter Rule Prompt](https://github.com/mehdisalescale/templatepstarter-rule-prompt) - AI development best practices and SOLID principles

## 🚀 Start Building!

With this starter kit, you can:
- **Launch MVPs in hours**, not weeks
- **Maintain multiple projects** efficiently
- **Scale from prototype to production** seamlessly
- **Leverage AI** for maximum productivity
- **Focus on business logic**, not boilerplate

---

**Built with ❤️ for solo developers conquering the world, one startup at a time.**
