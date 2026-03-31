"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { api, Lesson } from "@/lib/api";
import { useAuth } from "@/lib/auth-context";
import { MdxRenderer } from "@/components/mdx/mdx-renderer";
import {
  ArrowLeft,
  Clock,
  Eye,
  Heart,
  BookOpen,
  Loader2,
  CheckCircle,
  Zap,
} from "lucide-react";

export default function LessonPage() {
  const params = useParams();
  const slug = params.slug as string;
  const { user, token } = useAuth();
  const [lesson, setLesson] = useState<Lesson | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [completed, setCompleted] = useState(false);
  const [completing, setCompleting] = useState(false);

  useEffect(() => {
    api.lessons
      .get(slug)
      .then(setLesson)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, [slug]);

  useEffect(() => {
    if (lesson && token) {
      api.progress.startLesson(lesson.id, token).catch(() => {});
    }
  }, [lesson, token]);

  const handleComplete = async () => {
    if (!lesson || !token) return;
    setCompleting(true);
    try {
      const res = await api.progress.completeLesson(lesson.id, token);
      setCompleted(true);
    } catch {
      // ignore
    } finally {
      setCompleting(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-[50vh] flex items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-brand-500" />
      </div>
    );
  }

  if (error || !lesson) {
    return (
      <div className="container mx-auto px-4 py-16 text-center">
        <p className="text-destructive">{error || "Lesson not found"}</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen">
      {/* Top bar */}
      <div className="border-b border-border bg-background/95 backdrop-blur">
        <div className="container mx-auto px-4 py-3 flex items-center justify-between">
          <Link
            href="/explore"
            className="flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground"
          >
            <ArrowLeft className="h-4 w-4" />
            Back
          </Link>
          <div className="flex items-center gap-4 text-sm text-muted-foreground">
            {lesson.estimated_minutes && (
              <span className="flex items-center gap-1">
                <Clock className="h-4 w-4" />
                {lesson.estimated_minutes} min
              </span>
            )}
            <span className="flex items-center gap-1">
              <Eye className="h-4 w-4" />
              {lesson.view_count}
            </span>
            <span className="capitalize rounded-full bg-secondary px-2 py-0.5">
              {lesson.difficulty}
            </span>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8 flex gap-8">
        {/* Sidebar - table of contents */}
        <aside className="hidden lg:block w-56 shrink-0">
          <div className="sticky top-20">
            <h3 className="text-sm font-semibold text-muted-foreground mb-3 uppercase tracking-wide">
              In This Lesson
            </h3>
            <div className="space-y-1 text-sm">
              {lesson.has_quiz && (
                <div className="flex items-center gap-1 text-muted-foreground">
                  <BookOpen className="h-3 w-3" /> Quiz included
                </div>
              )}
              {lesson.has_sandbox && (
                <div className="flex items-center gap-1 text-muted-foreground">
                  <Zap className="h-3 w-3" /> Code sandbox
                </div>
              )}
            </div>

            {/* Tags */}
            {lesson.tags.length > 0 && (
              <div className="mt-6">
                <h3 className="text-sm font-semibold text-muted-foreground mb-2 uppercase tracking-wide">
                  Tags
                </h3>
                <div className="flex flex-wrap gap-1">
                  {lesson.tags.map((tag) => (
                    <span
                      key={tag}
                      className="rounded-full bg-secondary px-2 py-0.5 text-xs text-muted-foreground"
                    >
                      {tag}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        </aside>

        {/* Main content */}
        <article className="flex-1 max-w-3xl">
          <h1 className="text-4xl font-bold mb-2">{lesson.title}</h1>
          {lesson.subtitle && (
            <p className="text-lg text-muted-foreground mb-8">{lesson.subtitle}</p>
          )}

          <div className="prose max-w-none">
            <MdxRenderer content={lesson.content_mdx} />
          </div>

          {/* Complete button */}
          {user && (
            <div className="mt-12 pt-8 border-t border-border text-center">
              {completed ? (
                <div className="flex items-center justify-center gap-2 text-green-600">
                  <CheckCircle className="h-6 w-6" />
                  <span className="font-semibold">Lesson completed! +{lesson.xp_reward} XP</span>
                </div>
              ) : (
                <button
                  onClick={handleComplete}
                  disabled={completing}
                  className="inline-flex items-center gap-2 rounded-lg bg-brand-500 px-6 py-3 text-white font-semibold hover:bg-brand-600 disabled:opacity-50 transition-colors"
                >
                  {completing && <Loader2 className="h-4 w-4 animate-spin" />}
                  <CheckCircle className="h-5 w-5" />
                  Mark as Complete
                </button>
              )}
            </div>
          )}
        </article>
      </div>
    </div>
  );
}
