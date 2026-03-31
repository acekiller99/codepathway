# CodePathway — Implementation Checklist

> Last updated: 2026-04-01
> Status legend: ✅ Done | 🔧 Partial | ❌ Not started

---

## Phase 1: Foundation ✅

### 1.1 Project Scaffolding ✅
- [x] FastAPI backend project structure (`backend/app/`, models, routers, schemas, auth)
- [x] Next.js 14+ frontend project structure (`frontend/src/app/`, components, lib)
- [x] Docker Compose (backend, frontend, PostgreSQL, Redis, Meilisearch)
- [x] `.env` / `.env.example` / `.env.frontend` configuration files
- [x] Backend `Dockerfile`
- [x] Frontend `Dockerfile`
- [x] Backend `requirements.txt` (14 deps: FastAPI, SQLAlchemy, asyncpg, passlib, python-jose, etc.)
- [x] Backend `requirements-test.txt` (pytest, pytest-asyncio, httpx, aiosqlite)
- [x] Frontend `package.json` (Next.js, React, MDX, Monaco, shiki, Tailwind, Jest, etc.)
- [x] Tailwind CSS + PostCSS configuration
- [x] TypeScript configuration (`tsconfig.json`)
- [x] Alembic configuration (`alembic.ini`, `env.py`)
- [x] `.gitignore`

### 1.2 Database Schema & Models (20 tables) ✅
- [x] `users` — User model (email, hashed_password, display_name, role, xp_points, streak, is_active)
- [x] `categories` — Category model (slug, name, icon, color, difficulty_level, lesson_count)
- [x] `subcategories` — Subcategory model (category_id FK, slug, sort_order)
- [x] `lessons` — Lesson model (MDX content, tags JSONB, difficulty, xp_reward, view/like/completion counts)
- [x] `lesson_sections` — LessonSection model (section_type, is_checkpoint, sort_order)
- [x] `quizzes` — Quiz model (passing_score_pct, shuffle_questions, time_limit, xp_reward)
- [x] `quiz_questions` — QuizQuestion model (question_type, options JSONB, correct_answer JSONB, explanation)
- [x] `code_sandboxes` — CodeSandbox model (language, starter_code, solution_code, test_cases JSONB, hints JSONB)
- [x] `interactive_diagrams` — InteractiveDiagram model (diagram_type, config JSONB)
- [x] `learning_paths` — LearningPath model (slug, difficulty, estimated_hours)
- [x] `learning_path_items` — LearningPathItem model (sort_order, is_required, unique path+lesson)
- [x] `user_lesson_progress` — Progress tracking (status, progress_pct, time_spent, unique user+lesson)
- [x] `user_quiz_attempts` — Quiz attempts (score_pct, passed, answers JSONB)
- [x] `user_sandbox_submissions` — Sandbox submissions (submitted_code, is_correct, test_results JSONB)
- [x] `user_path_progress` — Learning path progress (lessons_completed, progress_pct)
- [x] `bookmarks` — User bookmarks (composite PK: user_id + lesson_id)
- [x] `comments` — Lesson comments (threading via parent_id, is_pinned, is_resolved)
- [x] `achievements` — Achievement definitions (criteria JSONB, rarity, xp_reward)
- [x] `user_achievements` — Earned achievements (composite PK: user_id + achievement_id)
- [x] `glossary_terms` — Glossary terms (term, definition, category, related_lesson_id)

### 1.3 Alembic Migrations ✅
- [x] Initial migration (`001_initial.py`) covering all 20 tables
- [ ] Migration tested against real PostgreSQL (requires `docker-compose up db`)

### 1.4 Auth System (Backend) ✅
- [x] Password hashing (bcrypt via passlib `CryptContext`)
- [x] JWT access token generation (python-jose, HS256, 30min expiry)
- [x] JWT refresh token generation (7-day expiry)
- [x] Token decoding and validation (`decode_token`)
- [x] `get_current_user` dependency (Bearer token → User lookup)
- [x] `get_current_user_optional` dependency (returns None for anonymous)
- [x] `require_role` dependency factory (accepts list of roles like `["admin", "author"]`)

### 1.5 Auth API Routes ✅
- [x] `POST /api/v1/auth/register` — Register (email validation, password min-length, unique check)
- [x] `POST /api/v1/auth/login` — Login (password verify, inactive account check)
- [x] `POST /api/v1/auth/refresh` — Refresh token (type validation, user lookup)
- [x] `GET /api/v1/auth/me` — Current user profile
- [x] `PUT /api/v1/auth/me` — Update profile (partial update via `exclude_unset`)

### 1.6 Content API Routes 🔧
- [x] `GET /api/v1/categories` — List published categories (ordered by sort_order)
- [x] `GET /api/v1/categories/{slug}` — Category detail
- [x] `GET /api/v1/categories/{slug}/lessons` — Category lessons (difficulty filter)
- [x] `GET /api/v1/lessons` — List/search lessons (category, difficulty, tag, limit, offset)
- [x] `GET /api/v1/lessons/{slug}` — Full lesson (MDX content + increments view_count)
- [ ] `GET /api/v1/lessons/{slug}/sections` — Lesson sections
- [ ] `GET /api/v1/lessons/{slug}/quiz` — Quiz for lesson
- [ ] `GET /api/v1/lessons/{slug}/sandboxes` — Sandboxes for lesson
- [ ] `GET /api/v1/lessons/{slug}/diagrams` — Diagrams for lesson
- [ ] `GET /api/v1/lessons/{slug}/related` — Related lessons
- [ ] `POST /api/v1/lessons/{slug}/like` — Like/unlike a lesson
- [ ] `POST /api/v1/lessons/{slug}/bookmark` — Bookmark/un-bookmark
- [ ] `GET /api/v1/lessons/{slug}/comments` — Comments
- [ ] `POST /api/v1/lessons/{slug}/comments` — Post comment

### 1.7 Admin API Routes 🔧
- [x] `POST /api/v1/admin/categories` — Create category (admin/author only, slug uniqueness)
- [x] `PUT /api/v1/admin/categories/{id}` — Update category
- [x] `POST /api/v1/admin/lessons` — Create lesson (auto lesson_count update)
- [x] `PUT /api/v1/admin/lessons/{id}` — Update lesson
- [x] `PUT /api/v1/admin/lessons/{id}/publish` — Publish/unpublish toggle
- [ ] `POST /api/v1/admin/quizzes` — Create quiz
- [ ] `POST /api/v1/admin/sandboxes` — Create sandbox
- [ ] `POST /api/v1/admin/paths` — Create learning path
- [ ] `POST /api/v1/admin/glossary` — Add glossary term
- [ ] `POST /api/v1/admin/achievements` — Create achievement
- [ ] `GET /api/v1/admin/analytics/overview` — Analytics overview

### 1.8 Progress API Routes 🔧
- [x] `POST /api/v1/progress/lesson/{id}/start` — Mark lesson started (idempotent)
- [x] `POST /api/v1/progress/lesson/{id}/complete` — Mark completed (XP + streak + daily bonus)
- [x] `GET /api/v1/progress/lessons` — All lesson progress for user
- [x] `GET /api/v1/progress/stats` — User stats (XP, streak, lessons completed, time)
- [ ] `POST /api/v1/progress/lesson/{id}/section/{sid}` — Section progress
- [ ] `GET /api/v1/progress/paths` — Learning path progress
- [ ] `GET /api/v1/progress/streak` — Streak info

### 1.9 System Routes ✅
- [x] `GET /api/v1/health` — Health check
- [x] `GET /` — Root endpoint with welcome message + docs link

---

## Phase 1: Frontend ✅

### Core Pages (10/19)
- [x] `/` — Home/Landing page (hero, features grid, 12 category cards, CTA)
- [x] `/login` — Login page (form, error handling, redirect)
- [x] `/register` — Registration page (validation, confirm password match)
- [x] `/explore` — Category grid (fetched from API, icons, lesson counts)
- [x] `/category/{slug}` — Category detail (lesson list, difficulty filter buttons)
- [x] `/lesson/{slug}` — **Lesson viewer** (MDX rendering, sidebar TOC, progress tracking, "Mark Complete")
- [x] `/search` — Search page (by tag, uses lesson list API)
- [x] `/paths` — Learning paths (4 static path cards)
- [x] `/glossary` — Glossary (placeholder with sample terms)
- [x] `/profile` — Profile page (XP, streak, stats from API)
- [ ] `/lesson/{slug}/quiz` — Standalone quiz page
- [ ] `/paths/{slug}` — Path detail with lesson sequence
- [ ] `/sandbox` — Sandbox library
- [ ] `/sandbox/{id}` — Code sandbox page
- [ ] `/playground` — Visual playground
- [ ] `/profile/progress` — Progress dashboard
- [ ] `/profile/achievements` — Achievements page
- [ ] `/profile/bookmarks` — Bookmarked lessons
- [ ] `/leaderboard` — XP leaderboard

### Admin Pages (0/10)
- [ ] `/admin` — Admin dashboard
- [ ] `/admin/lessons` — Manage lessons
- [ ] `/admin/lessons/new` — Create lesson (MDX editor)
- [ ] `/admin/lessons/{id}/edit` — Edit lesson
- [ ] `/admin/categories` — Manage categories
- [ ] `/admin/quizzes` — Manage quizzes
- [ ] `/admin/sandboxes` — Manage sandboxes
- [ ] `/admin/paths` — Manage learning paths
- [ ] `/admin/glossary` — Manage glossary
- [ ] `/admin/analytics` — Analytics dashboard

### Frontend Components (7/28)
- [x] `<Header />` — Responsive nav, auth state, XP/streak, mobile menu
- [x] `<MdxRenderer />` — Markdown → React with custom component mapping
- [x] `<CodeBlock />` — Syntax-highlighted code with copy button + language label
- [x] `<MultiLanguageCode />` — Tabbed code viewer (Python/JS/cURL/C#) with output
- [x] `<ComparisonTable />` — Side-by-side table with headers + rows
- [x] `<Term />` — Glossary tooltip on hover/click
- [x] `<Quiz />` — Multiple choice, true/false, scoring, explanations

### Missing Interactive Components (Phases 2-4)
- [ ] `<HttpRequestFlow />` — HTTP request flow visualization
- [ ] `<DnsResolution />` — DNS lookup animation
- [ ] `<TcpHandshake />` — TCP 3-way handshake visual
- [ ] `<ApiPlayground />` — Live HTTP request builder
- [ ] `<StatusCodeExplorer />` — HTTP status code browser
- [ ] `<NetworkTopology />` — Drag-and-drop network builder
- [ ] `<IisPipeline />` — IIS pipeline visualization
- [ ] `<DockerLayers />` — Docker layer stacking visual
- [ ] `<SqlJoinVisual />` — SQL JOIN visualizer
- [ ] `<EncryptionDemo />` — Encrypt/decrypt demo
- [ ] `<FirewallSimulator />` — Firewall rule simulator
- [ ] `<LoadBalancerDemo />` — Load balancing visualization
- [ ] `<GitFlowDiagram />` — Git branching visual
- [ ] `<PortExplorer />` — Common ports reference
- [ ] `<BrowserDevTools />` — Simulated DevTools
- [ ] `<OsProcessViewer />` — Simulated task manager
- [ ] `<MermaidRenderer />` — Mermaid.js diagram renderer
- [ ] `<ExcalidrawEmbed />` — Excalidraw diagrams
- [ ] `<TerminalSimulator />` — Simulated terminal
- [ ] `<CodeOutputPreview />` — Code + output side-by-side
- [ ] `<ProxyFlowDiagram />` — Proxy traffic flow
- [ ] `<CodeSandbox />` — Monaco editor sandbox

### Frontend Library ✅
- [x] `api.ts` — Typed API client (auth, categories, lessons, progress, admin namespaces)
- [x] `auth-context.tsx` — Auth context (login, register, logout, localStorage token persistence)
- [x] `utils.ts` — `cn()` utility for Tailwind class merging (clsx + tailwind-merge)

---

## Phase 2-4: Not Started ❌

### Quiz API Routes
- [ ] `POST /api/v1/quizzes/{id}/submit` — Submit quiz attempt
- [ ] `GET /api/v1/quizzes/{id}/attempts` — Past attempts
- [ ] `GET /api/v1/quizzes/{id}/leaderboard` — Top scores

### Sandbox API Routes
- [ ] `GET /api/v1/sandboxes/{id}` — Sandbox details
- [ ] `POST /api/v1/sandboxes/{id}/submit` — Submit code
- [ ] `POST /api/v1/sandboxes/{id}/run` — Run code
- [ ] `GET /api/v1/sandboxes/{id}/solution` — Reveal solution

### Learning Path API Routes
- [ ] `GET /api/v1/paths` — List learning paths
- [ ] `GET /api/v1/paths/{slug}` — Path detail
- [ ] `POST /api/v1/paths/{slug}/enroll` — Enroll in path
- [ ] `GET /api/v1/paths/{slug}/progress` — Path progress
- [ ] `GET /api/v1/paths/{slug}/next-lesson` — Next uncompleted lesson

### Search API Routes
- [ ] `GET /api/v1/search?q=` — Full-text search (Meilisearch)
- [ ] `GET /api/v1/search/suggest?q=` — Autocomplete

### Glossary API Routes
- [ ] `GET /api/v1/glossary` — Full glossary (paginated)
- [ ] `GET /api/v1/glossary/{term}` — Single term
- [ ] `GET /api/v1/glossary/search?q=` — Search glossary

### Gamification API Routes
- [ ] `GET /api/v1/achievements` — All achievements
- [ ] `GET /api/v1/achievements/mine` — Earned achievements
- [ ] `GET /api/v1/leaderboard` — XP leaderboard
- [ ] `GET /api/v1/leaderboard/weekly` — Weekly leaderboard

### Comment API Routes
- [ ] `GET /api/v1/comments/{id}` — Comment detail
- [ ] `PUT /api/v1/comments/{id}` — Edit comment
- [ ] `DELETE /api/v1/comments/{id}` — Delete comment
- [ ] `POST /api/v1/comments/{id}/like` — Like comment
- [ ] `POST /api/v1/comments/{id}/resolve` — Resolve comment

---

## Phase 6: Gamification 🔧
- [x] XP award on lesson completion (configurable `xp_lesson_complete` setting)
- [x] Streak tracking (daily, resets on miss, tracks in User model)
- [x] Longest streak tracking (auto-updated on completion)
- [x] Daily bonus XP (first activity of the day: `xp_daily_bonus`)
- [ ] Achievement unlock logic
- [ ] Achievement notification UI
- [ ] Streak calendar (GitHub-style contribution graph)
- [ ] Streak freeze power
- [ ] XP leaderboard

---

## Automated Testing ✅

### Backend Tests (pytest + pytest-asyncio)
- [x] `tests/conftest.py` — SQLite in-memory DB, fixtures (test_user, admin_user, author_user, test_category, test_lesson, unpublished_lesson)
- [x] `tests/test_health.py` — Health check + root endpoint (2 tests)
- [x] `tests/test_security.py` — Password hashing + JWT token lifecycle (10 tests)
- [x] `tests/test_auth.py` — Register, login, refresh, me, update (14 tests)
- [x] `tests/test_content.py` — Categories CRUD, lessons CRUD, admin endpoints (16+ tests)
- [x] `tests/test_progress.py` — Start/complete lesson, XP, idempotency, stats (12 tests)
- [x] `tests/test_models.py` — All 20 model creation + defaults + constraints (15+ tests)

### Frontend Tests (Jest + React Testing Library)
- [x] `__tests__/utils.test.ts` — `cn()` utility (5 tests)
- [x] `__tests__/api.test.ts` — API client structure, fetch calls, error handling (10+ tests)
- [x] `__tests__/code-block.test.tsx` — CodeBlock rendering, copy, language label (7 tests)
- [x] `__tests__/multi-language-code.test.tsx` — Tab switching, output, empty guard (6 tests)
- [x] `__tests__/comparison-table.test.tsx` — Headers, rows, empty table (4 tests)
- [x] `__tests__/term.test.tsx` — Hover/click tooltip, styling (6 tests)
- [x] `__tests__/quiz.test.tsx` — Questions, options, counter, title (6 tests)

---

## Infrastructure & Quality
- [x] CORS configuration (frontend ↔ backend, localhost:3000 allowed)
- [x] Dark mode CSS variables (globals.css)
- [x] Responsive design (mobile menu in header)
- [x] Backend automated tests (pytest — 60+ tests)
- [x] Frontend automated tests (Jest — 40+ tests)
- [ ] SEO optimization (meta tags, OG, sitemap)
- [ ] PDF export
- [ ] Content seeding (12 categories, 88 lessons)

---

## Summary

| Area | Implemented | Remaining | % |
|------|------------|-----------|---|
| Backend Models | 20/20 | 0 | 100% |
| Backend Auth | 7/7 | 0 | 100% |
| Backend API routes | 15/55+ | 40+ | ~27% |
| Frontend Pages | 10/29 | 19 | ~34% |
| Frontend Components | 7/28 | 21 | ~25% |
| Frontend Library | 3/3 | 0 | 100% |
| Backend Tests | 7 files | 0 | 100% |
| Frontend Tests | 7 files | 0 | 100% |
| Interactive Visuals | 0/21 | 21 | 0% |
| Content (lessons) | 0/88 | 88 | 0% |
