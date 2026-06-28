# Project Guidelines -agentic assignment

## Code Style

- **Java 21**
  - Use Records, sealed classes, pattern matching `instanceof`, switch expressions,
    text blocks, `Stream.toList()`, and `var` for obvious types.
- **Lombok everywhere**
  - `@Slf4j`
  - `@Builder(toBuilder = true)`
  - `@Getter`
  - `@Value`
  - `@RequiredArgsConstructor`
  - `@With`
  - Use `@Builder.Default` for default values.
- **Constructor injection only**
  - Never use `@Autowired` field injection.
- **No comments**
  - No inline (`//`), block (`/* */`) or Javadoc (`/** */`) comments.
- **Null safety**
  - Prefer `Optional<T>`, `Objects.requireNonNull()`.
- **DRY**
  - Extract reusable validation, mapping, retry, logging and utility logic.
- **Security**
  - Use `@AuthenticationPrincipal MonetaUser`.
- **Caching**
  - `@ReactiveCacheable`, `@ReactiveCachePut`, `@ReactiveCacheEvict`

## Architecture

Reactive Spring WebFlux microservice.

```
Controller (@RestApiVersion1)
        ↓
Service
        ↓
Repository (Cassandra / MongoDB)
        ↓
WebClient
        ↓
Downstream Services
```

- Services return `Mono<T>` / `Flux<T>`
- Never call `.block()` in production code.

## Build & Test

```shell
mvn clean install
mvn test
mvn test -Dtest=PricingModelServiceTest
mvn clean install -DskipTests
```

JaCoCo is configured but skipped by default.

## Controllers

- `@RestApiVersion1`
- `/api/v1`
- `@ApiRoles`
- `@AuthenticationPrincipal MonetaUser`

## Exceptions

- ValidationException
- ProcessingException
- NotFoundException
- BadGatewayException

## Reactive Chains

Use:
- `doOnError()`
- `onErrorResume()`
- `onErrorMap()`
- `flatMap()`
- `zipWith()`
- `switchIfEmpty()`

## Testing

- JUnit 5
- Mockito
- `@ExtendWith(MockitoExtension.class)`
- StepVerifier
- Embedded Cassandra
- WireMock
- `@ActiveProfiles("test")`

## Repositories

- `ReactiveCassandraRepository<Entity, VersionedIdentifier>`
- `SimpleReactiveCassandraRepository`
- `ReactiveCassandraOperations`
- `CqlSession`

## Integration Points

| Downstream Service | WebClient Bean | Auth | Timeout |
|---|---|---|---|
| Caliber Reference | caliberRefWebClient | x509/IDA | 35s |
| Benchmark | benchmarkWebClient | IDA | 10s |
| Client Info | clientInfoWebClient | IDA | varies |
| Client Config | clientConfigWebClient | IDA | 45s |
| Billing Configurator | billingConfigWebClient | IDA | 35s |
| Statement Utility | statementUtilWebClient | IDA | 20s |
| Supplement Manager | suppManagerWebClient | IDA | 10s |

## Security

- ADFS authentication
- `@ApiRoles`
- `@PreAuthorize`
- JSON sanitizer
- HTTPS redirect

## Branching Standards

```
feature/[JIRA-ID]-[short-wording-on-feature]
```

Examples:

```
feature/PRICER-19798-refactoring-and-npe-logging
feature/PRICER-20145-fix-auth-token-expiry
feature/PRICER-21032-refactor-order-service
```

## PR Title Standards

```
JIRA-ID: Short description
```

Example:

```
PRICER-19798: Refactoring and NPE logging
```

## Commit Standards

```
JIRA-ID: Short description
```

Example:

```
PRICER-19798: Add payment validation to checkout flow
```
