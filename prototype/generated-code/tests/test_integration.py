"""
Integration tests for URL shortener service.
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
        db.rollback()
    finally:
        db.close()


class TestEndToEndWorkflow:
    """Integration tests for complete workflows."""
    
    def test_complete_shorten_redirect_analytics_workflow(self, client, db_session):
        """Test complete workflow: create, redirect, analytics."""
        # Step 1: Create short URL
        create_response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/complete-test",
                "custom_alias": None,
                "expiration_date": None
            }
        )
        assert create_response.status_code == 201
        short_code = create_response.json()["short_code"]
        
        # Step 2: Redirect multiple times
        for _ in range(5):
            redirect_response = client.get(f"/{short_code}")
            assert redirect_response.status_code == 302
        
        # Step 3: Check analytics
        analytics_response = client.get(f"/analytics/{short_code}")
        assert analytics_response.status_code == 200
        analytics_data = analytics_response.json()
        assert analytics_data["total_clicks"] >= 5
    
    def test_expiration_workflow(self, client, db_session):
        """Test workflow with expiration."""
        # Create URL with expiration in the past
        expiration = (datetime.utcnow() - timedelta(days=1)).isoformat()
        create_response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/expired",
                "custom_alias": None,
                "expiration_date": expiration
            }
        )
        assert create_response.status_code == 201
        short_code = create_response.json()["short_code"]
        
        # Try to redirect - should fail
        redirect_response = client.get(f"/{short_code}")
        assert redirect_response.status_code == 404
    
    def test_custom_alias_workflow(self, client, db_session):
        """Test workflow with custom alias."""
        # Create with custom alias
        create_response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/alias-test",
                "custom_alias": "myalias",
                "expiration_date": None
            }
        )
        assert create_response.status_code == 201
        
        # Try to create duplicate - should fail
        duplicate_response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/other",
                "custom_alias": "myalias",
                "expiration_date": None
            }
        )
        assert duplicate_response.status_code == 400
        
        # Redirect using alias
        redirect_response = client.get("/myalias")
        assert redirect_response.status_code == 302
    
    def test_cache_behavior(self, client, db_session):
        """Test that caching works correctly."""
        # Create short URL
        create_response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/cache-test",
                "custom_alias": None,
                "expiration_date": None
            }
        )
        short_code = create_response.json()["short_code"]
        
        # First redirect - should hit database
        redirect_response_1 = client.get(f"/{short_code}")
        assert redirect_response_1.status_code == 302
        
        # Second redirect - should hit cache
        redirect_response_2 = client.get(f"/{short_code}")
        assert redirect_response_2.status_code == 302
        
        # Both should return same location
        assert redirect_response_1.headers["location"] == redirect_response_2.headers["location"]


class TestErrorHandling:
    """Integration tests for error handling."""
    
    def test_database_connection_failure(self, client, db_session, monkeypatch):
        """Test behavior when database is unavailable."""
        from ..persistence.database import engine
        
        # Mock engine to raise exception
        def mock_connect():
            raise Exception("Database connection failed")
        
        monkeypatch.setattr(engine, "connect", mock_connect)
        
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["database"] == "unhealthy"
    
    def test_redis_connection_failure(self, client, db_session, monkeypatch):
        """Test behavior when Redis is unavailable."""
        from ..api.main import redis_client
        
        # Mock Redis to raise exception
        def mock_ping():
            raise Exception("Redis connection failed")
        
        monkeypatch.setattr(redis_client, "ping", mock_ping)
        
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["cache"] == "unhealthy"
    
    def test_malformed_request(self, client, db_session):
        """Test handling of malformed requests."""
        response = client.post(
            "/shorten",
            json={
                "url": "not-a-valid-url",
                "custom_alias": "invalid!",
                "expiration_date": "not-a-date"
            }
        )
        assert response.status_code == 422


class TestConcurrency:
    """Integration tests for concurrent operations."""
    
    def test_concurrent_redirects(self, client, db_session):
        """Test that concurrent redirects work correctly."""
        # Create short URL
        create_response = client.post(
            "/shorten",
            json={
                "url": "https://example.com/concurrent",
                "custom_alias": None,
                "expiration_date": None
            }
        )
        short_code = create_response.json()["short_code"]
        
        # Make concurrent redirects
        import concurrent.futures
        
        def make_redirect():
            return client.get(f"/{short_code}")
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_redirect) for _ in range(10)]
            results = [f.result() for f in concurrent.futures.as_completed(futures)]
        
        # All should succeed
        assert all(r.status_code == 302 for r in results)
        
        # Analytics should reflect all clicks
        analytics_response = client.get(f"/analytics/{short_code}")
        assert analytics_response.json()["total_clicks"] >= 10
