"""Tests for SQLAlchemy models — verify fields, defaults, constraints."""
import uuid
from datetime import datetime, timezone

import pytest
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.user import User
from app.models.content import Category, Subcategory, Lesson, LessonSection
from app.models.quiz import Quiz, QuizQuestion
from app.models.sandbox import CodeSandbox
from app.models.interactive import InteractiveDiagram
from app.models.learning_path import LearningPath, LearningPathItem
from app.models.progress import UserLessonProgress, UserQuizAttempt, UserSandboxSubmission, UserPathProgress
from app.models.social import Bookmark, Comment, Achievement, UserAchievement, GlossaryTerm


class TestUserModel:
    async def test_create_user(self, db_session: AsyncSession):
        user = User(
            email="test@example.com",
            hashed_password="hashed",
            display_name="Tester",
        )
        db_session.add(user)
        await db_session.commit()
        await db_session.refresh(user)

        assert user.id is not None
        assert user.email == "test@example.com"
        assert user.role == "learner"
        assert user.is_active is True
        assert user.xp_points == 0
        assert user.current_streak_days == 0
        assert user.longest_streak_days == 0

    async def test_user_email_unique(self, db_session: AsyncSession):
        user1 = User(email="same@example.com", hashed_password="h1", display_name="U1")
        db_session.add(user1)
        await db_session.commit()

        user2 = User(email="same@example.com", hashed_password="h2", display_name="U2")
        db_session.add(user2)
        with pytest.raises(Exception):
            await db_session.commit()

    async def test_user_defaults(self, db_session: AsyncSession):
        user = User(email="def@test.com", hashed_password="h", display_name="D")
        db_session.add(user)
        await db_session.commit()
        await db_session.refresh(user)

        assert user.preferred_language == "en"
        assert user.bio is None
        assert user.avatar_url is None
        assert user.last_activity_date is None


class TestCategoryModel:
    async def test_create_category(self, db_session: AsyncSession):
        cat = Category(
            slug="test-cat",
            name="Test Category",
            description="Desc",
            icon="globe",
            color="#FF0000",
        )
        db_session.add(cat)
        await db_session.commit()
        await db_session.refresh(cat)

        assert cat.id is not None
        assert cat.slug == "test-cat"
        assert cat.is_published is False
        assert cat.lesson_count == 0
        assert cat.sort_order == 0

    async def test_category_slug_unique(self, db_session: AsyncSession):
        c1 = Category(slug="unique", name="C1")
        db_session.add(c1)
        await db_session.commit()

        c2 = Category(slug="unique", name="C2")
        db_session.add(c2)
        with pytest.raises(Exception):
            await db_session.commit()


class TestLessonModel:
    async def test_create_lesson(self, db_session: AsyncSession):
        cat = Category(slug="cat1", name="Cat")
        db_session.add(cat)
        await db_session.commit()

        lesson = Lesson(
            category_id=cat.id,
            slug="lesson1",
            title="Lesson One",
            content_mdx="# Hello",
            difficulty="beginner",
            tags=["http", "web"],
        )
        db_session.add(lesson)
        await db_session.commit()
        await db_session.refresh(lesson)

        assert lesson.id is not None
        assert lesson.is_published is False
        assert lesson.is_free is True
        assert lesson.xp_reward == 10
        assert lesson.view_count == 0
        assert lesson.like_count == 0
        assert lesson.completion_count == 0
        assert lesson.version == 1

    async def test_lesson_category_slug_unique(self, db_session: AsyncSession):
        cat = Category(slug="cat2", name="Cat2")
        db_session.add(cat)
        await db_session.commit()

        l1 = Lesson(category_id=cat.id, slug="same", title="L1", content_mdx="x", difficulty="beginner")
        db_session.add(l1)
        await db_session.commit()

        l2 = Lesson(category_id=cat.id, slug="same", title="L2", content_mdx="y", difficulty="beginner")
        db_session.add(l2)
        with pytest.raises(Exception):
            await db_session.commit()


class TestQuizModel:
    async def test_create_quiz_with_questions(self, db_session: AsyncSession):
        cat = Category(slug="qc", name="QC")
        db_session.add(cat)
        await db_session.commit()

        lesson = Lesson(category_id=cat.id, slug="ql", title="QL", content_mdx="x", difficulty="beginner")
        db_session.add(lesson)
        await db_session.commit()

        quiz = Quiz(lesson_id=lesson.id, title="Test Quiz", passing_score_pct=70, xp_reward=20)
        db_session.add(quiz)
        await db_session.commit()

        q1 = QuizQuestion(
            quiz_id=quiz.id,
            question_type="multiple_choice",
            question_text="What is HTTP?",
            options=[
                {"id": "a", "text": "Protocol", "is_correct": True},
                {"id": "b", "text": "Language", "is_correct": False},
            ],
            correct_answer={"answer": "a"},
        )
        db_session.add(q1)
        await db_session.commit()

        assert quiz.passing_score_pct == 70
        assert quiz.shuffle_questions is True
        assert q1.question_type == "multiple_choice"
        assert q1.points == 1


class TestSandboxModel:
    async def test_create_sandbox(self, db_session: AsyncSession):
        sandbox = CodeSandbox(
            title="Python Hello",
            language="python",
            starter_code='print("Hello")',
            solution_code='print("Hello, World!")',
            instructions="Print Hello World",
            test_cases=[{"input": "", "expected_output": "Hello, World!"}],
            hints=["Use the print function"],
        )
        db_session.add(sandbox)
        await db_session.commit()
        await db_session.refresh(sandbox)

        assert sandbox.id is not None
        assert sandbox.difficulty == "beginner"
        assert sandbox.xp_reward == 15
        assert sandbox.lesson_id is None


class TestLearningPathModel:
    async def test_create_path_with_items(self, db_session: AsyncSession):
        cat = Category(slug="pc", name="PC")
        db_session.add(cat)
        await db_session.commit()

        l1 = Lesson(category_id=cat.id, slug="pl1", title="PL1", content_mdx="x", difficulty="beginner")
        l2 = Lesson(category_id=cat.id, slug="pl2", title="PL2", content_mdx="y", difficulty="beginner")
        db_session.add_all([l1, l2])
        await db_session.commit()

        path = LearningPath(slug="beginner-path", name="Beginner Path", difficulty="beginner")
        db_session.add(path)
        await db_session.commit()

        item1 = LearningPathItem(path_id=path.id, lesson_id=l1.id, sort_order=1)
        item2 = LearningPathItem(path_id=path.id, lesson_id=l2.id, sort_order=2, is_required=False)
        db_session.add_all([item1, item2])
        await db_session.commit()

        assert path.id is not None
        assert item1.is_required is True
        assert item2.is_required is False


class TestProgressModels:
    async def test_create_lesson_progress(self, db_session: AsyncSession):
        user = User(email="p@t.com", hashed_password="h", display_name="P")
        cat = Category(slug="pcat", name="PC")
        db_session.add_all([user, cat])
        await db_session.commit()

        lesson = Lesson(category_id=cat.id, slug="plesson", title="PL", content_mdx="x", difficulty="beginner")
        db_session.add(lesson)
        await db_session.commit()

        progress = UserLessonProgress(
            user_id=user.id,
            lesson_id=lesson.id,
            status="in_progress",
            progress_pct=50,
            started_at=datetime.now(timezone.utc),
        )
        db_session.add(progress)
        await db_session.commit()

        assert progress.status == "in_progress"
        assert progress.progress_pct == 50
        assert progress.time_spent_seconds == 0


class TestSocialModels:
    async def test_create_bookmark(self, db_session: AsyncSession):
        user = User(email="bk@t.com", hashed_password="h", display_name="BK")
        cat = Category(slug="bkcat", name="BKC")
        db_session.add_all([user, cat])
        await db_session.commit()

        lesson = Lesson(category_id=cat.id, slug="bkl", title="BKL", content_mdx="x", difficulty="beginner")
        db_session.add(lesson)
        await db_session.commit()

        bm = Bookmark(user_id=user.id, lesson_id=lesson.id)
        db_session.add(bm)
        await db_session.commit()

        result = await db_session.execute(
            select(Bookmark).where(Bookmark.user_id == user.id)
        )
        assert result.scalar_one_or_none() is not None

    async def test_create_comment_with_reply(self, db_session: AsyncSession):
        user = User(email="cm@t.com", hashed_password="h", display_name="CM")
        cat = Category(slug="cmcat", name="CMC")
        db_session.add_all([user, cat])
        await db_session.commit()

        lesson = Lesson(category_id=cat.id, slug="cml", title="CML", content_mdx="x", difficulty="beginner")
        db_session.add(lesson)
        await db_session.commit()

        parent = Comment(lesson_id=lesson.id, user_id=user.id, content="Great lesson!")
        db_session.add(parent)
        await db_session.commit()

        reply = Comment(
            lesson_id=lesson.id,
            user_id=user.id,
            parent_id=parent.id,
            content="Thanks!",
        )
        db_session.add(reply)
        await db_session.commit()

        assert parent.id is not None
        assert reply.parent_id == parent.id

    async def test_create_achievement(self, db_session: AsyncSession):
        achievement = Achievement(
            slug="first-lesson",
            name="First Steps",
            description="Complete your first lesson",
            icon="star",
            criteria={"type": "lessons_completed", "count": 1},
            rarity="common",
        )
        db_session.add(achievement)
        await db_session.commit()
        assert achievement.xp_reward == 50

    async def test_create_glossary_term(self, db_session: AsyncSession):
        term = GlossaryTerm(
            term="API",
            definition="Application Programming Interface — a way for programs to talk to each other.",
            category="web",
        )
        db_session.add(term)
        await db_session.commit()
        assert term.id is not None
        assert term.term == "API"
