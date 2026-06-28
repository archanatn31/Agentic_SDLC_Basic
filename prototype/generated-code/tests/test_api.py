"""
Unit tests for URL shortener API.
"""

import pytest
from fastapi.testclient import TestClient
from datetime import datetime, timedelta


@pytest.fixture
def client():
    """Create a test client."""
    from ..api.main import app
    return TestClient(app)


@pytest.fixture
def db_session():
    """Create a test database session."""
    from ..persistence.database import SessionLocal, init_db
    init_db()
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class TestHealthEndpoint:
    """Tests for health check endpoint."""
    
    def test_health_check(self, client):
        """Test health check returns 200."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "database" in data
        assert "cache" in data


class TestCreateShortURL:
    """Tests for URL shortening endpoint."""
    
    def test_create_short_url_success(self, client, db_session):
        """Test successful URL shortening."""
        response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/very-long-url",
                "custom_alias": None,
                "expiration_date": None
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert "short_url" in data
        assert "short_code" in data
        assert "original_url" in data
        assert data["original_url"] == "https://example.com/very-long-url"
    
    def test_create_with_custom_alias(self, client, db_session):
        """Test URL shortening with custom alias."""
        response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/test",
                "custom_alias": "mytest",
                "expiration_date": None
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert data["custom_alias"] == "mytest"
    
    def test_create_with_expiration(self, client, db_session):
        """Test URL shortening with expiration date."""
        expiration = (datetime.utcnow() + timedelta(days=7)).isoformat()
        response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/test",
                "custom_alias": None,
                "expiration_date": expiration
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert "expiration_date" in data
    
    def test_invalid_custom_alias_reserved(self, client, db_session):
        """Test that reserved words are rejected."""
        response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/test",
                "custom_alias": "admin",
                "expiration_date": None
            }
        )
        assert response.status_code == 400
    
    def test_invalid_url_format(self, client, db_session):
        """Test that invalid URLs are rejected."""
        response = client.post(
            "/shorten",
            json={
                "url": "not-a-valid-url",
                "custom_alias": None,
                "expiration_date": None
            }
        )
        assert response.status_code == 422  # Validation error


class TestRedirect:
    """Tests for URL redirect endpoint."""
    
    def test_redirect_success(self, client, db_session):
        """Test successful redirect."""
        # First create a short URL
        create_response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/target",
                "custom_alias": None,
                "expiration_date": None
            }
        )
        short_code = create_response.json()["short_code"]
        
        # Then redirect
        redirect_response = client.get(f"/{short_code}")
        assert redirect_response.status_code == 302
        assert redirect_response.headers["location"] == "https://example.com/target"
    
    def test_redirect_not_found(self, client, db_session):
        """Test redirect for non-existent short code."""
        response = client.get("/nonexistent")
        assert response.status_code == 404
    
    def test_redirect_custom_alias(self, client, db_session):
        """Test redirect using custom alias."""
        # Create with custom alias
        create_response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/custom",
                "custom_alias": "mycustom",
                "expiration_date": None
            }
        )
        
        # Redirect using custom alias
        redirect_response = client.get("/mycustom")
        assert redirect_response.status_code == 302
        assert redirect_response.headers["location"] == "https://example.com/custom"


class TestAnalytics:
    """Tests for analytics endpoint."""
    
    def test_get_analytics(self, client, db_session):
        """Test getting analytics for a short URL."""
        # Create a short URL
        create_response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/analytics-test",
                "custom_alias": None,
                "expiration_date": None
            }
        )
        short_code = create_response.json()["short_code"]
        
        # Get analytics
        analytics_response = client.get(f"/analytics/{short_code}")
        assert analytics_response.status_code == 200
        data = analytics_response.json()
        assert "total_clicks" in data
        assert "click_timeline" in data
        assert "referrer_breakdown" in data
        assert "geographic_distribution" in data
    
    def test_analytics_not_found(self, client, db_session):
        """Test analytics for non-existent short code."""
        response = client.get("/analytics/nonexistent")
        assert response.status_code == 404


class TestRateLimiting:
    """Tests for rate limiting."""
    
    def test_rate_limit_enforced(self, client, db_session, monkeypatch):
        """Test that rate limiting is enforced."""
        # Mock the rate limit to be very low for testing
        from ..persistence.repositories import RateLimitRepository
        
        original_check = RateLimitRepository.check_rate_limit
        
        def mock_check(self, user_identifier, max_requests=100, window_hours=1):
            return False, 101  # Simulate limit exceeded
        
        monkeypatch.setattr(RateLimitRepository, "check_rate_limit", mock_check)
        
        response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/test",
                "custom_alias": None,
                "expiration_date": None
            }
        )
        assert response.status_code == 429
