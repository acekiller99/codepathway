import uuid
from datetime import datetime
from sqlalchemy import String, Text, Boolean, Integer, ForeignKey, DateTime, Uuid, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.database import Base


class CodeSandbox(Base):
    __tablename__ = "code_sandboxes"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    lesson_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, ForeignKey("lessons.id", ondelete="SET NULL"))
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    language: Mapped[str] = mapped_column(String(30), nullable=False)
    starter_code: Mapped[str] = mapped_column(Text, nullable=False)
    solution_code: Mapped[str | None] = mapped_column(Text)
    test_cases: Mapped[dict] = mapped_column(JSON, default=list)
    instructions: Mapped[str] = mapped_column(Text, nullable=False)
    hints: Mapped[dict] = mapped_column(JSON, default=list)
    difficulty: Mapped[str] = mapped_column(String(20), default="beginner")
    xp_reward: Mapped[int] = mapped_column(Integer, default=15)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    lesson: Mapped["Lesson | None"] = relationship(back_populates="sandboxes")


from app.models.content import Lesson  # noqa: E402, F811
