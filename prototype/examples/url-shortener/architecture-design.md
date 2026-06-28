# Architecture Design: URL Shortener Service

## System Components

### API Gateway
- Handles HTTP requests and responses
- Implements rate limiting
- Routes requests to appropriate services
- Provides health check endpoints

### Shortener Service
- Core business logic for URL shortening
- Generates short codes using Base62 encoding
- Validates custom aliases
- Handles expiration date logic

### Redirect Service
- Handles URL redirection
- Implements caching for performance
- Logs click events for analytics
- Handles expired and non-existent URLs

### Analytics Service
- Tracks click events
- Aggregates analytics data
- Provides reporting API
- Processes geographic data

### Persistence Layer
- PostgreSQL database for URL storage
- Connection pooling for performance
- Transaction management for consistency
- Database migrations

### Cache Layer
- Redis for high-performance lookups
- Cache invalidation on updates
- TTL configuration
- Fallback to database on cache miss

### Message Queue
- Redis Streams for async analytics processing
- Event-driven architecture
- Non-blocking analytics logging
- Scalable event processing

## Technology Stack

### Backend
- **Language**: Python 3.9+
- **Framework**: FastAPI (async support)
- **API**: REST with OpenAPI documentation

### Database
- **Primary Database**: PostgreSQL 14+
  - ACID compliance
  - JSON support for metadata
  - Connection pooling
- **Cache**: Redis 7+
  - In-memory storage
  - Cluster support
  - Pub/Sub for events

### Infrastructure
- **Message Queue**: Redis Streams
- **Geolocation**: MaxMind GeoIP Database
- **Monitoring**: Prometheus + Grafana
- **Deployment**: Docker + Kubernetes

### Testing
- **Unit Tests**: pytest
- **Integration Tests**: pytest-asyncio
- **Load Testing**: k6
- **API Testing**: httpx

## Scalability Strategy

### Horizontal Scaling
- Stateless services can be scaled horizontally
- Load balancer distributes requests
- Auto-scaling based on CPU/memory metrics

### Caching Strategy
- Redis cache with 80%+ hit rate target
- Cache-aside pattern for URL lookups
- TTL based on expiration date
- Cache warming for popular URLs

### Database Optimization
- Connection pooling (max 100 connections)
- Read replicas for analytics queries
- Indexes on short codes and custom aliases
- Query optimization for frequently accessed data

### Sharding (Future)
- Partition by short code hash
- Consistent hashing for even distribution
- Cross-shard queries for analytics

## Performance Targets

### Latency
- **Redirect P99**: < 100ms
- **Shortening P99**: < 200ms
- **Analytics P99**: < 500ms

### Throughput
- **Redirects**: 10,000 requests/second
- **Shortening**: 1,000 requests/second
- **Analytics**: 500 requests/second

### Availability
- **Uptime SLA**: 99.9%
- **Graceful Degradation**: Cache-only mode on database failure
- **Circuit Breaker**: Prevent cascading failures

## Security Considerations

### Rate Limiting
- 100 URL creations per hour per user
- IP-based identification
- Sliding window algorithm
- HTTP 429 on limit exceeded

### Input Validation
- URL format validation
- Custom alias validation (alphanumeric, 3-20 chars)
- Reserved words check
- SQL injection prevention

### Data Protection
- No raw IP storage (hash or anonymize)
- GDPR compliance for geographic data
- Secure HTTP (HTTPS only)
- CORS configuration

## Monitoring and Observability

### Metrics
- Request latency (P50, P95, P99)
- Request throughput
- Cache hit rate
- Error rates
- Database connection pool usage

### Logging
- Structured JSON logs
- Request/response logging
- Error tracking
- Audit logs for URL creation

### Alerts
- High error rate (> 1%)
- High latency (> 200ms P99)
- Low cache hit rate (< 70%)
- Database connection exhaustion

## Status
COMPLETE
