from app.modules.users.models import User, Role, RoleName
from app.core.security import hash_password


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


def test_client_cannot_access_admin_endpoint(client, db_session):
    # Create CLIENT role
    client_role = Role(name=RoleName.CLIENT)
    db_session.add(client_role)
    db_session.flush()

    # Create CLIENT user
    user = User(
        first_name="John",
        last_name="Doe",
        email="john@example.com",
        password_hash=hash_password("Password123!"),
        role_id=client_role.id,
    )

    db_session.add(user)
    db_session.commit()

    # Login as CLIENT
    login_response = client.post(
        "/auth/login",
        json={
            "email": "john@example.com",
            "password": "Password123!",
        },
    )

    assert login_response.status_code == 200

    access_token = login_response.json()["access_token"]

    # Access ADMIN-only endpoint
    response = client.get(
        "/users",
        headers={"Authorization": f"Bearer {access_token}"},
    )

    assert response.status_code == 403
