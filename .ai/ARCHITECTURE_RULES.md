# Architecture Rules and Constraints

## Core Principles

### 1. Simplicity Over Cleverness
- Choose boring technology that works
- Prefer explicit over implicit
- Optimize for readability and maintainability
- Avoid premature optimization
- Use patterns AI understands well

### 2. Modular Monolith First
- Start with a monolith, prepare for microservices
- Each module should be independently extractable
- Clear boundaries between modules
- Shared kernel pattern for common functionality
- Event-driven communication between modules

### 3. Platform Primitives
- Use managed services over self-hosted when possible
- Leverage platform features (Vercel Edge, Supabase Realtime)
- Prefer SaaS for non-core functionality
- Focus engineering effort on domain logic
- Buy vs build: always buy if not core differentiator

## Technical Constraints

### Database Design
```sql
-- Every table must have these fields
created_at TIMESTAMP DEFAULT NOW()
updated_at TIMESTAMP DEFAULT NOW()
deleted_at TIMESTAMP NULL -- soft deletes
version INTEGER DEFAULT 1 -- optimistic locking

-- Use UUIDs for primary keys
id UUID PRIMARY KEY DEFAULT gen_random_uuid()

-- Naming conventions
table_names -- plural, snake_case
column_names -- snake_case
index_names -- idx_table_column
foreign_keys -- fk_table_reference
```

### API Design
```typescript
// All endpoints must follow this pattern
interface APIResponse<T> {
  success: boolean;
  data?: T;
  error?: {
    code: string;
    message: string;
    details?: unknown;
  };
  metadata?: {
    timestamp: string;
    version: string;
    requestId: string;
  };
}

// Pagination standard
interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  pageSize: number;
  hasMore: boolean;
}
```

### Error Handling
```typescript
// Custom error classes for each module
class AuthenticationError extends BaseError {
  constructor(message: string, code: string) {
    super(message, code, 401);
  }
}

// Always catch and handle appropriately
try {
  await riskyOperation();
} catch (error) {
  logger.error('Operation failed', { error, context });
  
  // User-facing error
  throw new UserFacingError('Something went wrong', 'OPERATION_FAILED');
}
```

### Testing Strategy
```typescript
// Test file structure
describe('ModuleName', () => {
  describe('FunctionName', () => {
    it('should handle happy path', async () => {});
    it('should handle edge case', async () => {});
    it('should handle error case', async () => {});
  });
});

// Coverage requirements
// - Unit tests: 80% minimum
// - Integration tests: Critical paths
// - E2E tests: User journeys
```

## Code Organization

### Module Structure
```
/module-name
├── index.ts           # Public API (exports)
├── service.ts         # Business logic
├── repository.ts      # Data access layer
├── controller.ts      # HTTP/GraphQL handlers
├── validators.ts      # Input validation schemas
├── types.ts          # TypeScript definitions
├── errors.ts         # Module-specific errors
├── events.ts         # Event definitions
├── module-name.test.ts # Tests
└── README.md         # Module documentation
```

### Dependency Rules
- Core modules cannot depend on feature modules
- Feature modules can depend on core modules
- Shared modules cannot depend on any other module
- Infrastructure modules can be used by all
- Circular dependencies are forbidden

### Import Order
```typescript
// 1. Node built-ins
import fs from 'fs';
import path from 'path';

// 2. External packages
import express from 'express';
import { z } from 'zod';

// 3. Internal modules
import { AuthService } from '@/modules/auth';
import { logger } from '@/shared/logger';

// 4. Relative imports
import { helperFunction } from './utils';
import type { LocalType } from './types';
```

## Performance Guidelines

### Database Queries
- Always use parameterized queries
- Include LIMIT on all SELECT queries
- Use database indexes for frequent queries
- Implement query result caching
- Monitor slow queries (>100ms)
- Use connection pooling

### API Performance
- Response time targets: p50 <200ms, p99 <1s
- Implement request/response compression
- Use ETags for cache validation
- Add rate limiting per user/IP
- Implement pagination (default: 20 items)
- Stream large responses

### Frontend Performance
- Lazy load below-the-fold content
- Code split at route level
- Optimize images (WebP, AVIF)
- Implement virtual scrolling for long lists
- Use React.memo() strategically
- Debounce user input handlers

## Security Requirements

### Authentication & Authorization
- Use JWT with refresh tokens
- Implement RBAC (Role-Based Access Control)
- Session timeout after inactivity
- Rate limit authentication attempts
- Log all authentication events
- Support MFA (Multi-Factor Authentication)

### Data Protection
- Encrypt sensitive data at rest
- Use HTTPS for all communication
- Implement CSRF protection
- Sanitize all user input
- Use parameterized database queries
- Implement field-level encryption for PII

### Security Headers
```typescript
// Required security headers
app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      defaultSrc: ["'self'"],
      styleSrc: ["'self'", "'unsafe-inline'"],
      scriptSrc: ["'self'"],
      imgSrc: ["'self'", "data:", "https:"],
    },
  },
  hsts: {
    maxAge: 31536000,
    includeSubDomains: true,
    preload: true,
  },
}));
```

## Monitoring & Observability

### Logging Standards
```typescript
// Structured logging format
logger.info('User action performed', {
  userId: user.id,
  action: 'UPDATE_PROFILE',
  timestamp: new Date().toISOString(),
  metadata: {
    ip: req.ip,
    userAgent: req.headers['user-agent'],
  },
});

// Log levels
// ERROR: System errors requiring attention
// WARN: Degraded performance or non-critical issues
// INFO: Significant application events
// DEBUG: Detailed diagnostic information
```

### Metrics Collection
```typescript
// Required metrics for all services
metrics.increment('http.requests', { 
  method: req.method, 
  route: req.route.path,
  status: res.statusCode 
});

metrics.histogram('http.request.duration', duration, {
  method: req.method,
  route: req.route.path,
});

metrics.gauge('database.connections.active', pool.activeConnections);
```

### Health Checks
```typescript
// Required health check endpoints
GET /health/live    # Is service running?
GET /health/ready   # Is service ready to accept traffic?
GET /health/startup # Has service completed initialization?

// Health check response
{
  "status": "healthy|degraded|unhealthy",
  "version": "1.2.3",
  "timestamp": "2025-01-01T00:00:00Z",
  "checks": {
    "database": "healthy",
    "cache": "healthy",
    "queue": "degraded"
  }
}
```

## Development Workflow

### Git Commit Convention
```
<type>(<scope>): <subject>

<body>

<footer>

Types: feat, fix, docs, style, refactor, perf, test, chore
Scope: module name or area of change
Subject: imperative mood, no period
Body: what and why vs how
Footer: breaking changes, issue references
```

### Pull Request Standards
- PR title follows commit convention
- Description includes what, why, and testing done
- Screenshots for UI changes
- Link to related issue/ticket
- Passes all CI checks
- Has at least one approval
- Squash merge to main

### Code Review Checklist
- [ ] Follows architecture patterns
- [ ] Has adequate test coverage
- [ ] Includes error handling
- [ ] Updates documentation
- [ ] No security vulnerabilities
- [ ] Performance impact considered
- [ ] Backward compatibility maintained
- [ ] Feature flag implemented (if needed)

## AI Development Guidelines

### Prompt Engineering
```markdown
When generating code, always:
1. Include type definitions
2. Add comprehensive error handling
3. Write corresponding tests
4. Include JSDoc comments
5. Follow project conventions
6. Consider edge cases
7. Add logging statements
8. Include performance considerations
9. Check for security implications
10. Provide example usage
```

### AI Code Review
```markdown
Before accepting AI-generated code, verify:
- [ ] Logic is correct and complete
- [ ] No hallucinated APIs or methods
- [ ] Follows project patterns
- [ ] Error handling is appropriate
- [ ] Tests actually test the functionality
- [ ] No obvious security issues
- [ ] Performance is acceptable
- [ ] Documentation is accurate
```

## Migration Strategy

### Database Migrations
```sql
-- Migrations must be:
-- 1. Reversible (with down migration)
-- 2. Idempotent (can run multiple times)
-- 3. Non-breaking (backward compatible)
-- 4. Tested in staging first

-- Example migration
BEGIN;
  -- Add column with default
  ALTER TABLE users 
  ADD COLUMN IF NOT EXISTS email_verified BOOLEAN DEFAULT false;
  
  -- Create index concurrently
  CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_users_email_verified 
  ON users(email_verified);
COMMIT;
```

### API Versioning
```typescript
// URL versioning for major changes
/api/v1/users
/api/v2/users

// Header versioning for minor changes
Accept: application/vnd.api+json;version=1.2

// Deprecation notice
res.setHeader('Sunset', 'Sat, 31 Dec 2025 23:59:59 GMT');
res.setHeader('Deprecation', 'version="1.0"');
```

## Deployment Strategy

### Environment Configuration
```yaml
# Environment hierarchy
development:
  - Local development
  - All features enabled
  - Verbose logging
  
staging:
  - Production-like environment
  - Feature flags for testing
  - Moderate logging
  
production:
  - Stable features only
  - Minimal logging
  - Performance optimized
```

### Zero-Downtime Deployment
1. Blue-green deployment for major changes
2. Rolling updates for minor changes
3. Database migrations run before deployment
4. Health checks before traffic routing
5. Automatic rollback on failure
6. Canary releases for high-risk changes

## Cost Optimization

### Resource Management
- Use autoscaling based on metrics
- Implement caching aggressively
- Optimize database queries
- Use CDN for static assets
- Compress all responses
- Archive old data to cold storage
- Monitor and alert on cost spikes

### Vendor Lock-in Mitigation
- Abstract vendor services behind interfaces
- Use standard protocols (S3 API, SQL)
- Keep vendor-specific code isolated
- Document migration paths
- Regular backup exports
- Multi-cloud ready architecture

## Documentation Requirements

### Code Documentation
```typescript
/**
 * Processes user registration with email verification
 * 
 * @param {RegisterDTO} data - User registration data
 * @returns {Promise<User>} Created user object
 * @throws {ValidationError} If data is invalid
 * @throws {ConflictError} If email already exists
 * 
 * @example
 * const user = await registerUser({
 *   email: 'user@example.com',
 *   password: 'SecurePass123!',
 *   name: 'John Doe'
 * });
 */
```

### API Documentation
- OpenAPI/Swagger specification
- Postman collection maintained
- Example requests and responses
- Error code documentation
- Rate limit documentation
- Authentication guide

### Architecture Documentation
- C4 model diagrams
- Data flow diagrams
- Sequence diagrams for complex flows
- Decision records (ADRs)
- Runbooks for common issues
- Disaster recovery procedures
