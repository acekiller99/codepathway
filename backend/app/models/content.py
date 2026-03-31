import uuid
from datetime import datetime
from sqlalchemy import String, Text, Boolean, Integer, ForeignKey, DateTime, Numeric, UniqueConstraint, Uuid, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.database import Base


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    icon: Mapped[str | None] = mapped_column(String(50))
    color: Mapped[str | None] = mapped_column(String(7))
    cover_image_url: Mapped[str | None] = mapped_column(String(500))
    difficulty_level: Mapped[str] = mapped_column(String(20), default="beginner")
    estimated_total_hours: Mapped[float | None] = mapped_column(Numeric(5, 1))
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)
    lesson_count: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    subcategories: Mapped[list["Subcategory"]] = relationship(back_populates="category", cascade="all, delete-orphan")
    lessons: Mapped[list["Lesson"]] = relationship(back_populates="category", cascade="all, delete-orphan")


class Subcategory(Base):
    __tablename__ = "subcategories"
    __table_args__ = (UniqueConstraint("category_id", "slug"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    category_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("categories.id", ondelete="CASCADE"))
    slug: Mapped[str] = mapped_column(String(100), nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    # Relationships
    category: Mapped["Category"] = relationship(back_populates="subcategories")
    lessons: Mapped[list["Lesson"]] = relationship(back_populates="subcategory")


class Lesson(Base):
    __tablename__ = "lessons"
    __table_args__ = (UniqueConstraint("category_id", "slug"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    category_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("categories.id", ondelete="CASCADE"))
    subcategory_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, ForeignKey("subcategories.id", ondelete="SET NULL"))
    slug: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    subtitle: Mapped[str | None] = mapped_column(Text)
    content_mdx: Mapped[str] = mapped_column(Text, nullable=False)
    content_format: Mapped[str] = mapped_column(String(10), default="mdx")
    difficulty: Mapped[str] = mapped_column(String(20), nullable=False)
    estimated_minutes: Mapped[int | None] = mapped_column(Integer)
    tags: Mapped[dict] = mapped_column(JSON, default=list)
    prerequisites: Mapped[dict] = mapped_column(JSON, default=list)
    cover_image_url: Mapped[str | None] = mapped_column(String(500))
    author_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, ForeignKey("users.id", ondelete="SET NULL"))
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)
    is_free: Mapped[bool] = mapped_column(Boolean, default=True)
    has_quiz: Mapped[bool] = mapped_column(Boolean, default=False)
    has_sandbox: Mapped[bool] = mapped_column(Boolean, default=False)
    has_interactive_diagram: Mapped[bool] = mapped_column(Boolean, default=False)
    xp_reward: Mapped[int] = mapped_column(Integer, default=10)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    view_count: Mapped[int] = mapped_column(Integer, default=0)
    like_count: Mapped[int] = mapped_column(Integer, default=0)
    completion_count: Mapped[int] = mapped_column(Integer, default=0)
    version: Mapped[int] = mapped_column(Integer, default=1)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    category: Mapped["Category"] = relationship(back_populates="lessons")
    subcategory: Mapped["Subcategory | None"] = relationship(back_populates="lessons")
    author: Mapped["User | None"] = relationship("User")
    sections: Mapped[list["LessonSection"]] = relationship(back_populates="lesson", cascade="all, delete-orphan")
    quizzes: Mapped[list["Quiz"]] = relationship(back_populates="lesson", cascade="all, delete-orphan")
    sandboxes: Mapped[list["CodeSandbox"]] = relationship(back_populates="lesson", cascade="all, delete-orphan")
    diagrams: Mapped[list["InteractiveDiagram"]] = relationship(back_populates="lesson", cascade="all, delete-orphan")
    bookmarks: Mapped[list["Bookmark"]] = relationship(back_populates="lesson", cascade="all, delete-orphan")
    comments: Mapped[list["Comment"]] = relationship(back_populates="lesson", cascade="all, delete-orphan")


class LessonSection(Base):
    __tablename__ = "lesson_sections"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    lesson_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("lessons.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content_mdx: Mapped[str] = mapped_column(Text, nullable=False)
    section_type: Mapped[str] = mapped_column(String(30), default="text")
    sort_order: Mapped[int] = mapped_column(Integer, nullable=False)
    is_checkpoint: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    lesson: Mapped["Lesson"] = relationship(back_populates="sections")


# Import these so relationship strings can resolve
from app.models.user import User  # noqa: E402, F811
from app.models.quiz import Quiz  # noqa: E402
from app.models.sandbox import CodeSandbox  # noqa: E402
from app.models.interactive import InteractiveDiagram  # noqa: E402
from app.models.social import Bookmark, Comment  # noqa: E402
