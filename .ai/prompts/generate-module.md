# Generate Module Prompt

Use this prompt to generate a complete, production-ready module for your application.

---

## Prompt Template

Generate a complete module for **[MODULE_NAME]** with the following requirements:

### Module Purpose
[Describe what this module does and its business value]

### File Structure Required
```
/src/modules/[module-name]/
├── index.ts           # Public API exports
├── service.ts         # Business logic layer
├── repository.ts      # Data access layer
├── controller.ts      # HTTP/GraphQL handlers
├── validators.ts      # Input validation schemas
├── types.ts          # TypeScript interfaces and types
├── errors.ts         # Module-specific error classes
├── events.ts         # Event definitions for pub/sub
├── utils.ts          # Module-specific utilities
├── constants.ts      # Module constants and enums
├── [module].test.ts  # Comprehensive unit tests
└── README.md         # Module documentation
```

### Technical Requirements

#### Service Layer
- Implement business logic with clear method names
- Use dependency injection for repository
- Handle all business rules and validations
- Emit events for important state changes
- Include transaction support where needed
- Add performance monitoring hooks
- Implement proper error handling with custom errors

#### Repository Layer  
- Data access using repository pattern
- Support for transactions
- Query builders for complex queries
- Pagination support on list methods
- Soft delete support
- Include database indexes hints in comments
- Connection pooling awareness

#### Controller Layer
- RESTful endpoints OR GraphQL resolvers
- Input validation using schemas
- Proper HTTP status codes
- Error transformation for API responses
- Request/response logging
- Rate limiting decorators/middleware
- API documentation annotations

#### Validation Layer
- Zod/Joi/Yup schemas for all inputs
- Separate schemas for create/update
- Custom validation rules
- Clear error messages
- Nested object validation
- Array validation with min/max

#### Type Definitions
- Interface for all entities
- DTOs for API requests/responses  
- Separate types for creation/update
- Database model types
- Event payload types
- Error response types

#### Error Handling
```typescript
// Include these error classes
class [Module]NotFoundError extends NotFoundError
class [Module]ValidationError extends ValidationError  
class [Module]ConflictError extends ConflictError
class [Module]PermissionError extends ForbiddenError
```

#### Testing Requirements
- Unit tests with >90% coverage
- Test happy path scenarios
- Test error scenarios
- Test edge cases
- Test validation rules
- Mock external dependencies
- Test transaction rollback
- Performance tests for critical paths

### API Endpoints (REST)
```
GET    /api/[module]          # List with pagination
GET    /api/[module]/:id      # Get single item
POST   /api/[module]          # Create new item
PUT    /api/[module]/:id      # Update full item
PATCH  /api/[module]/:id      # Partial update
DELETE /api/[module]/:id      # Soft delete item
POST   /api/[module]/bulk     # Bulk operations
GET    /api/[module]/search   # Search functionality
```

### Database Schema
```sql
-- Include the SQL schema
CREATE TABLE [module_name] (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- module specific fields
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP NULL,
    created_by UUID REFERENCES users(id),
    updated_by UUID REFERENCES users(id),
    version INTEGER DEFAULT 1
);

-- Include indexes
CREATE INDEX idx_[module]_[field] ON [module_name]([field]);
CREATE INDEX idx_[module]_deleted_at ON [module_name](deleted_at);
```

### Event Definitions
```typescript
// Events this module emits
[MODULE]_CREATED
[MODULE]_UPDATED  
[MODULE]_DELETED
[MODULE]_BULK_UPDATED

// Events this module listens to
USER_DELETED -> cleanup module data
TENANT_SUSPENDED -> restrict access
```

### Business Rules
1. [List specific business rules]
2. [Validation requirements]
3. [Access control rules]
4. [Data consistency rules]

### Performance Requirements
- List operations: <200ms p99
- Single item fetch: <100ms p99
- Create/Update: <300ms p99
- Support 1000 req/s
- Database queries use indexes
- Implement caching for frequent queries

### Security Requirements
- Input sanitization on all fields
- SQL injection prevention
- Check user permissions
- Audit log all changes
- PII data encryption if applicable
- Rate limiting on all endpoints

### Integration Points
- Integrates with [Auth Module] for user context
- Publishes events to [Event Bus]
- Calls [Email Service] for notifications
- Uses [Storage Service] for file uploads

### Feature Flags
```typescript
// Feature flags to include
ENABLE_[MODULE]_BULK_OPERATIONS
ENABLE_[MODULE]_ADVANCED_SEARCH
ENABLE_[MODULE]_WEBHOOKS
```

### Example Usage
```typescript
// Provide usage examples
import { [Module]Service } from '@/modules/[module]';

const service = new [Module]Service(repository);

// Create
const item = await service.create({
  // data
}, userId);

// List with pagination
const results = await service.list({
  page: 1,
  limit: 20,
  filter: { active: true },
  sort: { createdAt: 'desc' }
});

// Update
const updated = await service.update(id, {
  // updates
}, userId);
```

### Module Configuration
```typescript
// Environment variables needed
[MODULE]_CACHE_TTL=3600
[MODULE]_MAX_BULK_SIZE=100
[MODULE]_RATE_LIMIT=1000
[MODULE]_ENABLE_WEBHOOKS=true
```

### Monitoring & Metrics
- Count of items created/updated/deleted
- API endpoint response times
- Cache hit/miss ratio
- Error rates by type
- Business metrics specific to module

### Documentation Requirements
- README with setup instructions
- API documentation with examples
- Architecture decisions explained
- Performance considerations
- Security considerations
- Migration guide from old system

---

## Additional Context

[Add any specific context about your project, existing patterns, or constraints]

---

## Output Format

Please generate:
1. All files with complete implementation
2. Unit tests with good coverage
3. Integration test examples
4. README with usage examples
5. Migration SQL if needed
6. Postman/Insomnia collection
7. Performance test scenarios

Follow the project's coding standards and include comprehensive error handling, logging, and monitoring hooks.
