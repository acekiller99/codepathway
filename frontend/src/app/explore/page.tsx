"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { api, CategoryListItem } from "@/lib/api";
import {
  Globe,
  Server,
  Code,
  Network,
  Database,
  Terminal,
  Boxes,
  Shield,
  Cloud,
  Monitor,
  Layout,
  Loader2,
} from "lucide-react";

const ICON_MAP: Record<string, React.ElementType> = {
  globe: Globe,
  server: Server,
  code: Code,
  network: Network,
  database: Database,
  terminal: Terminal,
  boxes: Boxes,
  shield: Shield,
  cloud: Cloud,
  monitor: Monitor,
  layout: Layout,
};

function getCategoryIcon(icon: string | null) {
  if (!icon) return Code;
  return ICON_MAP[icon] || Code;
}

export default function ExplorePage() {
  const [categories, setCategories] = useState<CategoryListItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    api.categories
      .list()
      .then(setCategories)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <div className="min-h-[50vh] flex items-center justify-center">
        <Loader2 className="h-8 w-8 animate-spin text-brand-500" />
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mx-auto px-4 py-16 text-center">
        <p className="text-destructive mb-4">{error}</p>
        <p className="text-muted-foreground text-sm">
          Make sure the backend is running on <code>localhost:8000</code>.
        </p>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-12">
      <div className="mb-10">
        <h1 className="text-3xl font-bold mb-2">Explore Topics</h1>
        <p className="text-muted-foreground">
          Choose a category to start learning. Every lesson includes interactive visuals, code samples, and practice exercises.
        </p>
      </div>

      {categories.length === 0 ? (
        <div className="text-center py-16 text-muted-foreground">
          <p className="text-lg mb-2">No categories published yet.</p>
          <p className="text-sm">
            Content will appear here once an admin publishes categories and lessons.
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {categories.map((cat) => {
            const Icon = getCategoryIcon(cat.icon);
            return (
              <Link
                key={cat.id}
                href={`/category/${cat.slug}`}
                className="group rounded-xl border border-border p-6 hover:shadow-lg hover:border-brand-300 transition-all"
              >
                <div className="flex items-center gap-3 mb-4">
                  <div
                    className="flex h-12 w-12 items-center justify-center rounded-xl"
                    style={{ backgroundColor: `${cat.color || "#3B82F6"}20` }}
                  >
                    <Icon
                      className="h-6 w-6"
                      style={{ color: cat.color || "#3B82F6" }}
                    />
                  </div>
                  <div>
                    <h2 className="font-semibold text-lg group-hover:text-brand-500 transition-colors">
                      {cat.name}
                    </h2>
                    <span className="text-xs text-muted-foreground capitalize">
                      {cat.difficulty_level} · {cat.lesson_count} lessons
                    </span>
                  </div>
                </div>
                {cat.description && (
                  <p className="text-sm text-muted-foreground line-clamp-2">
                    {cat.description}
                  </p>
                )}
              </Link>
            );
          })}
        </div>
      )}
    </div>
  );
}
