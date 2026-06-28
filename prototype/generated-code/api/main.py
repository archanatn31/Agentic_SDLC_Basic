"""
FastAPI application for URL shortener service.
"""

from fastapi import FastAPI, HTTPException, Depends, Request, status
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import redis
import os
from datetime import datetime

from api.models import (
    CreateURLRequest,
    URLResponse,
    AnalyticsResponse,
    HealthResponse,
    ErrorResponse
)
from persistence.database import get_db
from persistence.repositories import (
    URLRepository,
    AnalyticsRepository,
    RateLimitRepository
)
from service.url_service import URLService

# Initialize FastAPI app
app = FastAPI(
    title="URL Shortener Service",
    description="A scalable URL shortener with analytics",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Redis cache
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    db=0,
    decode_responses=True
)


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    db_status = "healthy"
    cache_status = "healthy"
    
    try:
        # Check database
        from persistence.database import engine
        with engine.connect() as conn:
            conn.execute("SELECT 1")
    except Exception:
        db_status = "unhealthy"
    
    try:
        # Check Redis
        redis_client.ping()
    except Exception:
        cache_status = "unhealthy"
    
    return HealthResponse(
        status="healthy" if db_status == "healthy" and cache_status == "healthy" else "degraded",
        database=db_status,
        cache=cache_status
    )


@app.post("/shorten", response_model=URLResponse, status_code=status.HTTP_201_CREATED)
async def create_short_url(
    request: CreateURLRequest,
    http_request: Request,
    db=Depends(get_db)
):
    """
    Create a shortened URL.
    
    Rate limited to 100 requests per hour per IP.
    """
    # Rate limiting
    rate_limit_repo = RateLimitRepository(db)
    user_ip = http_request.client.host
    ip_hash = rate_limit_repo.get_user_ip_hash(user_ip)
    
    allowed, count = rate_limit_repo.check_rate_limit(ip_hash, max_requests=100, window_hours=1)
    if not allowed:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=f"Rate limit exceeded. {count} requests made in the last hour."
        )
    
    # Create shortened URL
    url_repo = URLRepository(db)
    url_service = URLService(url_repo)
    
    try:
        result = url_service.create_shortened_url(
            original_url=str(request.url),
            custom_alias=request.custom_alias,
            expiration_date=request.expiration_date
        )
        
        # Cache the result
        cache_key = f"url:{result['short_code']}"
        redis_client.setex(
            cache_key,
            3600,  # 1 hour TTL
            result['original_url']
        )
        
        return URLResponse(**result)
    
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.get("/{short_code}")
async def redirect_url(short_code: str, request: Request, db=Depends(get_db)):
    """
    Redirect to original URL.
    
    Logs click event for analytics.
    """
    # Check cache first
    cache_key = f"url:{short_code}"
    cached_url = redis_client.get(cache_key)
    
    if cached_url:
        # Log analytics asynchronously
        _log_click(short_code, request, db)
        return RedirectResponse(url=cached_url, status_code=status.HTTP_302_FOUND)
    
    # Check database
    url_repo = URLRepository(db)
    url_service = URLService(url_repo)
    
    original_url = url_service.get_original_url(short_code)
    
    if not original_url:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Short URL not found or expired"
        )
    
    # Cache the result
    redis_client.setex(cache_key, 3600, original_url)
    
    # Log analytics asynchronously
    _log_click(short_code, request, db)
    
    return RedirectResponse(url=original_url, status_code=status.HTTP_302_FOUND)


@app.get("/analytics/{short_code}", response_model=AnalyticsResponse)
async def get_analytics(short_code: str, db=Depends(get_db)):
    """
    Get analytics for a short URL.
    """
    url_repo = URLRepository(db)
    analytics_repo = AnalyticsRepository(db)
    
    # Check if URL exists
    url = url_repo.get_by_short_code(short_code)
    if not url:
        url = url_repo.get_by_custom_alias(short_code)
    
    if not url:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Short URL not found"
        )
    
    # Get analytics data
    total_clicks = analytics_repo.get_click_count(short_code)
    click_timeline = analytics_repo.get_click_timeline(short_code, days=30)
    referrer_breakdown = analytics_repo.get_referrer_breakdown(short_code)
    geographic_distribution = analytics_repo.get_geographic_distribution(short_code)
    
    return AnalyticsResponse(
        short_code=short_code,
        total_clicks=total_clicks,
        created_at=url.created_at,
        click_timeline=click_timeline,
        referrer_breakdown=referrer_breakdown,
        geographic_distribution=geographic_distribution
    )


def _log_click(short_code: str, request: Request, db):
    """Log click event asynchronously."""
    try:
        from persistence.repositories import AnalyticsRepository, RateLimitRepository
        analytics_repo = AnalyticsRepository(db)
        rate_limit_repo = RateLimitRepository(db)
        
        # Get request metadata
        referrer = request.headers.get("referer")
        user_agent = request.headers.get("user-agent")
        user_ip = request.client.host
        ip_hash = rate_limit_repo.get_user_ip_hash(user_ip)
        
        # TODO: Get country code from IP (would need geolocation service)
        country_code = None
        
        analytics_repo.log_click(
            short_code=short_code,
            referrer=referrer,
            user_agent=user_agent,
            country_code=country_code,
            ip_hash=ip_hash
        )
    except Exception:
        # Don't fail the redirect if analytics logging fails
        pass


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
