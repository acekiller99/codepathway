const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

interface FetchOptions extends RequestInit {
  token?: string;
}

export class ApiError extends Error {
  status: number;
  data: unknown;

  constructor(message: string, status: number, data?: unknown) {
    super(message);
    this.status = status;
    this.data = data;
  }
}

async function apiFetch<T>(endpoint: string, options: FetchOptions = {}): Promise<T> {
  const { token, headers: customHeaders, ...rest } = options;

  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...customHeaders as Record<string, string>,
  };

  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  const res = await fetch(`${API_URL}${endpoint}`, {
    headers,
    ...rest,
  });

  if (!res.ok) {
    const data = await res.json().catch(() => null);
    throw new ApiError(
      data?.detail || `API error: ${res.status}`,
      res.status,
      data
    );
  }

  if (res.status === 204) return null as T;
  return res.json();
}

// Auth
export const api = {
  auth: {
    register: (data: { email: string; password: string; display_name: string }) =>
      apiFetch<{ access_token: string; refresh_token: string }>("/auth/register", {
        method: "POST",
        body: JSON.stringify(data),
      }),
    login: (data: { email: string; password: string }) =>
      apiFetch<{ access_token: string; refresh_token: string }>("/auth/login", {
        method: "POST",
        body: JSON.stringify(data),
      }),
    refresh: (refresh_token: string) =>
      apiFetch<{ access_token: string; refresh_token: string }>("/auth/refresh", {
        method: "POST",
        body: JSON.stringify({ refresh_token }),
      }),
    me: (token: string) =>
      apiFetch<User>("/auth/me", { token }),
    updateMe: (token: string, data: Partial<UserUpdate>) =>
      apiFetch<User>("/auth/me", {
        method: "PUT",
        token,
        body: JSON.stringify(data),
      }),
  },

  categories: {
    list: () => apiFetch<CategoryListItem[]>("/categories"),
    get: (slug: string) => apiFetch<Category>(`/categories/${slug}`),
    getLessons: (slug: string, difficulty?: string) => {
      const params = difficulty ? `?difficulty=${difficulty}` : "";
      return apiFetch<LessonListItem[]>(`/categories/${slug}/lessons${params}`);
    },
  },

  lessons: {
    list: (params?: { category?: string; difficulty?: string; tag?: string; limit?: number; offset?: number }) => {
      const searchParams = new URLSearchParams();
      if (params?.category) searchParams.set("category", params.category);
      if (params?.difficulty) searchParams.set("difficulty", params.difficulty);
      if (params?.tag) searchParams.set("tag", params.tag);
      if (params?.limit) searchParams.set("limit", String(params.limit));
      if (params?.offset) searchParams.set("offset", String(params.offset));
      const qs = searchParams.toString();
      return apiFetch<LessonListItem[]>(`/lessons${qs ? `?${qs}` : ""}`);
    },
    get: (slug: string) => apiFetch<Lesson>(`/lessons/${slug}`),
  },

  progress: {
    startLesson: (lessonId: string, token: string) =>
      apiFetch<{ status: string; progress_pct: number }>(`/progress/lesson/${lessonId}/start`, {
        method: "POST",
        token,
      }),
    completeLesson: (lessonId: string, token: string) =>
      apiFetch<{ status: string; xp_earned: number; total_xp: number }>(`/progress/lesson/${lessonId}/complete`, {
        method: "POST",
        token,
      }),
    getLessons: (token: string) =>
      apiFetch<LessonProgress[]>("/progress/lessons", { token }),
    getStats: (token: string) =>
      apiFetch<UserStats>("/progress/stats", { token }),
  },

  admin: {
    createCategory: (token: string, data: CategoryCreate) =>
      apiFetch<Category>("/admin/categories", {
        method: "POST",
        token,
        body: JSON.stringify(data),
      }),
    updateCategory: (token: string, id: string, data: Partial<CategoryCreate>) =>
      apiFetch<Category>(`/admin/categories/${id}`, {
        method: "PUT",
        token,
        body: JSON.stringify(data),
      }),
    createLesson: (token: string, data: LessonCreate) =>
      apiFetch<Lesson>("/admin/lessons", {
        method: "POST",
        token,
        body: JSON.stringify(data),
      }),
    updateLesson: (token: string, id: string, data: Partial<LessonCreate>) =>
      apiFetch<Lesson>(`/admin/lessons/${id}`, {
        method: "PUT",
        token,
        body: JSON.stringify(data),
      }),
    publishLesson: (token: string, id: string) =>
      apiFetch<Lesson>(`/admin/lessons/${id}/publish`, {
        method: "PUT",
        token,
      }),
  },
};

// Types
export interface User {
  id: string;
  email: string;
  display_name: string;
  avatar_url: string | null;
  role: string;
  bio: string | null;
  xp_points: number;
  current_streak_days: number;
  longest_streak_days: number;
  created_at: string;
}

export interface UserUpdate {
  display_name?: string;
  bio?: string;
  avatar_url?: string;
  preferred_language?: string;
}

export interface CategoryListItem {
  id: string;
  slug: string;
  name: string;
  description: string | null;
  icon: string | null;
  color: string | null;
  difficulty_level: string;
  lesson_count: number;
}

export interface Category extends CategoryListItem {
  cover_image_url: string | null;
  estimated_total_hours: number | null;
  sort_order: number;
  is_published: boolean;
  created_at: string;
  updated_at: string;
}

export interface CategoryCreate {
  name: string;
  slug: string;
  description?: string;
  icon?: string;
  color?: string;
  difficulty_level?: string;
  estimated_total_hours?: number;
  sort_order?: number;
  is_published?: boolean;
}

export interface LessonListItem {
  id: string;
  slug: string;
  title: string;
  subtitle: string | null;
  difficulty: string;
  estimated_minutes: number | null;
  tags: string[];
  has_quiz: boolean;
  has_sandbox: boolean;
  has_interactive_diagram: boolean;
  sort_order: number;
  view_count: number;
  like_count: number;
  completion_count: number;
}

export interface Lesson extends LessonListItem {
  category_id: string;
  content_mdx: string;
  content_format: string;
  xp_reward: number;
  is_published: boolean;
  published_at: string | null;
  created_at: string;
  updated_at: string;
}

export interface LessonCreate {
  title: string;
  slug: string;
  subtitle?: string;
  content_mdx: string;
  content_format?: string;
  difficulty: string;
  estimated_minutes?: number;
  tags?: string[];
  prerequisites?: string[];
  is_published?: boolean;
  has_quiz?: boolean;
  has_sandbox?: boolean;
  has_interactive_diagram?: boolean;
  xp_reward?: number;
  sort_order?: number;
  category_id: string;
  subcategory_id?: string;
}

export interface LessonProgress {
  lesson_id: string;
  status: string;
  progress_pct: number;
  time_spent_seconds: number;
  started_at: string | null;
  completed_at: string | null;
}

export interface UserStats {
  xp_points: number;
  current_streak: number;
  longest_streak: number;
  lessons_completed: number;
  total_time_seconds: number;
}
