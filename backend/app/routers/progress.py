import uuid as uuid_mod
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.models.content import Lesson
from app.models.progress import UserLessonProgress
from app.auth.dependencies import get_current_user
from app.config import get_settings

router = APIRouter(prefix="/progress", tags=["progress"])
settings = get_settings()


@router.post("/lesson/{lesson_id}/start")
async def start_lesson(
    lesson_id: str,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    # Check if lesson exists
    les_uuid = uuid_mod.UUID(lesson_id)
    lesson = await db.get(Lesson, les_uuid)
    if lesson is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")

    # Check existing progress
    result = await db.execute(
        select(UserLessonProgress).where(
            UserLessonProgress.user_id == user.id,
            UserLessonProgress.lesson_id == les_uuid,
        )
    )
    progress = result.scalar_one_or_none()

    if progress is None:
        progress = UserLessonProgress(
            user_id=user.id,
            lesson_id=lesson.id,
            status="in_progress",
            started_at=datetime.now(timezone.utc),
        )
        db.add(progress)
        await db.commit()

    return {"status": "started", "progress_pct": progress.progress_pct}


@router.post("/lesson/{lesson_id}/complete")
async def complete_lesson(
    lesson_id: str,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    les_uuid = uuid_mod.UUID(lesson_id)
    lesson = await db.get(Lesson, les_uuid)
    if lesson is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")

    result = await db.execute(
        select(UserLessonProgress).where(
            UserLessonProgress.user_id == user.id,
            UserLessonProgress.lesson_id == les_uuid,
        )
    )
    progress = result.scalar_one_or_none()

    if progress is None:
        progress = UserLessonProgress(
            user_id=user.id,
            lesson_id=lesson.id,
            status="completed",
            progress_pct=100,
            started_at=datetime.now(timezone.utc),
            completed_at=datetime.now(timezone.utc),
        )
        db.add(progress)
    elif progress.status != "completed":
        progress.status = "completed"
        progress.progress_pct = 100
        progress.completed_at = datetime.now(timezone.utc)
    else:
        return {"status": "already_completed", "xp_earned": 0}

    # Award XP
    xp_earned = lesson.xp_reward
    user.xp_points += xp_earned

    # Update streak
    today = datetime.now(timezone.utc).date()
    if user.last_activity_date != today:
        if user.last_activity_date and (today - user.last_activity_date).days == 1:
            user.current_streak_days += 1
        elif user.last_activity_date and (today - user.last_activity_date).days > 1:
            user.current_streak_days = 1
        else:
            user.current_streak_days = 1

        if user.current_streak_days > user.longest_streak_days:
            user.longest_streak_days = user.current_streak_days

        user.last_activity_date = today

        # Daily bonus
        xp_earned += settings.xp_daily_bonus

    # Update lesson completion count
    lesson.completion_count += 1

    user.xp_points += settings.xp_daily_bonus if user.last_activity_date == today else 0
    await db.commit()

    return {"status": "completed", "xp_earned": xp_earned, "total_xp": user.xp_points}


@router.get("/lessons")
async def get_lesson_progress(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(UserLessonProgress).where(UserLessonProgress.user_id == user.id)
    )
    progress_list = result.scalars().all()

    return [
        {
            "lesson_id": str(p.lesson_id),
            "status": p.status,
            "progress_pct": p.progress_pct,
            "time_spent_seconds": p.time_spent_seconds,
            "started_at": p.started_at,
            "completed_at": p.completed_at,
        }
        for p in progress_list
    ]


@router.get("/stats")
async def get_stats(user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    from sqlalchemy import func

    completed_count = await db.execute(
        select(func.count()).where(
            UserLessonProgress.user_id == user.id,
            UserLessonProgress.status == "completed",
        )
    )
    total_time = await db.execute(
        select(func.sum(UserLessonProgress.time_spent_seconds)).where(
            UserLessonProgress.user_id == user.id,
        )
    )

    return {
        "xp_points": user.xp_points,
        "current_streak": user.current_streak_days,
        "longest_streak": user.longest_streak_days,
        "lessons_completed": completed_count.scalar() or 0,
        "total_time_seconds": total_time.scalar() or 0,
    }
