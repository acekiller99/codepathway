import uuid as uuid_mod
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select, func, cast, String as SAString
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database import get_db
from app.models.content import Category, Lesson
from app.schemas.content import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse,
    CategoryListResponse,
    LessonCreate,
    LessonUpdate,
    LessonResponse,
    LessonListItem,
)
from app.auth.dependencies import get_current_user, get_current_user_optional, require_role
from app.models.user import User

router = APIRouter(tags=["content"])


# --- Categories ---

@router.get("/categories", response_model=list[CategoryListResponse])
async def list_categories(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Category)
        .where(Category.is_published.is_(True))
        .order_by(Category.sort_order)
    )
    return result.scalars().all()


@router.get("/categories/{slug}", response_model=CategoryResponse)
async def get_category(slug: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Category).where(Category.slug == slug))
    category = result.scalar_one_or_none()
    if category is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return category


@router.get("/categories/{slug}/lessons", response_model=list[LessonListItem])
async def get_category_lessons(
    slug: str,
    difficulty: str | None = None,
    db: AsyncSession = Depends(get_db),
):
    # Get category
    cat_result = await db.execute(select(Category).where(Category.slug == slug))
    category = cat_result.scalar_one_or_none()
    if category is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    query = (
        select(Lesson)
        .where(Lesson.category_id == category.id, Lesson.is_published.is_(True))
        .order_by(Lesson.sort_order)
    )
    if difficulty:
        query = query.where(Lesson.difficulty == difficulty)

    result = await db.execute(query)
    return result.scalars().all()


# --- Lessons ---

@router.get("/lessons", response_model=list[LessonListItem])
async def list_lessons(
    category: str | None = None,
    difficulty: str | None = None,
    tag: str | None = None,
    limit: int = Query(default=50, le=100),
    offset: int = Query(default=0, ge=0),
    db: AsyncSession = Depends(get_db),
):
    query = select(Lesson).where(Lesson.is_published.is_(True)).order_by(Lesson.sort_order)

    if category:
        cat_result = await db.execute(select(Category.id).where(Category.slug == category))
        cat_id = cat_result.scalar_one_or_none()
        if cat_id:
            query = query.where(Lesson.category_id == cat_id)

    if difficulty:
        query = query.where(Lesson.difficulty == difficulty)

    if tag:
        query = query.where(cast(Lesson.tags, SAString).contains(f'"{tag}"'))

    query = query.limit(limit).offset(offset)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/lessons/{slug}", response_model=LessonResponse)
async def get_lesson(slug: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Lesson).where(Lesson.slug == slug))
    lesson = result.scalar_one_or_none()
    if lesson is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")

    # Increment view count
    lesson.view_count += 1
    await db.commit()
    await db.refresh(lesson)
    return lesson


# --- Admin: Categories ---

@router.post("/admin/categories", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(
    data: CategoryCreate,
    user: User = Depends(require_role(["admin", "author"])),
    db: AsyncSession = Depends(get_db),
):
    # Check slug uniqueness
    result = await db.execute(select(Category).where(Category.slug == data.slug))
    if result.scalar_one_or_none() is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Category slug already exists")

    category = Category(**data.model_dump())
    db.add(category)
    await db.commit()
    await db.refresh(category)
    return category


@router.put("/admin/categories/{category_id}", response_model=CategoryResponse)
async def update_category(
    category_id: str,
    data: CategoryUpdate,
    user: User = Depends(require_role(["admin", "author"])),
    db: AsyncSession = Depends(get_db),
):
    cat_uuid = uuid_mod.UUID(category_id)
    result = await db.execute(select(Category).where(Category.id == cat_uuid))
    category = result.scalar_one_or_none()
    if category is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(category, key, value)

    await db.commit()
    await db.refresh(category)
    return category


# --- Admin: Lessons ---

@router.post("/admin/lessons", response_model=LessonResponse, status_code=status.HTTP_201_CREATED)
async def create_lesson(
    data: LessonCreate,
    user: User = Depends(require_role(["admin", "author"])),
    db: AsyncSession = Depends(get_db),
):
    # Verify category exists
    cat_result = await db.execute(select(Category).where(Category.id == data.category_id))
    if cat_result.scalar_one_or_none() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    lesson = Lesson(**data.model_dump(), author_id=user.id)
    db.add(lesson)

    # Update category lesson count
    await db.execute(
        select(Category).where(Category.id == data.category_id)
    )

    await db.commit()
    await db.refresh(lesson)

    # Update lesson count
    count_result = await db.execute(
        select(func.count()).where(Lesson.category_id == data.category_id)
    )
    lesson_count = count_result.scalar()
    cat = await db.get(Category, data.category_id)
    if cat:
        cat.lesson_count = lesson_count
        await db.commit()

    return lesson


@router.put("/admin/lessons/{lesson_id}", response_model=LessonResponse)
async def update_lesson(
    lesson_id: str,
    data: LessonUpdate,
    user: User = Depends(require_role(["admin", "author"])),
    db: AsyncSession = Depends(get_db),
):
    les_uuid = uuid_mod.UUID(lesson_id)
    result = await db.execute(select(Lesson).where(Lesson.id == les_uuid))
    lesson = result.scalar_one_or_none()
    if lesson is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(lesson, key, value)

    await db.commit()
    await db.refresh(lesson)
    return lesson


@router.put("/admin/lessons/{lesson_id}/publish", response_model=LessonResponse)
async def publish_lesson(
    lesson_id: str,
    user: User = Depends(require_role(["admin"])),
    db: AsyncSession = Depends(get_db),
):
    from datetime import datetime, timezone

    les_uuid = uuid_mod.UUID(lesson_id)
    result = await db.execute(select(Lesson).where(Lesson.id == les_uuid))
    lesson = result.scalar_one_or_none()
    if lesson is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")

    lesson.is_published = not lesson.is_published
    if lesson.is_published:
        lesson.published_at = datetime.now(timezone.utc)
    else:
        lesson.published_at = None

    await db.commit()
    await db.refresh(lesson)
    return lesson
