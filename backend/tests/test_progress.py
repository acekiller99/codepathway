"""Tests for the progress API endpoints."""
import uuid
from datetime import datetime, timezone, timedelta

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.models.content import Lesson
from app.models.progress import UserLessonProgress
from tests.conftest import get_auth_header


class TestStartLesson:
    async def test_start_lesson(self, client: AsyncClient, test_user: User, test_lesson: Lesson):
        headers = get_auth_header(test_user)
        resp = await client.post(
            f"/api/v1/progress/lesson/{test_lesson.id}/start",
            headers=headers,
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["status"] == "started"
        assert data["progress_pct"] == 0

    async def test_start_lesson_idempotent(
        self, client: AsyncClient, test_user: User, test_lesson: Lesson
    ):
        """Starting the same lesson twice should not error."""
        headers = get_auth_header(test_user)
        await client.post(f"/api/v1/progress/lesson/{test_lesson.id}/start", headers=headers)
        resp = await client.post(f"/api/v1/progress/lesson/{test_lesson.id}/start", headers=headers)
        assert resp.status_code == 200

    async def test_start_nonexistent_lesson(self, client: AsyncClient, test_user: User):
        headers = get_auth_header(test_user)
        fake_id = str(uuid.uuid4())
        resp = await client.post(f"/api/v1/progress/lesson/{fake_id}/start", headers=headers)
        assert resp.status_code == 404

    async def test_start_lesson_unauthenticated(self, client: AsyncClient, test_lesson: Lesson):
        resp = await client.post(f"/api/v1/progress/lesson/{test_lesson.id}/start")
        assert resp.status_code in (401, 403)


class TestCompleteLesson:
    async def test_complete_lesson(
        self, client: AsyncClient, test_user: User, test_lesson: Lesson
    ):
        headers = get_auth_header(test_user)
        # Start first
        await client.post(f"/api/v1/progress/lesson/{test_lesson.id}/start", headers=headers)

        # Complete
        resp = await client.post(
            f"/api/v1/progress/lesson/{test_lesson.id}/complete",
            headers=headers,
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["status"] == "completed"
        assert data["xp_earned"] >= 10  # base XP reward

    async def test_complete_lesson_awards_xp(
        self, client: AsyncClient, test_user: User, test_lesson: Lesson
    ):
        headers = get_auth_header(test_user)
        initial_xp = test_user.xp_points

        resp = await client.post(
            f"/api/v1/progress/lesson/{test_lesson.id}/complete",
            headers=headers,
        )
        data = resp.json()
        assert data["total_xp"] > initial_xp

    async def test_complete_already_completed(
        self, client: AsyncClient, test_user: User, test_lesson: Lesson
    ):
        headers = get_auth_header(test_user)
        # Complete once
        await client.post(f"/api/v1/progress/lesson/{test_lesson.id}/complete", headers=headers)

        # Complete again — should return already_completed
        resp = await client.post(
            f"/api/v1/progress/lesson/{test_lesson.id}/complete",
            headers=headers,
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["status"] == "already_completed"
        assert data["xp_earned"] == 0

    async def test_complete_nonexistent_lesson(self, client: AsyncClient, test_user: User):
        headers = get_auth_header(test_user)
        fake_id = str(uuid.uuid4())
        resp = await client.post(f"/api/v1/progress/lesson/{fake_id}/complete", headers=headers)
        assert resp.status_code == 404


class TestGetLessonProgress:
    async def test_get_progress_empty(self, client: AsyncClient, test_user: User):
        headers = get_auth_header(test_user)
        resp = await client.get("/api/v1/progress/lessons", headers=headers)
        assert resp.status_code == 200
        assert resp.json() == []

    async def test_get_progress_after_start(
        self, client: AsyncClient, test_user: User, test_lesson: Lesson
    ):
        headers = get_auth_header(test_user)
        await client.post(f"/api/v1/progress/lesson/{test_lesson.id}/start", headers=headers)

        resp = await client.get("/api/v1/progress/lessons", headers=headers)
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 1
        assert data[0]["lesson_id"] == str(test_lesson.id)
        assert data[0]["status"] == "in_progress"

    async def test_get_progress_after_complete(
        self, client: AsyncClient, test_user: User, test_lesson: Lesson
    ):
        headers = get_auth_header(test_user)
        await client.post(f"/api/v1/progress/lesson/{test_lesson.id}/complete", headers=headers)

        resp = await client.get("/api/v1/progress/lessons", headers=headers)
        data = resp.json()
        assert len(data) == 1
        assert data[0]["status"] == "completed"
        assert data[0]["progress_pct"] == 100

    async def test_get_progress_unauthenticated(self, client: AsyncClient):
        resp = await client.get("/api/v1/progress/lessons")
        assert resp.status_code in (401, 403)


class TestGetStats:
    async def test_get_stats_new_user(self, client: AsyncClient, test_user: User):
        headers = get_auth_header(test_user)
        resp = await client.get("/api/v1/progress/stats", headers=headers)
        assert resp.status_code == 200
        data = resp.json()
        assert data["xp_points"] == 0
        assert data["current_streak"] == 0
        assert data["longest_streak"] == 0
        assert data["lessons_completed"] == 0
        assert data["total_time_seconds"] == 0

    async def test_get_stats_after_completion(
        self, client: AsyncClient, test_user: User, test_lesson: Lesson
    ):
        headers = get_auth_header(test_user)
        await client.post(f"/api/v1/progress/lesson/{test_lesson.id}/complete", headers=headers)

        resp = await client.get("/api/v1/progress/stats", headers=headers)
        data = resp.json()
        assert data["lessons_completed"] == 1
        assert data["xp_points"] > 0
        assert data["current_streak"] >= 1

    async def test_get_stats_unauthenticated(self, client: AsyncClient):
        resp = await client.get("/api/v1/progress/stats")
        assert resp.status_code in (401, 403)
