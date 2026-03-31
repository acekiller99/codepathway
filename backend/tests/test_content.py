"""Tests for the content API endpoints (categories and lessons)."""
import uuid

import pytest
from httpx import AsyncClient

from app.models.user import User
from app.models.content import Category, Lesson
from tests.conftest import get_auth_header


class TestListCategories:
    async def test_list_categories_empty(self, client: AsyncClient):
        resp = await client.get("/api/v1/categories")
        assert resp.status_code == 200
        assert resp.json() == []

    async def test_list_categories_published_only(
        self, client: AsyncClient, test_category: Category, db_session
    ):
        # Add unpublished category
        unpub = Category(
            id=uuid.uuid4(),
            slug="hidden",
            name="Hidden Category",
            is_published=False,
        )
        db_session.add(unpub)
        await db_session.commit()

        resp = await client.get("/api/v1/categories")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 1
        assert data[0]["slug"] == "test-category"

    async def test_list_categories_fields(self, client: AsyncClient, test_category: Category):
        resp = await client.get("/api/v1/categories")
        data = resp.json()[0]
        assert data["slug"] == "test-category"
        assert data["name"] == "Test Category"
        assert data["icon"] == "code"
        assert data["color"] == "#3B82F6"
        assert data["difficulty_level"] == "beginner"
        assert "lesson_count" in data


class TestGetCategory:
    async def test_get_category_by_slug(self, client: AsyncClient, test_category: Category):
        resp = await client.get(f"/api/v1/categories/{test_category.slug}")
        assert resp.status_code == 200
        data = resp.json()
        assert data["name"] == "Test Category"
        assert data["description"] == "A test category"

    async def test_get_category_not_found(self, client: AsyncClient):
        resp = await client.get("/api/v1/categories/nonexistent")
        assert resp.status_code == 404


class TestCategoryLessons:
    async def test_get_category_lessons(
        self, client: AsyncClient, test_category: Category, test_lesson: Lesson
    ):
        resp = await client.get(f"/api/v1/categories/{test_category.slug}/lessons")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 1
        assert data[0]["slug"] == "test-lesson"
        assert data[0]["title"] == "Test Lesson"

    async def test_get_category_lessons_excludes_unpublished(
        self, client: AsyncClient, test_category: Category, test_lesson: Lesson, unpublished_lesson: Lesson
    ):
        resp = await client.get(f"/api/v1/categories/{test_category.slug}/lessons")
        data = resp.json()
        slugs = [l["slug"] for l in data]
        assert "test-lesson" in slugs
        assert "draft-lesson" not in slugs

    async def test_get_category_lessons_filter_difficulty(
        self, client: AsyncClient, test_category: Category, test_lesson: Lesson
    ):
        resp = await client.get(
            f"/api/v1/categories/{test_category.slug}/lessons?difficulty=beginner"
        )
        assert resp.status_code == 200
        assert len(resp.json()) == 1

        resp = await client.get(
            f"/api/v1/categories/{test_category.slug}/lessons?difficulty=advanced"
        )
        assert resp.status_code == 200
        assert len(resp.json()) == 0

    async def test_get_category_lessons_not_found(self, client: AsyncClient):
        resp = await client.get("/api/v1/categories/nonexistent/lessons")
        assert resp.status_code == 404


class TestListLessons:
    async def test_list_lessons(self, client: AsyncClient, test_lesson: Lesson):
        resp = await client.get("/api/v1/lessons")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) >= 1
        assert any(l["slug"] == "test-lesson" for l in data)

    async def test_list_lessons_filter_by_tag(self, client: AsyncClient, test_lesson: Lesson):
        resp = await client.get("/api/v1/lessons?tag=test")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) >= 1

    async def test_list_lessons_filter_by_difficulty(self, client: AsyncClient, test_lesson: Lesson):
        resp = await client.get("/api/v1/lessons?difficulty=beginner")
        assert resp.status_code == 200
        data = resp.json()
        assert all(l["difficulty"] == "beginner" for l in data)

    async def test_list_lessons_with_limit(self, client: AsyncClient, test_lesson: Lesson):
        resp = await client.get("/api/v1/lessons?limit=1")
        assert resp.status_code == 200
        assert len(resp.json()) <= 1


class TestGetLesson:
    async def test_get_lesson_by_slug(self, client: AsyncClient, test_lesson: Lesson):
        resp = await client.get(f"/api/v1/lessons/{test_lesson.slug}")
        assert resp.status_code == 200
        data = resp.json()
        assert data["title"] == "Test Lesson"
        assert data["content_mdx"].startswith("# Test Lesson")
        assert data["difficulty"] == "beginner"
        assert data["xp_reward"] == 10

    async def test_get_lesson_increments_view_count(self, client: AsyncClient, test_lesson: Lesson):
        # First request
        resp1 = await client.get(f"/api/v1/lessons/{test_lesson.slug}")
        count1 = resp1.json()["view_count"]

        # Second request
        resp2 = await client.get(f"/api/v1/lessons/{test_lesson.slug}")
        count2 = resp2.json()["view_count"]

        assert count2 == count1 + 1

    async def test_get_lesson_not_found(self, client: AsyncClient):
        resp = await client.get("/api/v1/lessons/nonexistent")
        assert resp.status_code == 404

    async def test_lesson_response_has_required_fields(self, client: AsyncClient, test_lesson: Lesson):
        resp = await client.get(f"/api/v1/lessons/{test_lesson.slug}")
        data = resp.json()
        required_fields = [
            "id", "category_id", "slug", "title", "content_mdx",
            "difficulty", "tags", "has_quiz", "has_sandbox",
            "xp_reward", "view_count", "like_count", "completion_count",
            "created_at", "updated_at",
        ]
        for field in required_fields:
            assert field in data, f"Missing field: {field}"


class TestAdminCategories:
    async def test_create_category_as_admin(self, client: AsyncClient, admin_user: User):
        headers = get_auth_header(admin_user)
        resp = await client.post("/api/v1/admin/categories", headers=headers, json={
            "name": "New Category",
            "slug": "new-category",
            "description": "A brand new category",
            "icon": "globe",
            "color": "#10B981",
            "difficulty_level": "beginner",
            "is_published": True,
        })
        assert resp.status_code == 201
        data = resp.json()
        assert data["name"] == "New Category"
        assert data["slug"] == "new-category"

    async def test_create_category_as_learner_forbidden(self, client: AsyncClient, test_user: User):
        headers = get_auth_header(test_user)
        resp = await client.post("/api/v1/admin/categories", headers=headers, json={
            "name": "Forbidden",
            "slug": "forbidden",
        })
        assert resp.status_code == 403

    async def test_create_category_duplicate_slug(
        self, client: AsyncClient, admin_user: User, test_category: Category
    ):
        headers = get_auth_header(admin_user)
        resp = await client.post("/api/v1/admin/categories", headers=headers, json={
            "name": "Duplicate",
            "slug": "test-category",
        })
        assert resp.status_code == 409

    async def test_update_category(
        self, client: AsyncClient, admin_user: User, test_category: Category
    ):
        headers = get_auth_header(admin_user)
        resp = await client.put(
            f"/api/v1/admin/categories/{test_category.id}",
            headers=headers,
            json={"name": "Updated Category Name"},
        )
        assert resp.status_code == 200
        assert resp.json()["name"] == "Updated Category Name"


class TestAdminLessons:
    async def test_create_lesson_as_admin(
        self, client: AsyncClient, admin_user: User, test_category: Category
    ):
        headers = get_auth_header(admin_user)
        resp = await client.post("/api/v1/admin/lessons", headers=headers, json={
            "title": "Admin Lesson",
            "slug": "admin-lesson",
            "content_mdx": "# Admin Lesson\n\nContent here.",
            "difficulty": "beginner",
            "category_id": str(test_category.id),
            "tags": ["admin", "test"],
            "estimated_minutes": 15,
        })
        assert resp.status_code == 201
        data = resp.json()
        assert data["title"] == "Admin Lesson"
        assert data["slug"] == "admin-lesson"
        assert data["category_id"] == str(test_category.id)

    async def test_create_lesson_as_author(
        self, client: AsyncClient, author_user: User, test_category: Category
    ):
        headers = get_auth_header(author_user)
        resp = await client.post("/api/v1/admin/lessons", headers=headers, json={
            "title": "Author Lesson",
            "slug": "author-lesson",
            "content_mdx": "# Author Lesson\n\nBy author.",
            "difficulty": "intermediate",
            "category_id": str(test_category.id),
        })
        assert resp.status_code == 201

    async def test_create_lesson_as_learner_forbidden(
        self, client: AsyncClient, test_user: User, test_category: Category
    ):
        headers = get_auth_header(test_user)
        resp = await client.post("/api/v1/admin/lessons", headers=headers, json={
            "title": "Forbidden Lesson",
            "slug": "forbidden-lesson",
            "content_mdx": "# No Access",
            "difficulty": "beginner",
            "category_id": str(test_category.id),
        })
        assert resp.status_code == 403

    async def test_update_lesson(
        self, client: AsyncClient, admin_user: User, test_lesson: Lesson
    ):
        headers = get_auth_header(admin_user)
        resp = await client.put(
            f"/api/v1/admin/lessons/{test_lesson.id}",
            headers=headers,
            json={"title": "Updated Lesson Title"},
        )
        assert resp.status_code == 200
        assert resp.json()["title"] == "Updated Lesson Title"

    async def test_publish_lesson_toggle(
        self, client: AsyncClient, admin_user: User, unpublished_lesson: Lesson
    ):
        headers = get_auth_header(admin_user)
        # Publish
        resp = await client.put(
            f"/api/v1/admin/lessons/{unpublished_lesson.id}/publish",
            headers=headers,
        )
        assert resp.status_code == 200
        assert resp.json()["is_published"] is True
        assert resp.json()["published_at"] is not None

        # Unpublish
        resp = await client.put(
            f"/api/v1/admin/lessons/{unpublished_lesson.id}/publish",
            headers=headers,
        )
        assert resp.status_code == 200
        assert resp.json()["is_published"] is False

    async def test_publish_requires_admin(
        self, client: AsyncClient, author_user: User, unpublished_lesson: Lesson
    ):
        headers = get_auth_header(author_user)
        resp = await client.put(
            f"/api/v1/admin/lessons/{unpublished_lesson.id}/publish",
            headers=headers,
        )
        assert resp.status_code == 403
