"""
Test configuration and shared fixtures for CodePathway backend tests.

Uses SQLite (async via aiosqlite) as an in-memory database for speed.
Overrides the real DB dependency so no PostgreSQL is needed.
"""
import uuid
import asyncio
from datetime import datetime, timezone

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy import event
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.database import Base, get_db
from app.main import app
from app.auth.security import hash_password, create_access_token
from app.models.user import User
from app.models.content import Category, Lesson


# ---------------------------------------------------------------------------
# Engine & session for test DB (SQLite in-memory)
# ---------------------------------------------------------------------------
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

test_engine = create_async_engine(TEST_DATABASE_URL, echo=False)
TestSessionLocal = async_sessionmaker(test_engine, class_=AsyncSession, expire_on_commit=False)


# Enable foreign key support in SQLite
@event.listens_for(test_engine.sync_engine, "connect")
def _set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


# ---------------------------------------------------------------------------
# Database setup / teardown
# ---------------------------------------------------------------------------
@pytest_asyncio.fixture(autouse=True)
async def setup_database():
    """Create all tables before each test, drop after."""
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


# ---------------------------------------------------------------------------
# DB session fixture (overrides FastAPI dependency)
# ---------------------------------------------------------------------------
@pytest_asyncio.fixture
async def db_session():
    async with TestSessionLocal() as session:
        yield session


@pytest_asyncio.fixture(autouse=True)
async def override_get_db(db_session: AsyncSession):
    """Override the app's get_db to use the test session."""
    async def _get_test_db():
        yield db_session

    app.dependency_overrides[get_db] = _get_test_db
    yield
    app.dependency_overrides.clear()


# ---------------------------------------------------------------------------
# HTTP client
# ---------------------------------------------------------------------------
@pytest_asyncio.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


# ---------------------------------------------------------------------------
# Helper fixtures: pre-created users
# ---------------------------------------------------------------------------
@pytest_asyncio.fixture
async def test_user(db_session: AsyncSession) -> User:
    """Create a regular learner user."""
    user = User(
        id=uuid.uuid4(),
        email="learner@test.com",
        hashed_password=hash_password("testpass123"),
        display_name="Test Learner",
        role="learner",
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest_asyncio.fixture
async def admin_user(db_session: AsyncSession) -> User:
    """Create an admin user."""
    user = User(
        id=uuid.uuid4(),
        email="admin@test.com",
        hashed_password=hash_password("adminpass123"),
        display_name="Admin User",
        role="admin",
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest_asyncio.fixture
async def author_user(db_session: AsyncSession) -> User:
    """Create an author user."""
    user = User(
        id=uuid.uuid4(),
        email="author@test.com",
        hashed_password=hash_password("authorpass123"),
        display_name="Author User",
        role="author",
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


def get_auth_header(user: User) -> dict:
    """Generate Authorization header for a user."""
    token = create_access_token(user.id)
    return {"Authorization": f"Bearer {token}"}


# ---------------------------------------------------------------------------
# Helper fixtures: pre-created content
# ---------------------------------------------------------------------------
@pytest_asyncio.fixture
async def test_category(db_session: AsyncSession) -> Category:
    """Create a published test category."""
    cat = Category(
        id=uuid.uuid4(),
        slug="test-category",
        name="Test Category",
        description="A test category",
        icon="code",
        color="#3B82F6",
        difficulty_level="beginner",
        is_published=True,
        sort_order=1,
    )
    db_session.add(cat)
    await db_session.commit()
    await db_session.refresh(cat)
    return cat


@pytest_asyncio.fixture
async def test_lesson(db_session: AsyncSession, test_category: Category, test_user: User) -> Lesson:
    """Create a published test lesson."""
    lesson = Lesson(
        id=uuid.uuid4(),
        category_id=test_category.id,
        slug="test-lesson",
        title="Test Lesson",
        subtitle="A test lesson subtitle",
        content_mdx="# Test Lesson\n\nThis is test content.\n\n## Section 1\n\nSome text here.",
        difficulty="beginner",
        estimated_minutes=10,
        tags=["test", "beginner"],
        is_published=True,
        has_quiz=False,
        has_sandbox=False,
        xp_reward=10,
        sort_order=1,
        author_id=test_user.id,
    )
    db_session.add(lesson)
    await db_session.commit()
    await db_session.refresh(lesson)
    return lesson


@pytest_asyncio.fixture
async def unpublished_lesson(db_session: AsyncSession, test_category: Category) -> Lesson:
    """Create an unpublished test lesson (draft)."""
    lesson = Lesson(
        id=uuid.uuid4(),
        category_id=test_category.id,
        slug="draft-lesson",
        title="Draft Lesson",
        content_mdx="# Draft\n\nNot published yet.",
        difficulty="intermediate",
        is_published=False,
        sort_order=2,
    )
    db_session.add(lesson)
    await db_session.commit()
    await db_session.refresh(lesson)
    return lesson
