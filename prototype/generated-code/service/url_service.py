"""
Service layer for URL shortening business logic.
"""

from .base62 import encode
from datetime import datetime
from typing import Optional
from ..persistence.repositories import URLRepository
from ..persistence.models import URL


class URLService:
    """Service for URL shortening operations."""
    
    def __init__(self, url_repository: URLRepository):
        self.url_repository = url_repository
    
    def generate_short_code(self, url_id: int) -> str:
        """Generate a Base62 short code from URL ID."""
        return encode(url_id)
    
    def create_shortened_url(
        self,
        original_url: str,
        custom_alias: Optional[str] = None,
        expiration_date: Optional[datetime] = None
    ) -> dict:
        """
        Create a shortened URL.
        
        Returns dict with short_code, short_url, and metadata.
        """
        # Check custom alias availability
        if custom_alias:
            if self.url_repository.check_custom_alias_exists(custom_alias):
                raise ValueError("Custom alias already exists")
        
        # Generate unique short code
        max_attempts = 10
        for attempt in range(max_attempts):
            # Use timestamp + random for initial ID generation
            import random
            temp_id = int(datetime.utcnow().timestamp() * 1000) + random.randint(0, 1000)
            short_code = self.generate_short_code(temp_id)
            
            if not self.url_repository.check_short_code_exists(short_code):
                break
        else:
            raise ValueError("Failed to generate unique short code")
        
        # Create URL entry
        url = self.url_repository.create_url(
            short_code=short_code,
            original_url=original_url,
            custom_alias=custom_alias,
            expiration_date=expiration_date
        )
        
        return {
            "short_code": short_code,
            "short_url": f"https://short.ly/{short_code}",
            "original_url": original_url,
            "created_at": url.created_at,
            "expiration_date": expiration_date,
            "custom_alias": custom_alias
        }
    
    def get_original_url(self, short_code: str) -> Optional[str]:
        """
        Get original URL by short code.
        Returns None if URL is expired or doesn't exist.
        """
        # Mark expired URLs
        self.url_repository.mark_expired()
        
        # Try short code first
        url = self.url_repository.get_by_short_code(short_code)
        if url:
            return url.original_url
        
        # Try custom alias
        url = self.url_repository.get_by_custom_alias(short_code)
        if url:
            return url.original_url
        
        return None
