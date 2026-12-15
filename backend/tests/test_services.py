def create_sample_service(client):
    return client.post(
        "/api/v1/services/",
        json={
            "name": "Authentication Service",
            "description": "Handles user authentication",
            "status": "online"
        }
    )


def test_create_service(client):
    response = create_sample_service(client)

    assert response.status_code == 201
    assert response.json()["name"] == "Authentication Service"
    assert response.json()["status"] == "online"


def test_get_all_services(client):
    create_sample_service(client)

    response = client.get("/api/v1/services/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_service_by_id(client):
    create_response = create_sample_service(client)
    service_id = create_response.json()["id"]

    response = client.get(
        f"/api/v1/services/{service_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == service_id


def test_update_service(client):
    create_response = create_sample_service(client)
    service_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/services/{service_id}",
        json={
            "description": "Updated authentication service",
            "status": "degraded"
        }
    )

    assert response.status_code == 200
    assert response.json()["status"] == "degraded"
    assert response.json()["description"] == (
        "Updated authentication service"
    )


def test_duplicate_service(client):
    create_sample_service(client)

    response = create_sample_service(client)

    assert response.status_code == 409
    assert response.json()["detail"] == "Service already exists"


def test_service_not_found(client):
    response = client.get("/api/v1/services/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Service not found"


def test_invalid_service_status(client):
    response = client.post(
        "/api/v1/services/",
        json={
            "name": "Invalid Service",
            "description": "Testing invalid status",
            "status": "unknown"
        }
    )

    assert response.status_code == 422


def test_empty_services_list(client):
    response = client.get("/api/v1/services/")

    assert response.status_code == 200
    assert response.json() == []


def test_update_nonexistent_service(client):
    response = client.put(
        "/api/v1/services/999",
        json={
            "description": "Testing missing service",
            "status": "offline"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Service not found"


def test_update_without_changes(client):
    create_response = create_sample_service(client)
    service_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/services/{service_id}",
        json={}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "online"
