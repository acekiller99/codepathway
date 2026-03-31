"""Tests for the auth API endpoints."""
import pytest
from httpx import AsyncClient

from app.models.user import User
from tests.conftest import get_auth_header


class TestRegister:
    async def test_register_success(self, client: AsyncClient):
        resp = await client.post("/api/v1/auth/register", json={
            "email": "new@example.com",
            "password": "securepass123",
            "display_name": "New User",
        })
        assert resp.status_code == 201
        data = resp.json()
        assert "access_token" in data
        assert "refresh_token" in data
        assert data["token_type"] == "bearer"

    async def test_register_duplicate_email(self, client: AsyncClient, test_user: User):
        resp = await client.post("/api/v1/auth/register", json={
            "email": "learner@test.com",
            "password": "anotherpass123",
            "display_name": "Duplicate",
        })
        assert resp.status_code == 409
        assert "already registered" in resp.json()["detail"]

    async def test_register_short_password(self, client: AsyncClient):
        resp = await client.post("/api/v1/auth/register", json={
            "email": "short@example.com",
            "password": "short",
            "display_name": "Short Pass",
        })
        assert resp.status_code == 422  # validation error

    async def test_register_invalid_email(self, client: AsyncClient):
        resp = await client.post("/api/v1/auth/register", json={
            "email": "not-an-email",
            "password": "securepass123",
            "display_name": "Bad Email",
        })
        assert resp.status_code == 422

    async def test_register_missing_display_name(self, client: AsyncClient):
        resp = await client.post("/api/v1/auth/register", json={
            "email": "missing@example.com",
            "password": "securepass123",
        })
        assert resp.status_code == 422


class TestLogin:
    async def test_login_success(self, client: AsyncClient, test_user: User):
        resp = await client.post("/api/v1/auth/login", json={
            "email": "learner@test.com",
            "password": "testpass123",
        })
        assert resp.status_code == 200
        data = resp.json()
        assert "access_token" in data
        assert "refresh_token" in data

    async def test_login_wrong_password(self, client: AsyncClient, test_user: User):
        resp = await client.post("/api/v1/auth/login", json={
            "email": "learner@test.com",
            "password": "wrongpassword",
        })
        assert resp.status_code == 401
        assert "Invalid" in resp.json()["detail"]

    async def test_login_nonexistent_user(self, client: AsyncClient):
        resp = await client.post("/api/v1/auth/login", json={
            "email": "nobody@test.com",
            "password": "somepass123",
        })
        assert resp.status_code == 401


class TestRefreshToken:
    async def test_refresh_token_success(self, client: AsyncClient, test_user: User):
        # First login to get refresh token
        login_resp = await client.post("/api/v1/auth/login", json={
            "email": "learner@test.com",
            "password": "testpass123",
        })
        refresh_token = login_resp.json()["refresh_token"]

        # Use refresh token
        resp = await client.post("/api/v1/auth/refresh", json={
            "refresh_token": refresh_token,
        })
        assert resp.status_code == 200
        data = resp.json()
        assert "access_token" in data
        assert "refresh_token" in data

    async def test_refresh_with_invalid_token(self, client: AsyncClient):
        resp = await client.post("/api/v1/auth/refresh", json={
            "refresh_token": "invalid.token.here",
        })
        assert resp.status_code == 401

    async def test_refresh_with_access_token_fails(self, client: AsyncClient, test_user: User):
        """Access tokens should not work as refresh tokens."""
        login_resp = await client.post("/api/v1/auth/login", json={
            "email": "learner@test.com",
            "password": "testpass123",
        })
        access_token = login_resp.json()["access_token"]

        resp = await client.post("/api/v1/auth/refresh", json={
            "refresh_token": access_token,
        })
        assert resp.status_code == 401


class TestMe:
    async def test_get_me_authenticated(self, client: AsyncClient, test_user: User):
        headers = get_auth_header(test_user)
        resp = await client.get("/api/v1/auth/me", headers=headers)
        assert resp.status_code == 200
        data = resp.json()
        assert data["email"] == "learner@test.com"
        assert data["display_name"] == "Test Learner"
        assert data["role"] == "learner"
        assert data["xp_points"] == 0
        assert data["current_streak_days"] == 0

    async def test_get_me_unauthenticated(self, client: AsyncClient):
        resp = await client.get("/api/v1/auth/me")
        assert resp.status_code in (401, 403)

    async def test_get_me_invalid_token(self, client: AsyncClient):
        resp = await client.get("/api/v1/auth/me", headers={
            "Authorization": "Bearer invalid.token.here",
        })
        assert resp.status_code == 401

    async def test_update_me(self, client: AsyncClient, test_user: User):
        headers = get_auth_header(test_user)
        resp = await client.put("/api/v1/auth/me", headers=headers, json={
            "display_name": "Updated Name",
            "bio": "I love learning!",
        })
        assert resp.status_code == 200
        data = resp.json()
        assert data["display_name"] == "Updated Name"
        assert data["bio"] == "I love learning!"

    async def test_update_me_partial(self, client: AsyncClient, test_user: User):
        """Should update only provided fields."""
        headers = get_auth_header(test_user)
        resp = await client.put("/api/v1/auth/me", headers=headers, json={
            "bio": "Just bio update",
        })
        assert resp.status_code == 200
        data = resp.json()
        assert data["display_name"] == "Test Learner"  # unchanged
        assert data["bio"] == "Just bio update"
