"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { api, Category, LessonListItem } from "@/lib/api";
import { ArrowLeft, Clock, Eye, Heart, BookOpen, Loader2, CheckCircle, Code, HelpCircle } from "lucide-react";

const DIFFICULTY_COLORS: Record<string, string> = {
  beginner: "bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400",
  intermediate: "bg-yellow-100 text-yellow-700 dark:bg-yellow-900/30 dark:text-yellow-400",
  advanced: "bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400",
};

export default function CategoryPage() {
  const params = useParams();
  const slug = params.slug as string;
  const [category, setCategory] = useState<Category | null>(null);
  const [lessons, setLessons] = useState<LessonListItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [filter, setFilter] = useState<string | undefined>();

  useEffect(() => {
    async function load() {
      try {
        const [cat, lessonList] = await Promise.all([
          api.categories.get(slug),
          api.categories.getLessons(slug, filter),
        ]);
        setCategory(cat);
        setLessons(lessonList);
      } catch (err: unknown) {
        setError(err instanceof Error ? err.message : "Failed to load category");
      } finally {
        setLoading(false);
      }
    }
    load();
  }, [slug, filter]);

  if (loading) {
    return (
      <div className="min-h-[50vh] flex items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-brand-500" />
      </div>
    );
  }

  if (error || !category) {
    return (
      <div className="container mx-auto px-4 py-16 text-center">
        <p className="text-destructive">{error || "Category not found"}</p>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      {/* Breadcrumb */}
      <Link
        href="/explore"
        className="inline-flex items-center gap-1 text-sm text-muted-foreground hover:text-foreground mb-6"
      >
        <ArrowLeft className="h-4 w-4" />
        All Categories
      </Link>

      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold mb-2">{category.name}</h1>
        {category.description && (
          <p className="text-muted-foreground max-w-2xl">{category.description}</p>
        )}
        <div className="flex items-center gap-4 mt-4 text-sm text-muted-foreground">
          <span className="capitalize">{category.difficulty_level}</span>
          <span>{category.lesson_count} lessons</span>
          {category.estimated_total_hours && (
            <span>{category.estimated_total_hours} hours</span>
          )}
        </div>
      </div>

      {/* Filters */}
      <div className="flex gap-2 mb-6">
        {[undefined, "beginner", "intermediate", "advanced"].map((d) => (
          <button
            key={d ?? "all"}
            onClick={() => setFilter(d)}
            className={`rounded-full px-4 py-1.5 text-sm font-medium transition-colors ${
              filter === d
                ? "bg-brand-500 text-white"
                : "bg-secondary text-secondary-foreground hover:bg-accent"
            }`}
          >
            {d ? d.charAt(0).toUpperCase() + d.slice(1) : "All"}
          </button>
        ))}
      </div>

      {/* Lessons */}
      {lessons.length === 0 ? (
        <p className="text-center text-muted-foreground py-12">
          No lessons published in this category yet.
        </p>
      ) : (
        <div className="space-y-3">
          {lessons.map((lesson, index) => (
            <Link
              key={lesson.id}
              href={`/lesson/${lesson.slug}`}
              className="group flex items-start gap-4 rounded-xl border border-border p-5 hover:shadow-md hover:border-brand-300 transition-all"
            >
              <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-brand-50 text-brand-600 font-semibold text-sm dark:bg-brand-950">
                {index + 1}
              </div>
              <div className="flex-1 min-w-0">
                <h3 className="font-semibold group-hover:text-brand-500 transition-colors">
                  {lesson.title}
                </h3>
                {lesson.subtitle && (
                  <p className="text-sm text-muted-foreground mt-0.5 line-clamp-1">
                    {lesson.subtitle}
                  </p>
                )}
                <div className="flex items-center gap-3 mt-2 text-xs text-muted-foreground">
                  <span className={`rounded-full px-2 py-0.5 ${DIFFICULTY_COLORS[lesson.difficulty] || ""}`}>
                    {lesson.difficulty}
                  </span>
                  {lesson.estimated_minutes && (
                    <span className="flex items-center gap-1">
                      <Clock className="h-3 w-3" />
                      {lesson.estimated_minutes}m
                    </span>
                  )}
                  <span className="flex items-center gap-1">
                    <Eye className="h-3 w-3" />
                    {lesson.view_count}
                  </span>
                  {lesson.has_quiz && (
                    <span className="flex items-center gap-1">
                      <HelpCircle className="h-3 w-3" />
                      Quiz
                    </span>
                  )}
                  {lesson.has_sandbox && (
                    <span className="flex items-center gap-1">
                      <Code className="h-3 w-3" />
                      Sandbox
                    </span>
                  )}
                </div>
              </div>
              <BookOpen className="h-5 w-5 text-muted-foreground group-hover:text-brand-500 transition-colors shrink-0 mt-1" />
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
