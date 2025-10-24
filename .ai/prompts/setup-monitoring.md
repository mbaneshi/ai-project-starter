# Setup Monitoring Prompt

Use this prompt to set up complete monitoring and observability for your project.

---

## Prompt Template

Set up comprehensive monitoring and observability for the project with the following components:

### Requirements Overview
- Metrics collection with Prometheus
- Log aggregation with Loki  
- Visualization with Grafana
- Distributed tracing with Tempo
- Error tracking with Sentry
- Uptime monitoring
- Performance monitoring
- Business metrics tracking

### 1. Docker Compose Setup

Create `docker-compose.monitoring.yml` with:

```yaml
version: '3.8'

services:
  prometheus:
    # Prometheus for metrics collection
    # Configure with scrape configs for all services
    # Set retention policy
    # Include recording rules
    # Set up alerting rules
    
  grafana:
    # Grafana for visualization
    # Pre-configure data sources (Prometheus, Loki, Tempo)
    # Include provisioned dashboards
    # Set up alert notifications
    
  loki:
    # Loki for log aggregation
    # Configure retention
    # Set up log parsing rules
    # Include index configuration
    
  promtail:
    # Promtail for log shipping
    # Configure log paths
    # Set up pipeline stages
    # Include relabeling rules
    
  tempo:
    # Tempo for distributed tracing
    # Configure storage backend
    # Set up receivers
    # Include retention policy
    
  alertmanager:
    # AlertManager for alert routing
    # Configure notification channels
    # Set up alert grouping
    # Include silence rules
    
  node-exporter:
    # Node exporter for system metrics
    # Monitor CPU, memory, disk, network
    
  cadvisor:
    # cAdvisor for container metrics
    # Monitor container performance
    
  postgres-exporter:
    # If using PostgreSQL
    # Database-specific metrics
    
  redis-exporter:
    # If using Redis
    # Cache metrics
    
  uptime-kuma:
    # Uptime monitoring
    # Health check configuration
    # SSL certificate monitoring
```

### 2. Application Instrumentation

#### Prometheus Metrics
```typescript
// Metrics to implement in application
import { Registry, Counter, Histogram, Gauge } from 'prom-client';

// HTTP metrics
http_request_duration_seconds - histogram
http_requests_total - counter by method, route, status
http_request_size_bytes - histogram
http_response_size_bytes - histogram

// Business metrics
[entity]_created_total - counter
[entity]_updated_total - counter
[entity]_deleted_total - counter
active_users - gauge
subscription_revenue - gauge

// System metrics
database_connections_active - gauge
database_connections_idle - gauge
cache_hits_total - counter
cache_misses_total - counter
queue_jobs_processed_total - counter
queue_jobs_failed_total - counter

// Custom metrics based on business logic
```

#### Structured Logging
```typescript
// Logging configuration
{
  "timestamp": "2025-01-01T00:00:00.000Z",
  "level": "info|warn|error|debug",
  "message": "User action performed",
  "service": "api",
  "traceId": "uuid",
  "spanId": "uuid",
  "userId": "uuid",
  "method": "POST",
  "path": "/api/users",
  "statusCode": 200,
  "duration": 150,
  "error": {},
  "metadata": {}
}
```

#### Distributed Tracing
```typescript
// OpenTelemetry setup
import { trace } from '@opentelemetry/api';

// Instrument all:
- HTTP requests (incoming and outgoing)
- Database queries
- Cache operations
- Queue jobs
- External API calls
- Business operations
```

### 3. Grafana Dashboards

Create these dashboards:

#### System Overview Dashboard
- CPU usage across services
- Memory usage across services
- Disk I/O metrics
- Network traffic
- Container metrics
- Node metrics

#### Application Dashboard
- Request rate (req/s)
- Error rate (4xx, 5xx)
- Response time (p50, p95, p99)
- Active users
- Throughput by endpoint
- Top slow endpoints

#### Business Metrics Dashboard
- User registrations over time
- Active users (DAU, WAU, MAU)
- Revenue metrics
- Conversion funnel
- Feature adoption rates
- Custom KPIs

#### Database Dashboard
- Query performance (slow queries)
- Connection pool status
- Lock wait times
- Cache hit ratio
- Index usage
- Table sizes

#### Infrastructure Dashboard
- Service health status
- Deployment frequency
- Container restarts
- Resource utilization
- Cost metrics (if cloud)

### 4. Alert Rules

Configure alerts for:

#### Critical Alerts (Page immediately)
```yaml
- High error rate (>1% 5xx errors)
- Service down
- Database connection pool exhausted
- Disk space <10%
- SSL certificate expiring <7 days
- Payment processing failures
```

#### Warning Alerts (Notify team)
```yaml
- Elevated response times (p99 >1s)
- Memory usage >80%
- Increased error rate (>0.5%)
- Queue backlog growing
- Cache miss rate >20%
- Failed background jobs >5%
```

#### Info Alerts (Log for review)
```yaml
- Deployment completed
- Backup successful
- Scheduled job completed
- Configuration changed
- New user milestone
```

### 5. Error Tracking Setup

#### Sentry Configuration
```typescript
import * as Sentry from '@sentry/node';

Sentry.init({
  dsn: process.env.SENTRY_DSN,
  environment: process.env.NODE_ENV,
  integrations: [
    // HTTP integration
    // Database integration  
    // Tracing integration
  ],
  tracesSampleRate: 0.1, // 10% sampling in production
  profilesSampleRate: 0.1,
  beforeSend(event) {
    // Sanitize sensitive data
    return event;
  }
});

// Attach user context
Sentry.setUser({
  id: user.id,
  email: user.email,
  subscription: user.plan
});

// Custom error boundaries for React
```

### 6. Performance Monitoring

#### Application Performance (APM)
- Transaction tracing
- Database query analysis
- API endpoint profiling
- Frontend performance (Core Web Vitals)
- Resource timing
- User session replay (if applicable)

#### Load Testing Setup
```yaml
# k6 load test configuration
import http from 'k6/http';

export const options = {
  stages: [
    { duration: '2m', target: 100 },
    { duration: '5m', target: 100 },
    { duration: '2m', target: 200 },
    { duration: '5m', target: 200 },
    { duration: '2m', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'],
    http_req_failed: ['rate<0.1'],
  },
};
```

### 7. Log Aggregation Rules

#### Loki Configuration
```yaml
# Log parsing and indexing
- Parse JSON logs
- Extract fields (userId, traceId, level)
- Create labels for filtering
- Set retention per environment
- Configure log sampling
- Alert on error patterns
```

#### Promtail Pipeline
```yaml
# Pipeline stages
- json: parse JSON logs
- labels: extract labels
- timestamp: parse timestamp
- drop: drop debug in production
- rate_limit: prevent log flooding
- multiline: combine stack traces
```

### 8. Health Check Endpoints

Implement these endpoints:
```typescript
GET /health
- Basic health check
- Returns: { status: "healthy", version: "1.0.0" }

GET /health/live
- Liveness probe for K8s
- Checks if service is running

GET /health/ready  
- Readiness probe for K8s
- Checks all dependencies

GET /health/startup
- Startup probe for K8s  
- Checks initialization complete

Response format:
{
  "status": "healthy|degraded|unhealthy",
  "timestamp": "ISO8601",
  "version": "1.0.0",
  "checks": {
    "database": "healthy",
    "redis": "healthy",
    "queue": "degraded"
  }
}
```

### 9. Uptime Monitoring

Configure monitoring for:
- HTTP(S) endpoints
- TCP ports
- SSL certificate expiry
- DNS resolution
- Cron job execution
- External service dependencies
- API response validation
- Multi-region checks

### 10. Cost Monitoring

Track infrastructure costs:
- Compute resources (CPU/Memory)
- Storage usage
- Network transfer
- API calls to external services
- Database operations
- Cache operations
- Log storage volume

### 11. Security Monitoring

Implement security metrics:
- Failed login attempts
- Suspicious activity patterns
- API rate limit violations
- Authorization failures
- Input validation failures
- Security header compliance
- Vulnerability scan results

### 12. Backup Monitoring

Monitor backup processes:
- Backup completion status
- Backup size trends
- Restore test results
- Backup age/retention
- Storage usage
- Encryption status

### 13. Configuration Files

Create these configuration files:

#### prometheus.yml
```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: 'application'
    static_configs:
      - targets: ['app:3000']
    
  - job_name: 'node'
    static_configs:
      - targets: ['node-exporter:9100']

rule_files:
  - 'alerts.yml'
  - 'recording_rules.yml'

alerting:
  alertmanagers:
    - static_configs:
        - targets: ['alertmanager:9093']
```

#### grafana/provisioning/datasources/datasources.yml
```yaml
datasources:
  - name: Prometheus
    type: prometheus
    url: http://prometheus:9090
    
  - name: Loki
    type: loki
    url: http://loki:3100
    
  - name: Tempo
    type: tempo
    url: http://tempo:3200
```

#### alertmanager.yml
```yaml
route:
  group_by: ['alertname', 'cluster', 'service']
  group_wait: 10s
  group_interval: 10s
  repeat_interval: 12h
  receiver: 'team-notifications'

receivers:
  - name: 'team-notifications'
    slack_configs:
      - api_url: '$SLACK_WEBHOOK'
        channel: '#alerts'
    email_configs:
      - to: 'team@example.com'
    pagerduty_configs:
      - routing_key: '$PAGERDUTY_KEY'
```

### 14. Documentation

Create monitoring documentation:
- Dashboard URLs and purposes
- Alert runbooks
- Metric definitions
- SLI/SLO definitions
- Troubleshooting guides
- Performance baselines
- Capacity planning guides

### 15. Testing

Include monitoring tests:
```typescript
// Test metrics are exposed
describe('Metrics endpoint', () => {
  it('should expose Prometheus metrics', async () => {
    const response = await request(app).get('/metrics');
    expect(response.status).toBe(200);
    expect(response.text).toContain('http_requests_total');
  });
});

// Test health checks
describe('Health checks', () => {
  it('should return healthy status', async () => {
    const response = await request(app).get('/health');
    expect(response.body.status).toBe('healthy');
  });
});
```

---

Generate all configuration files, docker-compose setup, application code for metrics/logging/tracing, Grafana dashboard JSON files, alert rules, and documentation for setting up and maintaining the monitoring stack.
