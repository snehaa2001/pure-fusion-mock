from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_volume_success():
    volume_data = {
        "name": "test-volume",
        "size_gb": 100,
        "performance_class": "gold",
        "protection_policy": "daily_snapshot",
        "environment": "dev",
        "tags": {"project": "test"}
    }

    response = client.post("/v1/volumes", json=volume_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "test-volume"
    assert data["size_gb"] == 100
    assert data["status"] == "creating"
    assert "id" in data

def test_create_volume_invalid_size():
    volume_data = {
        "name": "test-volume-2",
        "size_gb": 5,
        "performance_class": "gold",
        "protection_policy": "daily_snapshot",
        "environment": "dev"
    }

    response = client.post("/v1/volumes", json=volume_data)
    assert response.status_code == 400

def test_create_volume_invalid_performance_class():
    volume_data = {
        "name": "test-volume-3",
        "size_gb": 100,
        "performance_class": "platinum",
        "protection_policy": "daily_snapshot",
        "environment": "dev"
    }

    response = client.post("/v1/volumes", json=volume_data)
    assert response.status_code == 400

def test_create_volume_duplicate_name():
    volume_data = {
        "name": "duplicate-volume",
        "size_gb": 100,
        "performance_class": "silver",
        "protection_policy": "daily_snapshot",
        "environment": "dev"
    }

    response1 = client.post("/v1/volumes", json=volume_data)
    assert response1.status_code == 201

    response2 = client.post("/v1/volumes", json=volume_data)
    assert response2.status_code == 409

def test_create_volume_simulated_error():
    volume_data = {
        "name": "error-volume",
        "size_gb": 100,
        "performance_class": "silver",
        "protection_policy": "daily_snapshot",
        "environment": "dev"
    }

    response = client.post("/v1/volumes", json=volume_data)
    assert response.status_code == 500

def test_get_volumes():
    response = client.get("/v1/volumes")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_delete_volume_not_found():
    response = client.delete("/v1/volumes/nonexistent-id")
    assert response.status_code == 404

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
