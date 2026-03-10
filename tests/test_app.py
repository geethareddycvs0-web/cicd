import pytest
import json
from app import create_app


@pytest.fixture
def client():
    """Create a test client for the Flask app."""
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestHomeRoute:
    def test_home_status_code(self, client):
        """Home route returns 200."""
        response = client.get("/")
        assert response.status_code == 200

    def test_home_returns_json(self, client):
        """Home route returns valid JSON."""
        response = client.get("/")
        data = json.loads(response.data)
        assert "message" in data
        assert "status" in data
        assert "version" in data

    def test_home_status_value(self, client):
        """Home route status field is 'running'."""
        response = client.get("/")
        data = json.loads(response.data)
        assert data["status"] == "running"


class TestHealthRoute:
    def test_health_status_code(self, client):
        """Health route returns 200."""
        response = client.get("/health")
        assert response.status_code == 200

    def test_health_status_healthy(self, client):
        """Health route status is 'healthy'."""
        response = client.get("/health")
        data = json.loads(response.data)
        assert data["status"] == "healthy"

    def test_health_has_timestamp(self, client):
        """Health route includes a timestamp."""
        response = client.get("/health")
        data = json.loads(response.data)
        assert "timestamp" in data
        assert data["timestamp"].endswith("Z")

    def test_health_has_python_version(self, client):
        """Health route includes python_version field."""
        response = client.get("/health")
        data = json.loads(response.data)
        assert "python_version" in data


class TestInfoRoute:
    def test_info_status_code(self, client):
        """API info route returns 200."""
        response = client.get("/api/info")
        assert response.status_code == 200

    def test_info_has_required_fields(self, client):
        """API info route has all required fields."""
        response = client.get("/api/info")
        data = json.loads(response.data)
        assert "app" in data
        assert "author" in data
        assert "tech_stack" in data
        assert "devops_skills" in data

    def test_info_tech_stack_is_list(self, client):
        """Tech stack should be a list."""
        response = client.get("/api/info")
        data = json.loads(response.data)
        assert isinstance(data["tech_stack"], list)
        assert len(data["tech_stack"]) > 0


class TestInvalidRoutes:
    def test_404_for_unknown_route(self, client):
        """Unknown routes return 404."""
        response = client.get("/nonexistent")
        assert response.status_code == 404
