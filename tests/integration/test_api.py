
def test_api_starts(client):
    response = client.get("/docs")
    assert response.status_code == 200


def test_login_invalid_credentials(client):
    response = client.post(
        "/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "unknown@example.com",
        },
    )

    assert response.status_code == 401


def test_protected_route_without_token(client):
    response = client.get("/auth/me")

    assert response.status_code == 401
