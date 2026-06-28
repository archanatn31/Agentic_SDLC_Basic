"""
Repository layer for database operations.
"""

from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional, List
import hashlib
from .models import URL, Analytics, RateLimit


class URLRepository:
    """Repository for URL operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_url(
        self,
        short_code: str,
        original_url: str,
        custom_alias: Optional[str] = None,
        expiration_date: Optional[datetime] = None
    ) -> URL:
        """Create a new URL entry."""
        url = URL(
            short_code=short_code,
            original_url=original_url,
            custom_alias=custom_alias,
            expiration_date=expiration_date
        )
        self.db.add(url)
        self.db.commit()
        self.db.refresh(url)
        return url
    
    def get_by_short_code(self, short_code: str) -> Optional[URL]:
        """Get URL by short code."""
        return self.db.query(URL).filter(
            URL.short_code == short_code,
            URL.is_active == True
        ).first()
    
    def get_by_custom_alias(self, custom_alias: str) -> Optional[URL]:
        """Get URL by custom alias."""
        return self.db.query(URL).filter(
            URL.custom_alias == custom_alias,
            URL.is_active == True
        ).first()
    
    def check_short_code_exists(self, short_code: str) -> bool:
        """Check if short code already exists."""
        return self.db.query(URL).filter(
            URL.short_code == short_code
        ).first() is not None
    
    def check_custom_alias_exists(self, custom_alias: str) -> bool:
        """Check if custom alias already exists."""
        return self.db.query(URL).filter(
            URL.custom_alias == custom_alias
        ).first() is not None
    
    def mark_expired(self):
        """Mark expired URLs as inactive."""
        self.db.query(URL).filter(
            URL.expiration_date < datetime.utcnow(),
            URL.is_active == True
        ).update({"is_active": False})
        self.db.commit()


class AnalyticsRepository:
    """Repository for analytics operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def log_click(
        self,
        short_code: str,
        referrer: Optional[str] = None,
        user_agent: Optional[str] = None,
        country_code: Optional[str] = None,
        ip_hash: Optional[str] = None
    ) -> Analytics:
        """Log a click event."""
        analytics = Analytics(
            short_code=short_code,
            referrer=referrer,
            user_agent=user_agent,
            country_code=country_code,
            ip_hash=ip_hash
        )
        self.db.add(analytics)
        self.db.commit()
        self.db.refresh(analytics)
        return analytics
    
    def get_click_count(self, short_code: str) -> int:
        """Get total click count for a short code."""
        return self.db.query(Analytics).filter(
            Analytics.short_code == short_code
        ).count()
    
    def get_click_timeline(
        self,
        short_code: str,
        days: int = 30
    ) -> List[dict]:
        """Get click timeline for the last N days."""
        start_date = datetime.utcnow() - timedelta(days=days)
        
        results = self.db.query(
            Analytics.clicked_at
        ).filter(
            Analytics.short_code == short_code,
            Analytics.clicked_at >= start_date
        ).all()
        
        # Group by day
        timeline = {}
        for result in results:
            day = result.clicked_at.strftime("%Y-%m-%d")
            timeline[day] = timeline.get(day, 0) + 1
        
        return [{"date": k, "count": v} for k, v in sorted(timeline.items())]
    
    def get_referrer_breakdown(self, short_code: str) -> dict:
        """Get referrer breakdown for a short code."""
        results = self.db.query(Analytics.referrer).filter(
            Analytics.short_code == short_code,
            Analytics.referrer.isnot(None)
        ).all()
        
        breakdown = {}
        for result in results:
            referrer = result.referrer or "Direct"
            breakdown[referrer] = breakdown.get(referrer, 0) + 1
        
        return breakdown
    
    def get_geographic_distribution(self, short_code: str) -> dict:
        """Get geographic distribution for a short code."""
        results = self.db.query(Analytics.country_code).filter(
            Analytics.short_code == short_code,
            Analytics.country_code.isnot(None)
        ).all()
        
        distribution = {}
        for result in results:
            country = result.country_code or "Unknown"
            distribution[country] = distribution.get(country, 0) + 1
        
        return distribution


class RateLimitRepository:
    """Repository for rate limiting operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def check_rate_limit(
        self,
        user_identifier: str,
        max_requests: int = 100,
        window_hours: int = 1
    ) -> tuple[bool, int]:
        """
        Check if user is within rate limit.
        Returns (allowed, current_count)
        """
        window_start = datetime.utcnow() - timedelta(hours=window_hours)
        window_end = datetime.utcnow() + timedelta(hours=window_hours)
        
        # Clean up old entries
        self.db.query(RateLimit).filter(
            RateLimit.window_end < datetime.utcnow()
        ).delete()
        
        # Get or create rate limit entry
        rate_limit = self.db.query(RateLimit).filter(
            RateLimit.user_identifier == user_identifier,
            RateLimit.window_start >= window_start
        ).first()
        
        if rate_limit is None:
            rate_limit = RateLimit(
                user_identifier=user_identifier,
                request_count=1,
                window_start=window_start,
                window_end=window_end
            )
            self.db.add(rate_limit)
            self.db.commit()
            return True, 1
        
        if rate_limit.request_count >= max_requests:
            return False, rate_limit.request_count
        
        rate_limit.request_count += 1
        self.db.commit()
        return True, rate_limit.request_count
    
    def get_user_ip_hash(self, ip_address: str) -> str:
        """Generate a hash for IP address (privacy)."""
        return hashlib.sha256(ip_address.encode()).hexdigest()
