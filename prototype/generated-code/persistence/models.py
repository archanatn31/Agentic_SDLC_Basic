"""
Database models for URL shortener service.
"""

from sqlalchemy import Column, String, DateTime, Integer, Boolean, Index
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class URL(Base):
    """URL model for storing shortened URLs."""
    __tablename__ = "urls"
    
    id = Column(Integer, primary_key=True, index=True)
    short_code = Column(String(20), unique=True, nullable=False, index=True)
    original_url = Column(String(2048), nullable=False)
    custom_alias = Column(String(20), unique=True, nullable=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    expiration_date = Column(DateTime, nullable=True, index=True)
    is_active = Column(Boolean, default=True, nullable=False)
    
    __table_args__ = (
        Index('idx_expiration_active', 'expiration_date', 'is_active'),
    )


class Analytics(Base):
    """Analytics model for tracking click events."""
    __tablename__ = "analytics"
    
    id = Column(Integer, primary_key=True, index=True)
    short_code = Column(String(20), nullable=False, index=True)
    clicked_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    referrer = Column(String(512), nullable=True)
    user_agent = Column(String(512), nullable=True)
    country_code = Column(String(2), nullable=True)
    ip_hash = Column(String(64), nullable=True)  # Hashed IP for privacy
    
    __table_args__ = (
        Index('idx_short_code_clicked', 'short_code', 'clicked_at'),
    )


class RateLimit(Base):
    """Rate limit model for tracking request counts."""
    __tablename__ = "rate_limits"
    
    id = Column(Integer, primary_key=True, index=True)
    user_identifier = Column(String(64), nullable=False, index=True)
    request_count = Column(Integer, default=0, nullable=False)
    window_start = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    window_end = Column(DateTime, nullable=False, index=True)
    
    __table_args__ = (
        Index('idx_user_window', 'user_identifier', 'window_start', 'window_end'),
    )
