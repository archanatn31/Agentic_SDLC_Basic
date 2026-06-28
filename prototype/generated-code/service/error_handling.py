"""
Error handling and recovery utilities.
"""

from typing import Optional
from functools import wraps
import logging
from fastapi import HTTPException, status

logger = logging.getLogger(__name__)


class URLShortenerError(Exception):
    """Base exception for URL shortener errors."""
    pass


class DatabaseError(URLShortenerError):
    """Database-related errors."""
    pass


class CacheError(URLShortenerError):
    """Cache-related errors."""
    pass


class RateLimitError(URLShortenerError):
    """Rate limiting errors."""
    pass


class ValidationError(URLShortenerError):
    """Validation errors."""
    pass


def handle_errors(func):
    """
. Decorator for error handling and logging.
    Catches exceptions and converts to appropriate HTTP responses.
    """
    @wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except URLShortenerError as e:
            logger.error(f"URL Shortener error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e)
            )
        except DatabaseError as e:
            logger.error(f"Database error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Database service unavailable"
            )
        except CacheError as e:
            logger.error(f"Cache error: {str(e)}")
            # Cache errors should not fail the request, just log
            # Continue with database fallback
            return await func(*args, **kwargs)
        except RateLimitError as e:
            logger.warning(f"Rate limit error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail=str(e)
            )
        except ValidationError as e:
            logger.warning(f"Validation error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=str(e)
            )
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}", exc_info=True)
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An unexpected error occurred"
            )
    return wrapper


class CircuitBreaker:
    """
    Circuit breaker pattern for handling service failures.
    """
    
    def __init__(
        self,
        failure_threshold: int = 5,
        recovery_timeout: int = 60,
        expected_exception: Exception = Exception
    ):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.expected_exception = expected_exception
        self.failure_count = 0
        self.last_failure_time = None
        self.state = "closed"  # closed, open, half-open
    
    def call(self, func):
        """Decorator to apply circuit breaker to a function."""
        @wraps(func)
        async def wrapper(*args, **kwargs):
            if self.state == "open":
                if self._should_attempt_reset():
                    self.state = "half-open"
                else:
                    raise HTTPException(
                        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                        detail="Circuit breaker is OPEN"
                    )
            
            try:
                result = await func(*args, **kwargs)
                self._on_success()
                return result
            except self.expected_exception as e:
                self._on_failure()
                raise e
        
        return wrapper
    
    def _should_attempt_reset(self) -> bool:
        """Check if circuit breaker should attempt to reset."""
        import time
        return (
            self.last_failure_time and
            (time.time() - self.last_failure_time) > self.recovery_timeout
        )
    
    def _on_success(self):
        """Handle successful call."""
        self.failure_count = 0
        if self.state == "half-open":
            self.state = "closed"
    
    def _on_failure(self):
        """Handle failed call."""
        import time
        self.failure_count += 1
        self.last_failure_time = time.time()
        
        if self.failure_count >= self.failure_threshold:
            self.state = "open"


class RetryPolicy:
    """
    Retry policy for transient failures.
    """
    
    def __init__(
        self,
        max_retries: int = 3,
        backoff_factor: float = 0.5,
        retry_exceptions: tuple = (Exception,)
    ):
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self.retry_exceptions = retry_exceptions
    
    def retry(self, func):
        """Decorator to apply retry policy to a function."""
        @wraps(func)
        async def wrapper(*args, **kwargs):
            import asyncio
            
            last_exception = None
            
            for attempt in range(self.max_retries):
                try:
                    return await func(*args, **kwargs)
                except self.retry_exceptions as e:
                    last_exception = e
                    if attempt < self.max_retries - 1:
                        wait_time = self.backoff_factor * (2 ** attempt)
                        logger.warning(
                            f"Attempt {attempt + 1} failed, retrying in {wait_time}s: {str(e)}"
                        )
                        await asyncio.sleep(wait_time)
            
            raise last_exception
        
        return wrapper
