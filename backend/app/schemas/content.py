import uuid
from datetime import datetime
from pydantic import BaseModel, Field


# --- Category ---
class CategoryBase(BaseModel):
    name: str = Field(max_length=200)
    slug: str = Field(max_length=100)
    description: str | None = None
    icon: str | None = Field(None, max_length=50)
    color: str | None = Field(None, max_length=7)
    difficulty_level: str = "beginner"
    estimated_total_hours: float | None = None
    sort_order: int = 0
    is_published: bool = False


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    name: str | None = Field(None, max_length=200)
    description: str | None = None
    icon: str | None = None
    color: str | None = None
    difficulty_level: str | None = None
    estimated_total_hours: float | None = None
    sort_order: int | None = None
    is_published: bool | None = None


class CategoryResponse(CategoryBase):
    id: uuid.UUID
    lesson_count: int
    cover_image_url: str | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class CategoryListResponse(BaseModel):
    id: uuid.UUID
    slug: str
    name: str
    description: str | None = None
    icon: str | None = None
    color: str | None = None
    difficulty_level: str
    lesson_count: int

    model_config = {"from_attributes": True}


# --- Lesson ---
class LessonBase(BaseModel):
    title: str = Field(max_length=300)
    slug: str = Field(max_length=150)
    subtitle: str | None = None
    content_mdx: str
    content_format: str = "mdx"
    difficulty: str
    estimated_minutes: int | None = None
    tags: list[str] = []
    prerequisites: list[str] = []
    is_published: bool = False
    has_quiz: bool = False
    has_sandbox: bool = False
    has_interactive_diagram: bool = False
    xp_reward: int = 10
    sort_order: int = 0


class LessonCreate(LessonBase):
    category_id: uuid.UUID
    subcategory_id: uuid.UUID | None = None


class LessonUpdate(BaseModel):
    title: str | None = Field(None, max_length=300)
    subtitle: str | None = None
    content_mdx: str | None = None
    difficulty: str | None = None
    estimated_minutes: int | None = None
    tags: list[str] | None = None
    is_published: bool | None = None
    sort_order: int | None = None


class LessonResponse(BaseModel):
    id: uuid.UUID
    category_id: uuid.UUID
    slug: str
    title: str
    subtitle: str | None = None
    content_mdx: str
    content_format: str
    difficulty: str
    estimated_minutes: int | None = None
    tags: list
    has_quiz: bool
    has_sandbox: bool
    has_interactive_diagram: bool
    xp_reward: int
    sort_order: int
    view_count: int
    like_count: int
    completion_count: int
    is_published: bool
    published_at: datetime | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class LessonListItem(BaseModel):
    id: uuid.UUID
    slug: str
    title: str
    subtitle: str | None = None
    difficulty: str
    estimated_minutes: int | None = None
    tags: list
    has_quiz: bool
    has_sandbox: bool
    has_interactive_diagram: bool
    sort_order: int
    view_count: int
    like_count: int
    completion_count: int

    model_config = {"from_attributes": True}
