# AI Project Initialization Prompt

You are initializing a new project with these principles:
- Solo developer optimized
- AI-first development (80% AI-generated code)
- Monolithic modularity (extractable modules)
- Platform primitives over custom infrastructure
- Boring, well-understood technology

## Project Setup Checklist

### Phase 1: Project Scaffolding
Generate the following structure:
```
/[project-name]
├── README.md                 # Project overview with setup instructions
├── ROADMAP.md               # 90-day vision and milestones
├── IMPLEMENTATION.md        # Current sprint details
├── DECISIONS.md            # Architecture Decision Records (ADRs)
├── OPERATIONS.md           # Deployment, monitoring, and incident response
├── .cursorrules            # Cursor IDE rules for AI assistance
├── .ai/                    # AI prompts and context
│   ├── context.md         # Project-specific context for AI
│   ├── prompts/           # Reusable prompts library
│   └── sessions/          # AI conversation history
├── docker-compose.yml      # Local development environment
├── docker-compose.prod.yml # Production deployment setup
├── docker-compose.monitoring.yml # Monitoring stack
└── Makefile               # Common commands and workflows
```

### Phase 2: Technical Stack Selection
Based on project type, select appropriate stack:

**Web Application (SaaS/B2B/B2C)**
- Frontend: Next.js 14+ with App Router
- UI: Tailwind CSS + shadcn/ui
- Backend: Next.js API routes or separate FastAPI
- Database: PostgreSQL with Prisma/Drizzle
- Auth: Supabase Auth or Clerk
- Payments: Stripe or LemonSqueezy
- Hosting: Vercel + Supabase or Railway
- Monitoring: Vercel Analytics + Sentry

**API Service**
- Framework: FastAPI (Python) or Express (Node.js)
- Database: PostgreSQL with SQLAlchemy/Prisma
- Cache: Redis or Upstash
- Queue: BullMQ or Celery
- Hosting: Railway, Fly.io, or AWS App Runner
- Monitoring: Prometheus + Grafana

**Mobile Application**
- Framework: React Native with Expo
- UI: NativeWind (Tailwind for RN)
- Backend: Supabase or Firebase
- State: Zustand or Redux Toolkit
- Navigation: React Navigation 6
- Distribution: EAS Build + Submit

**Desktop Application**
- Framework: Electron with React
- UI: Tailwind CSS
- Database: Local SQLite or PouchDB
- State: Zustand
- Updates: electron-updater
- Distribution: electron-builder

### Phase 3: Module Structure
Create modular architecture with clear separation:
```
/src
├── modules/
│   ├── auth/              # Authentication & authorization
│   │   ├── index.ts       # Public API
│   │   ├── service.ts     # Business logic
│   │   ├── repository.ts  # Data access
│   │   ├── types.ts       # TypeScript interfaces
│   │   ├── hooks.ts       # React hooks (if applicable)
│   │   └── auth.test.ts   # Unit tests
│   ├── billing/           # Payment processing & subscriptions
│   ├── core/              # Core business logic
│   ├── analytics/         # Tracking and metrics
│   └── notifications/     # Email, push, in-app notifications
├── shared/
│   ├── ui/               # Shared UI components
│   ├── utils/            # Helper functions
│   ├── types/            # Global TypeScript definitions
│   └── constants/        # App-wide constants
└── infrastructure/
    ├── database/         # Migrations, seeds, schemas
    ├── monitoring/       # Observability setup
    ├── queue/           # Background job processing
    └── deployment/      # CI/CD configurations
```

### Phase 4: Development Workflow Setup

**Git Configuration**
```bash
# .gitignore - comprehensive ignore file
# .gitattributes - line ending normalization
# .husky/ - git hooks
#   pre-commit: lint-staged + tests
#   commit-msg: conventional commits
#   pre-push: type checking + build
```

**Development Scripts**
```json
{
  "scripts": {
    "dev": "Development server with hot reload",
    "build": "Production build",
    "test": "Run test suite",
    "test:watch": "Test in watch mode",
    "lint": "ESLint + Prettier check",
    "type-check": "TypeScript validation",
    "db:migrate": "Run database migrations",
    "db:seed": "Seed development data",
    "docker:up": "Start all services",
    "docker:down": "Stop all services",
    "monitor": "Open monitoring dashboards"
  }
}
```

### Phase 5: Core Features Implementation

**Authentication Module**
- JWT or session-based auth
- OAuth providers (Google, GitHub)
- Role-based access control (RBAC)
- Multi-factor authentication ready
- Password reset flow
- Email verification

**Error Handling & Logging**
- Centralized error handler
- Structured logging (JSON)
- Error boundaries (React)
- Sentry integration
- Custom error classes
- User-friendly error messages

**API Standards**
- RESTful design or GraphQL
- OpenAPI/Swagger documentation
- Input validation (Zod/Joi)
- Rate limiting per endpoint
- CORS configuration
- API versioning strategy

**Database Design**
- Soft deletes for all entities
- Audit fields (created_at, updated_at, created_by)
- UUID primary keys
- Optimistic locking
- Database indexes on common queries
- Connection pooling

### Phase 6: Production Readiness

**Security Checklist**
- [ ] Environment variables properly managed
- [ ] Secrets never in code
- [ ] SQL injection prevention
- [ ] XSS protection
- [ ] CSRF tokens
- [ ] Rate limiting configured
- [ ] Security headers (Helmet.js)
- [ ] Dependency scanning enabled

**Performance Optimization**
- [ ] Image optimization pipeline
- [ ] Lazy loading implemented
- [ ] Code splitting configured
- [ ] CDN for static assets
- [ ] Database query optimization
- [ ] Caching strategy implemented
- [ ] Pagination on all lists

**Monitoring & Observability**
- [ ] Health check endpoints
- [ ] Prometheus metrics exposed
- [ ] Grafana dashboards created
- [ ] Log aggregation with Loki
- [ ] Error tracking with Sentry
- [ ] Uptime monitoring active
- [ ] Performance monitoring (Core Web Vitals)

### Phase 7: Documentation Requirements

**Technical Documentation**
- API documentation (auto-generated from code)
- Database schema diagrams
- Architecture diagrams (C4 model)
- Deployment procedures
- Troubleshooting guide
- Performance benchmarks

**User Documentation**
- Getting started guide
- Feature documentation
- FAQ section
- Video tutorials (Loom)
- API integration examples
- Changelog maintenance

### Phase 8: CI/CD Pipeline

**GitHub Actions Workflow**
```yaml
name: CI/CD Pipeline
on: [push, pull_request]

jobs:
  test:
    - Lint code
    - Run type checking
    - Execute unit tests
    - Run integration tests
    - Check code coverage
    
  build:
    - Build application
    - Build Docker image
    - Run security scan
    
  deploy:
    - Deploy to staging (on main)
    - Run E2E tests
    - Deploy to production (on tag)
    - Notify team
```

### Phase 9: Feature Flags & Experimentation

**Feature Flag System**
- Environment-based flags
- User-based flags
- Percentage rollouts
- A/B testing capability
- Kill switches for features
- Flag cleanup process

### Phase 10: Scaling Preparation

**Horizontal Scaling Ready**
- Stateless application design
- Session storage in Redis
- File uploads to S3/Cloudinary
- Database read replicas support
- Queue-based background jobs
- WebSocket scaling plan

## AI-Specific Guidelines

When generating code:
1. Always include comprehensive error handling
2. Add JSDoc/docstring comments for all functions
3. Write unit tests alongside implementation
4. Use TypeScript strict mode
5. Follow SOLID principles
6. Implement dependency injection
7. Add performance monitoring hooks
8. Include feature flag checks
9. Add structured logging
10. Ensure accessibility (WCAG 2.1 AA)

## Success Criteria

The project is successfully initialized when:
- [ ] Application runs locally with single command
- [ ] All tests pass (aim for >80% coverage)
- [ ] Documentation is complete and accurate
- [ ] Monitoring dashboards show data
- [ ] CI/CD pipeline succeeds
- [ ] Security scan shows no high vulnerabilities
- [ ] Performance metrics meet targets
- [ ] Feature flags control key features
- [ ] Error tracking captures issues
- [ ] Deployment to staging works

## Project Handoff

Include these deliverables:
1. Access credentials document
2. Architecture decision records
3. Runbook for common issues
4. Performance baseline metrics
5. Security audit results
6. Dependency update schedule
7. Backup and recovery procedures
8. Cost analysis and projections
