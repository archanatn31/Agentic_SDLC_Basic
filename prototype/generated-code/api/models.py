"""
Pydantic models for API request/response schemas.
"""

from pydantic import BaseModel, HttpUrl, Field, validator
from datetime import datetime
from typing import Optional


class CreateURLRequest(BaseModel):
    """Request model for creating shortened URLs."""
    url: HttpUrl = Field(..., description="The long URL to shorten")
    custom_alias: Optional[str] = Field(
        None,
        min_length=3,
        max_length=20,
        description="Optional custom alias for the short code"
    )
    expiration_date: Optional[datetime] = Field(
        None,
        description="Optional expiration date for the URL"
    )
    
    @validator('custom_alias')
    def validate_custom_alias(cls, v):
        if v is not None:
            if not v.isalnum():
                raise ValueError('Custom alias must be alphanumeric')
            reserved_words = ['admin', 'api', 'www', 'health', 'metrics']
            if v.lower() in reserved_words:
                raise ValueError(f'"{v}" is a reserved word')
        return v


class URLResponse(BaseModel):
    """Response model for URL creation."""
    short_url: str = Field(..., description="The shortened URL")
    short_code: str = Field(..., description="The short code")
    original_url: str = Field(..., description="The original long URL")
    created_at: datetime = Field(..., description="Creation timestamp")
    expiration_date: Optional[datetime] = Field(None, description="Expiration date")
    custom_alias: Optional[str] = Field(None, description="Custom alias if provided")


class AnalyticsResponse(BaseModel):
    """Response model for analytics data."""
    short_code: str = Field(..., description="The short code")
    total_clicks: int = Field(..., description="Total number of clicks")
    created_at: datetime = Field(..., description="Creation timestamp")
    click_timeline: list = Field(default_factory=list, description="Click timeline data")
    referrer_breakdown: dict = Field(default_factory=dict, description="Referrer breakdown")
    geographic_distribution: dict = Field(default_factory=dict, description="Geographic distribution")


class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str = Field(..., description="Health status")
    database: str = Field(..., description="Database connectivity status")
    cache: str = Field(..., description="Cache connectivity status")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Check timestamp")


class ErrorResponse(BaseModel):
    """Response model for errors."""
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Detailed error information")
