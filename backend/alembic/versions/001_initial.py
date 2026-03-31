"""initial schema

Revision ID: 001_initial
Revises:
Create Date: 2026-03-31

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "001_initial"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Users
    op.create_table(
        "users",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("email", sa.String(255), unique=True, nullable=False, index=True),
        sa.Column("hashed_password", sa.String(255), nullable=False),
        sa.Column("display_name", sa.String(100), nullable=False),
        sa.Column("avatar_url", sa.String(500)),
        sa.Column("role", sa.String(20), server_default="learner"),
        sa.Column("bio", sa.Text()),
        sa.Column("preferred_language", sa.String(10), server_default="en"),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true")),
        sa.Column("xp_points", sa.Integer(), server_default=sa.text("0")),
        sa.Column("current_streak_days", sa.Integer(), server_default=sa.text("0")),
        sa.Column("longest_streak_days", sa.Integer(), server_default=sa.text("0")),
        sa.Column("last_activity_date", sa.Date()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Categories
    op.create_table(
        "categories",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("slug", sa.String(100), unique=True, nullable=False, index=True),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("description", sa.Text()),
        sa.Column("icon", sa.String(50)),
        sa.Column("color", sa.String(7)),
        sa.Column("cover_image_url", sa.String(500)),
        sa.Column("difficulty_level", sa.String(20), server_default="beginner"),
        sa.Column("estimated_total_hours", sa.Numeric(5, 1)),
        sa.Column("sort_order", sa.Integer(), server_default=sa.text("0")),
        sa.Column("is_published", sa.Boolean(), server_default=sa.text("false")),
        sa.Column("lesson_count", sa.Integer(), server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Subcategories
    op.create_table(
        "subcategories",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("category_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("categories.id", ondelete="CASCADE"), nullable=False),
        sa.Column("slug", sa.String(100), nullable=False),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("description", sa.Text()),
        sa.Column("sort_order", sa.Integer(), server_default=sa.text("0")),
        sa.UniqueConstraint("category_id", "slug"),
    )

    # Lessons
    op.create_table(
        "lessons",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("category_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("categories.id", ondelete="CASCADE"), nullable=False),
        sa.Column("subcategory_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("subcategories.id", ondelete="SET NULL")),
        sa.Column("slug", sa.String(150), nullable=False, index=True),
        sa.Column("title", sa.String(300), nullable=False),
        sa.Column("subtitle", sa.Text()),
        sa.Column("content_mdx", sa.Text(), nullable=False),
        sa.Column("content_format", sa.String(10), server_default="mdx"),
        sa.Column("difficulty", sa.String(20), nullable=False),
        sa.Column("estimated_minutes", sa.Integer()),
        sa.Column("tags", postgresql.JSONB(), server_default="[]"),
        sa.Column("prerequisites", postgresql.JSONB(), server_default="[]"),
        sa.Column("cover_image_url", sa.String(500)),
        sa.Column("author_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="SET NULL")),
        sa.Column("is_published", sa.Boolean(), server_default=sa.text("false")),
        sa.Column("is_free", sa.Boolean(), server_default=sa.text("true")),
        sa.Column("has_quiz", sa.Boolean(), server_default=sa.text("false")),
        sa.Column("has_sandbox", sa.Boolean(), server_default=sa.text("false")),
        sa.Column("has_interactive_diagram", sa.Boolean(), server_default=sa.text("false")),
        sa.Column("xp_reward", sa.Integer(), server_default=sa.text("10")),
        sa.Column("sort_order", sa.Integer(), server_default=sa.text("0")),
        sa.Column("view_count", sa.Integer(), server_default=sa.text("0")),
        sa.Column("like_count", sa.Integer(), server_default=sa.text("0")),
        sa.Column("completion_count", sa.Integer(), server_default=sa.text("0")),
        sa.Column("version", sa.Integer(), server_default=sa.text("1")),
        sa.Column("published_at", sa.DateTime(timezone=True)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.UniqueConstraint("category_id", "slug"),
    )

    # Lesson Sections
    op.create_table(
        "lesson_sections",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("lesson_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False),
        sa.Column("title", sa.String(200), nullable=False),
        sa.Column("content_mdx", sa.Text(), nullable=False),
        sa.Column("section_type", sa.String(30), server_default="text"),
        sa.Column("sort_order", sa.Integer(), nullable=False),
        sa.Column("is_checkpoint", sa.Boolean(), server_default=sa.text("false")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Quizzes
    op.create_table(
        "quizzes",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("lesson_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False),
        sa.Column("title", sa.String(200)),
        sa.Column("passing_score_pct", sa.Integer(), server_default=sa.text("70")),
        sa.Column("max_attempts", sa.Integer()),
        sa.Column("shuffle_questions", sa.Boolean(), server_default=sa.text("true")),
        sa.Column("time_limit_minutes", sa.Integer()),
        sa.Column("xp_reward", sa.Integer(), server_default=sa.text("20")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Quiz Questions
    op.create_table(
        "quiz_questions",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("quiz_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("quizzes.id", ondelete="CASCADE"), nullable=False),
        sa.Column("question_type", sa.String(30), nullable=False),
        sa.Column("question_text", sa.Text(), nullable=False),
        sa.Column("question_image_url", sa.String(500)),
        sa.Column("options", postgresql.JSONB()),
        sa.Column("correct_answer", postgresql.JSONB(), nullable=False),
        sa.Column("explanation", sa.Text()),
        sa.Column("explanation_image_url", sa.String(500)),
        sa.Column("difficulty", sa.String(20), server_default="beginner"),
        sa.Column("points", sa.Integer(), server_default=sa.text("1")),
        sa.Column("hint", sa.Text()),
        sa.Column("sort_order", sa.Integer(), server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Code Sandboxes
    op.create_table(
        "code_sandboxes",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("lesson_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lessons.id", ondelete="SET NULL")),
        sa.Column("title", sa.String(200), nullable=False),
        sa.Column("description", sa.Text()),
        sa.Column("language", sa.String(30), nullable=False),
        sa.Column("starter_code", sa.Text(), nullable=False),
        sa.Column("solution_code", sa.Text()),
        sa.Column("test_cases", postgresql.JSONB(), server_default="[]"),
        sa.Column("instructions", sa.Text(), nullable=False),
        sa.Column("hints", postgresql.JSONB(), server_default="[]"),
        sa.Column("difficulty", sa.String(20), server_default="beginner"),
        sa.Column("xp_reward", sa.Integer(), server_default=sa.text("15")),
        sa.Column("sort_order", sa.Integer(), server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Interactive Diagrams
    op.create_table(
        "interactive_diagrams",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("lesson_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lessons.id", ondelete="SET NULL")),
        sa.Column("title", sa.String(200), nullable=False),
        sa.Column("diagram_type", sa.String(50), nullable=False),
        sa.Column("config", postgresql.JSONB(), nullable=False),
        sa.Column("description", sa.Text()),
        sa.Column("sort_order", sa.Integer(), server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Learning Paths
    op.create_table(
        "learning_paths",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("slug", sa.String(100), unique=True, nullable=False, index=True),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("description", sa.Text()),
        sa.Column("difficulty", sa.String(20), nullable=False),
        sa.Column("estimated_hours", sa.Numeric(5, 1)),
        sa.Column("cover_image_url", sa.String(500)),
        sa.Column("icon", sa.String(50)),
        sa.Column("is_published", sa.Boolean(), server_default=sa.text("false")),
        sa.Column("sort_order", sa.Integer(), server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Learning Path Items
    op.create_table(
        "learning_path_items",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("path_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("learning_paths.id", ondelete="CASCADE"), nullable=False),
        sa.Column("lesson_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False),
        sa.Column("sort_order", sa.Integer(), nullable=False),
        sa.Column("is_required", sa.Boolean(), server_default=sa.text("true")),
        sa.UniqueConstraint("path_id", "lesson_id"),
    )

    # User Lesson Progress
    op.create_table(
        "user_lesson_progress",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("lesson_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False),
        sa.Column("status", sa.String(20), server_default="not_started"),
        sa.Column("progress_pct", sa.Integer(), server_default=sa.text("0")),
        sa.Column("last_section_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lesson_sections.id", ondelete="SET NULL")),
        sa.Column("time_spent_seconds", sa.Integer(), server_default=sa.text("0")),
        sa.Column("started_at", sa.DateTime(timezone=True)),
        sa.Column("completed_at", sa.DateTime(timezone=True)),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.UniqueConstraint("user_id", "lesson_id"),
    )

    # User Quiz Attempts
    op.create_table(
        "user_quiz_attempts",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("quiz_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("quizzes.id", ondelete="CASCADE"), nullable=False),
        sa.Column("score_pct", sa.Integer(), nullable=False),
        sa.Column("correct_count", sa.Integer(), nullable=False),
        sa.Column("total_count", sa.Integer(), nullable=False),
        sa.Column("answers", postgresql.JSONB(), nullable=False),
        sa.Column("passed", sa.Boolean(), nullable=False),
        sa.Column("time_taken_seconds", sa.Integer()),
        sa.Column("xp_earned", sa.Integer(), server_default=sa.text("0")),
        sa.Column("attempt_number", sa.Integer(), server_default=sa.text("1")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # User Sandbox Submissions
    op.create_table(
        "user_sandbox_submissions",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("sandbox_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("code_sandboxes.id", ondelete="CASCADE"), nullable=False),
        sa.Column("submitted_code", sa.Text(), nullable=False),
        sa.Column("is_correct", sa.Boolean()),
        sa.Column("test_results", postgresql.JSONB()),
        sa.Column("attempt_number", sa.Integer(), server_default=sa.text("1")),
        sa.Column("xp_earned", sa.Integer(), server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # User Path Progress
    op.create_table(
        "user_path_progress",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("path_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("learning_paths.id", ondelete="CASCADE"), nullable=False),
        sa.Column("status", sa.String(20), server_default="in_progress"),
        sa.Column("lessons_completed", sa.Integer(), server_default=sa.text("0")),
        sa.Column("lessons_total", sa.Integer(), nullable=False),
        sa.Column("progress_pct", sa.Integer(), server_default=sa.text("0")),
        sa.Column("started_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("completed_at", sa.DateTime(timezone=True)),
        sa.UniqueConstraint("user_id", "path_id"),
    )

    # Bookmarks
    op.create_table(
        "bookmarks",
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("lesson_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lessons.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Comments
    op.create_table(
        "comments",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("lesson_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("parent_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("comments.id", ondelete="CASCADE")),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("is_pinned", sa.Boolean(), server_default=sa.text("false")),
        sa.Column("is_resolved", sa.Boolean(), server_default=sa.text("false")),
        sa.Column("like_count", sa.Integer(), server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Achievements
    op.create_table(
        "achievements",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("slug", sa.String(100), unique=True, nullable=False),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("description", sa.Text()),
        sa.Column("icon", sa.String(100)),
        sa.Column("xp_reward", sa.Integer(), server_default=sa.text("50")),
        sa.Column("criteria", postgresql.JSONB(), nullable=False),
        sa.Column("rarity", sa.String(20), server_default="common"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # User Achievements
    op.create_table(
        "user_achievements",
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("achievement_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("achievements.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("earned_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    # Glossary Terms
    op.create_table(
        "glossary_terms",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("term", sa.String(100), unique=True, nullable=False, index=True),
        sa.Column("definition", sa.Text(), nullable=False),
        sa.Column("related_lesson_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("lessons.id", ondelete="SET NULL")),
        sa.Column("category", sa.String(100)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("glossary_terms")
    op.drop_table("user_achievements")
    op.drop_table("achievements")
    op.drop_table("comments")
    op.drop_table("bookmarks")
    op.drop_table("user_path_progress")
    op.drop_table("user_sandbox_submissions")
    op.drop_table("user_quiz_attempts")
    op.drop_table("user_lesson_progress")
    op.drop_table("learning_path_items")
    op.drop_table("learning_paths")
    op.drop_table("interactive_diagrams")
    op.drop_table("code_sandboxes")
    op.drop_table("quiz_questions")
    op.drop_table("quizzes")
    op.drop_table("lesson_sections")
    op.drop_table("lessons")
    op.drop_table("subcategories")
    op.drop_table("categories")
    op.drop_table("users")
