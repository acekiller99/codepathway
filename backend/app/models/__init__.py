# Import all models so Alembic and SQLAlchemy see them
from app.models.user import User
from app.models.content import Category, Subcategory, Lesson, LessonSection
from app.models.quiz import Quiz, QuizQuestion
from app.models.sandbox import CodeSandbox
from app.models.interactive import InteractiveDiagram
from app.models.learning_path import LearningPath, LearningPathItem
from app.models.progress import (
    UserLessonProgress,
    UserQuizAttempt,
    UserSandboxSubmission,
    UserPathProgress,
)
from app.models.social import (
    Bookmark,
    Comment,
    Achievement,
    UserAchievement,
    GlossaryTerm,
)

__all__ = [
    "User",
    "Category",
    "Subcategory",
    "Lesson",
    "LessonSection",
    "Quiz",
    "QuizQuestion",
    "CodeSandbox",
    "InteractiveDiagram",
    "LearningPath",
    "LearningPathItem",
    "UserLessonProgress",
    "UserQuizAttempt",
    "UserSandboxSubmission",
    "UserPathProgress",
    "Bookmark",
    "Comment",
    "Achievement",
    "UserAchievement",
    "GlossaryTerm",
]
