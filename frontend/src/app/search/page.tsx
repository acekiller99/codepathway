"use client";

import { useState } from "react";
import Link from "next/link";
import { api, LessonListItem } from "@/lib/api";
import { Search as SearchIcon, Loader2, Clock, Eye } from "lucide-react";

export default function SearchPage() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<LessonListItem[]>([]);
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    setSearched(true);
    try {
      const res = await api.lessons.list({ tag: query.trim(), limit: 50 });
      setResults(res);
    } catch {
      setResults([]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container mx-auto px-4 py-12">
      <h1 className="text-3xl font-bold mb-6">Search Lessons</h1>

      <form onSubmit={handleSearch} className="flex gap-2 max-w-xl mb-8">
        <div className="relative flex-1">
          <SearchIcon className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search by tag (e.g. http, dns, api)..."
            className="w-full rounded-md border border-border bg-background pl-10 pr-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500"
          />
        </div>
        <button
          type="submit"
          disabled={loading}
          className="rounded-md bg-brand-500 px-6 py-2.5 text-sm font-medium text-white hover:bg-brand-600 disabled:opacity-50 transition-colors"
        >
          {loading ? <Loader2 className="h-4 w-4 animate-spin" /> : "Search"}
        </button>
      </form>

      {loading && (
        <div className="flex items-center justify-center py-12">
          <Loader2 className="h-8 w-8 animate-spin text-brand-500" />
        </div>
      )}

      {!loading && searched && results.length === 0 && (
        <p className="text-muted-foreground text-center py-12">
          No lessons found matching &quot;{query}&quot;.
        </p>
      )}

      {!loading && results.length > 0 && (
        <div className="space-y-3">
          <p className="text-sm text-muted-foreground mb-4">
            {results.length} result{results.length !== 1 ? "s" : ""} found
          </p>
          {results.map((lesson) => (
            <Link
              key={lesson.id}
              href={`/lesson/${lesson.slug}`}
              className="block rounded-xl border border-border p-4 hover:shadow-md hover:border-brand-300 transition-all"
            >
              <h3 className="font-semibold hover:text-brand-500">{lesson.title}</h3>
              {lesson.subtitle && (
                <p className="text-sm text-muted-foreground mt-0.5">{lesson.subtitle}</p>
              )}
              <div className="flex gap-3 mt-2 text-xs text-muted-foreground">
                <span className="capitalize">{lesson.difficulty}</span>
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
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
