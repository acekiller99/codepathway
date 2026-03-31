# CodePathway — Interactive IT Learning & Tutorial Platform

## Project Identity

| Field | Value |
|-------|-------|
| **Project Name** | CodePathway |
| **Code** | `codepathway` |
| **Domain** | IT Education, Interactive Learning, Visual Tutorials |
| **Type** | Full-stack content-driven web app with interactive sandboxes |
| **Primary Language** | Python (FastAPI) + TypeScript (Next.js) |
| **License** | MIT |

---

## 1. Project Overview

CodePathway is a self-hosted, beginner-friendly IT learning platform that teaches technology concepts through **visual, interactive, hands-on tutorials**. It targets people who are new to IT — from complete beginners to junior developers wanting to fill knowledge gaps.

### Core Principles
- **Visual-first**: Every concept explained with diagrams, animations, and interactive visuals — not walls of text
- **Code in every lesson**: Every topic includes **real, runnable code samples** showing how developers actually use the concept — not just theory, but "here's how you do it in Python / JavaScript / cURL"
- **Learn by doing**: Built-in sandboxes, quizzes, and exercises right alongside the explanations
- **Progressive difficulty**: Beginner → Intermediate → Advanced paths within each topic
- **Real-world context**: Explain WHY something exists, not just WHAT it is ("Why do we need DNS?" not just "DNS resolves domain names")
- **Zero jargon barrier**: Every technical term is explained on first use with tooltip definitions

### What Users Can Learn

| Category | Example Topics |
|----------|---------------|
| **How the Internet Works** | HTTP/HTTPS, DNS, TCP/IP, Ports, SSL/TLS, CDN, Load Balancers, Proxy & Reverse Proxy |
| **Web Servers** | IIS, Nginx, Apache, What is a web server, How requests are served, Reverse Proxy config |
| **APIs** | What is an API, REST vs GraphQL, HTTP Methods, Status Codes, Headers, JSON, Authentication |
| **Networking** | IP Addresses, Subnets, Firewalls, VPN, NAT, DHCP, Routing |
| **Databases** | SQL basics, NoSQL, PostgreSQL, MongoDB, Indexing, Normalization, Transactions |
| **Programming Fundamentals** | Variables, Loops, Functions, OOP, Data Structures, Algorithms (visual) |
| **DevOps & Deployment** | Docker, CI/CD, Git, Linux commands, SSH, Environment Variables |
| **Security** | OWASP Top 10, XSS, SQL Injection, CSRF, Encryption, Hashing, Auth |
| **Cloud Concepts** | What is Cloud, VMs, Containers, Serverless, S3/Storage, Regions |
| **Operating Systems** | What is an OS, Processes, Threads, Memory, File Systems, Permissions |
| **Frontend Basics** | HTML, CSS, JavaScript, DOM, Browser DevTools, Responsive Design |
| **Software Architecture** | Monolith vs Microservices, MVC, Event-Driven, Message Queues |

---

## 2. Technology Stack (All Free / Open-Source)

| Component | Technology | License | Purpose |
|-----------|-----------|---------|---------|
| Backend | FastAPI | MIT | REST API + Content management |
| Frontend | Next.js 14+ (React) | MIT | SSR for SEO, app router |
| Database | PostgreSQL 16 | PostgreSQL License | Content, users, progress |
| Cache | Redis / Valkey | BSD | Session cache, leaderboard |
| Search | Meilisearch | MIT | Full-text search across all tutorials |
| Markdown Render | `react-markdown` + `rehype` | MIT | Rich content rendering |
| Diagrams | Mermaid.js | MIT | Flowcharts, sequence diagrams, architecture diagrams |
| Diagrams Alt | D3.js | ISC | Custom interactive visualizations |
| Animations | Framer Motion | MIT | Page/element animations |
| Animated Diagrams | `react-flow` (xyflow) | MIT | Interactive node-based diagrams (e.g., network topology) |
| Code Editor | Monaco Editor (`@monaco-editor/react`) | MIT | In-browser code editor (same as VS Code) |
| Code Execution | Pyodide (Python in browser) | MPL 2.0 | Run Python in browser (no server needed) |
| Code Execution | WebContainers (`@webcontainer/api`) | — (free for OSS) | Run Node.js in browser sandbox |
| Syntax Highlight | Shiki | MIT | Code block syntax highlighting |
| Terminal Sim | `xterm.js` | MIT | Simulated terminal in browser |
| Quiz Engine | Custom (React) | — | Multiple choice, drag-drop, fill-in-blank |
| Progress Tracking | Custom (DB) | — | Per-user lesson completion, streaks |
| UI | shadcn/ui + Tailwind CSS | MIT | Component library |
| Icons | Lucide Icons | ISC | Consistent iconography |
| Content Format | MDX (Markdown + JSX) | MIT | Rich tutorials with embedded React components |
| Image Diagrams | Excalidraw (embeddable) | MIT | Hand-drawn style diagrams |
| PDF Export | `react-pdf` / `@react-pdf/renderer` | MIT | Export lesson as PDF |
| Auth | NextAuth.js / Custom JWT | ISC/MIT | User authentication |

### Content Authoring

Tutorials are authored in **MDX** (Markdown + embedded React components), allowing:
- Standard markdown for text
- Embedded interactive diagrams (`<NetworkDiagram />`)
- **Multi-language code samples** (`<MultiLanguageCode />`) — same concept in Python, JS, cURL, C# with tab switcher
- Inline code sandboxes (`<CodeSandbox language="python" />`) — write and run code in browser
- Quizzes mid-lesson (`<Quiz questions={[...]} />`)
- Animated step-by-step walkthroughs (`<StepAnimation steps={[...]} />`)
- Tooltip definitions (`<Term definition="...">API</Term>`)

### Lesson Structure: Concept → Visual → Code → Practice

Every lesson follows a consistent 4-part pattern:

```
1. 📖 CONCEPT    — Explain the idea in plain English with analogies
2. 🎨 VISUAL     — Interactive diagram, animation, or flow visualization
3. 💻 CODE       — Real, runnable code samples in Python / JS / cURL / C#
                    using <MultiLanguageCode /> with tabbed language switcher
4. 🧪 PRACTICE   — Code sandbox exercise + quiz to test understanding
```

This ensures every topic answers both **"What is it?"** and **"How do I use it in code?"**

---

## 3. Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│               CodePathway Frontend (Next.js SSR)                 │
│  ┌───────────┐ ┌──────────┐ ┌───────────┐ ┌──────────────────┐ │
│  │ Tutorial  │ │ Code     │ │ Quiz      │ │ Visual           │ │
│  │ Reader    │ │ Sandbox  │ │ Engine    │ │ Playground       │ │
│  │ (MDX)     │ │ (Monaco) │ │           │ │ (Diagrams/Sims)  │ │
│  └───────────┘ └──────────┘ └───────────┘ └──────────────────┘ │
│  ┌───────────┐ ┌──────────┐ ┌───────────┐ ┌──────────────────┐ │
│  │ Learning  │ │ Search   │ │ Profile / │ │ Admin: Content   │ │
│  │ Paths     │ │ (Meili)  │ │ Progress  │ │ Management       │ │
│  └───────────┘ └──────────┘ └───────────┘ └──────────────────┘ │
└──────────────────────────┬──────────────────────────────────────┘
                           │ REST API
┌──────────────────────────▼──────────────────────────────────────┐
│                      FastAPI Backend                              │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────────────┐      │
│  │ Content  │ │ User     │ │ Progress │ │ Search        │      │
│  │ Service  │ │ Service  │ │ Service  │ │ Service       │      │
│  ├──────────┤ ├──────────┤ ├──────────┤ ├───────────────┤      │
│  │ Quiz     │ │ Gamific. │ │ Admin    │ │ Analytics     │      │
│  │ Service  │ │ Service  │ │ Service  │ │ Service       │      │
│  └──────────┘ └──────────┘ └──────────┘ └───────────────┘      │
├──────────────────────────────────────────────────────────────────┤
│  PostgreSQL (Data) │ Redis (Cache/Sessions) │ Meilisearch        │
└──────────────────────────────────────────────────────────────────┘
```

### Content Storage Strategy

```
content/                          # Can be in repo (Git-based) or DB
├── categories/
│   ├── how-internet-works/
│   │   ├── _category.json        # Category metadata
│   │   ├── 01-what-is-internet/
│   │   │   ├── lesson.mdx        # Tutorial content (MDX)
│   │   │   ├── meta.json         # Title, difficulty, tags, estimated time
│   │   │   ├── quiz.json         # Quiz questions for this lesson
│   │   │   └── assets/           # Images, diagrams
│   │   ├── 02-http-explained/
│   │   ├── 03-dns-how-it-works/
│   │   └── ...
│   ├── web-servers/
│   ├── apis/
│   ├── networking/
│   └── ...
└── learning-paths/
    ├── absolute-beginner.json    # Ordered list of lessons
    ├── web-developer.json
    └── devops-starter.json
```

---

## 4. Database Schema

```sql
-- Users
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    display_name VARCHAR(100) NOT NULL,
    avatar_url VARCHAR(500),
    role VARCHAR(20) DEFAULT 'learner', -- 'learner', 'author', 'admin'
    bio TEXT,
    preferred_language VARCHAR(10) DEFAULT 'en',
    is_active BOOLEAN DEFAULT true,
    xp_points INT DEFAULT 0, -- gamification XP
    current_streak_days INT DEFAULT 0,
    longest_streak_days INT DEFAULT 0,
    last_activity_date DATE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Categories (top-level topics)
CREATE TABLE categories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    slug VARCHAR(100) UNIQUE NOT NULL, -- 'how-internet-works', 'apis', 'networking'
    name VARCHAR(200) NOT NULL, -- 'How the Internet Works'
    description TEXT,
    icon VARCHAR(50), -- Lucide icon name: 'globe', 'server', 'code'
    color VARCHAR(7), -- hex color for category badge: '#3B82F6'
    cover_image_url VARCHAR(500),
    difficulty_level VARCHAR(20) DEFAULT 'beginner', -- overall category level
    estimated_total_hours DECIMAL(5, 1),
    sort_order INT DEFAULT 0,
    is_published BOOLEAN DEFAULT false,
    lesson_count INT DEFAULT 0, -- denormalized for performance
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Subcategories (optional grouping within a category)
CREATE TABLE subcategories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    category_id UUID REFERENCES categories(id) ON DELETE CASCADE,
    slug VARCHAR(100) NOT NULL,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    sort_order INT DEFAULT 0,
    UNIQUE(category_id, slug)
);

-- Lessons (individual tutorials)
CREATE TABLE lessons (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    category_id UUID REFERENCES categories(id) ON DELETE CASCADE,
    subcategory_id UUID REFERENCES subcategories(id) ON DELETE SET NULL,
    slug VARCHAR(150) NOT NULL, -- 'what-is-http'
    title VARCHAR(300) NOT NULL, -- 'What is HTTP? The Language of the Web'
    subtitle TEXT, -- short 1-line description
    content_mdx TEXT NOT NULL, -- full MDX content (or path to .mdx file)
    content_format VARCHAR(10) DEFAULT 'mdx', -- 'mdx', 'markdown', 'html'
    difficulty VARCHAR(20) NOT NULL, -- 'beginner', 'intermediate', 'advanced'
    estimated_minutes INT, -- estimated reading/practice time
    tags JSONB DEFAULT '[]', -- ['http', 'web', 'protocol']
    prerequisites JSONB DEFAULT '[]', -- lesson IDs that should be completed first
    cover_image_url VARCHAR(500),
    author_id UUID REFERENCES users(id) ON DELETE SET NULL,
    is_published BOOLEAN DEFAULT false,
    is_free BOOLEAN DEFAULT true, -- all free by default (future-proof)
    has_quiz BOOLEAN DEFAULT false,
    has_sandbox BOOLEAN DEFAULT false,
    has_interactive_diagram BOOLEAN DEFAULT false,
    xp_reward INT DEFAULT 10, -- XP earned on completion
    sort_order INT DEFAULT 0,
    view_count INT DEFAULT 0,
    like_count INT DEFAULT 0,
    completion_count INT DEFAULT 0,
    version INT DEFAULT 1, -- content version
    published_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(category_id, slug)
);

-- Lesson Sections (for long lessons, split into scrollable sections)
CREATE TABLE lesson_sections (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lesson_id UUID REFERENCES lessons(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    content_mdx TEXT NOT NULL,
    section_type VARCHAR(30) DEFAULT 'text',
    -- 'text', 'diagram', 'code_sandbox', 'quiz', 'interactive', 'video', 'exercise'
    sort_order INT NOT NULL,
    is_checkpoint BOOLEAN DEFAULT false, -- must complete this section to continue
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Quizzes
CREATE TABLE quizzes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lesson_id UUID REFERENCES lessons(id) ON DELETE CASCADE,
    title VARCHAR(200),
    passing_score_pct INT DEFAULT 70, -- 70% to pass
    max_attempts INT, -- NULL = unlimited
    shuffle_questions BOOLEAN DEFAULT true,
    time_limit_minutes INT, -- NULL = no limit
    xp_reward INT DEFAULT 20,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE quiz_questions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    quiz_id UUID REFERENCES quizzes(id) ON DELETE CASCADE,
    question_type VARCHAR(30) NOT NULL,
    -- 'multiple_choice', 'multiple_select', 'true_false', 'fill_blank',
    -- 'drag_drop_order', 'drag_drop_match', 'code_output'
    question_text TEXT NOT NULL, -- supports markdown
    question_image_url VARCHAR(500), -- optional diagram/screenshot
    options JSONB, -- for multiple choice: [{"id": "a", "text": "200 OK", "is_correct": true}, ...]
    correct_answer JSONB, -- depends on type: "a", ["a","c"], true, "DNS", [1,3,2,4]
    explanation TEXT, -- shown after answering (why this is correct)
    explanation_image_url VARCHAR(500),
    difficulty VARCHAR(20) DEFAULT 'beginner',
    points INT DEFAULT 1,
    hint TEXT, -- optional hint
    sort_order INT DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Code Sandboxes (per-lesson or standalone)
CREATE TABLE code_sandboxes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lesson_id UUID REFERENCES lessons(id) ON DELETE SET NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    language VARCHAR(30) NOT NULL, -- 'python', 'javascript', 'html', 'css', 'sql', 'bash'
    starter_code TEXT NOT NULL, -- initial code shown to user
    solution_code TEXT, -- revealed on request or after attempts
    test_cases JSONB DEFAULT '[]', -- automated validation
    -- [{"input": "hello", "expected_output": "HELLO", "description": "Uppercase test"}]
    instructions TEXT NOT NULL, -- what the user should do
    hints JSONB DEFAULT '[]', -- progressive hints
    difficulty VARCHAR(20) DEFAULT 'beginner',
    xp_reward INT DEFAULT 15,
    sort_order INT DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Interactive Visual Diagrams (metadata for custom interactive components)
CREATE TABLE interactive_diagrams (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lesson_id UUID REFERENCES lessons(id) ON DELETE SET NULL,
    title VARCHAR(200) NOT NULL,
    diagram_type VARCHAR(50) NOT NULL,
    -- 'http_request_flow', 'dns_resolution', 'tcp_handshake', 'network_topology',
    -- 'api_request_response', 'docker_layers', 'sql_join_visual', 'encryption_flow',
    -- 'iis_pipeline', 'load_balancer', 'mermaid', 'custom_react'
    config JSONB NOT NULL, -- configuration for the diagram component
    -- e.g., for http_request_flow: { "steps": [...], "allow_interaction": true }
    description TEXT,
    sort_order INT DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Learning Paths (curated ordered sequences of lessons)
CREATE TABLE learning_paths (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    slug VARCHAR(100) UNIQUE NOT NULL, -- 'absolute-beginner', 'web-developer-path'
    name VARCHAR(200) NOT NULL, -- 'Web Developer Journey'
    description TEXT,
    difficulty VARCHAR(20) NOT NULL, -- 'beginner', 'intermediate', 'advanced'
    estimated_hours DECIMAL(5, 1),
    cover_image_url VARCHAR(500),
    icon VARCHAR(50),
    is_published BOOLEAN DEFAULT false,
    sort_order INT DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE learning_path_items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    path_id UUID REFERENCES learning_paths(id) ON DELETE CASCADE,
    lesson_id UUID REFERENCES lessons(id) ON DELETE CASCADE,
    sort_order INT NOT NULL,
    is_required BOOLEAN DEFAULT true, -- some may be optional bonus lessons
    UNIQUE(path_id, lesson_id)
);

-- User Progress (per lesson)
CREATE TABLE user_lesson_progress (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    lesson_id UUID REFERENCES lessons(id) ON DELETE CASCADE,
    status VARCHAR(20) DEFAULT 'not_started',
    -- 'not_started', 'in_progress', 'completed'
    progress_pct INT DEFAULT 0, -- 0-100, based on sections completed
    last_section_id UUID REFERENCES lesson_sections(id) ON DELETE SET NULL,
    time_spent_seconds INT DEFAULT 0,
    started_at TIMESTAMPTZ,
    completed_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(user_id, lesson_id)
);

-- User Quiz Attempts
CREATE TABLE user_quiz_attempts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    quiz_id UUID REFERENCES quizzes(id) ON DELETE CASCADE,
    score_pct INT NOT NULL, -- percentage score
    correct_count INT NOT NULL,
    total_count INT NOT NULL,
    answers JSONB NOT NULL, -- user's answers: [{"question_id": "...", "answer": "a", "is_correct": true}]
    passed BOOLEAN NOT NULL,
    time_taken_seconds INT,
    xp_earned INT DEFAULT 0,
    attempt_number INT DEFAULT 1,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- User Sandbox Submissions
CREATE TABLE user_sandbox_submissions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    sandbox_id UUID REFERENCES code_sandboxes(id) ON DELETE CASCADE,
    submitted_code TEXT NOT NULL,
    is_correct BOOLEAN,
    test_results JSONB, -- which tests passed/failed
    attempt_number INT DEFAULT 1,
    xp_earned INT DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- User Learning Path Progress
CREATE TABLE user_path_progress (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    path_id UUID REFERENCES learning_paths(id) ON DELETE CASCADE,
    status VARCHAR(20) DEFAULT 'in_progress', -- 'in_progress', 'completed'
    lessons_completed INT DEFAULT 0,
    lessons_total INT NOT NULL,
    progress_pct INT DEFAULT 0,
    started_at TIMESTAMPTZ DEFAULT NOW(),
    completed_at TIMESTAMPTZ,
    UNIQUE(user_id, path_id)
);

-- Bookmarks / Saved Lessons
CREATE TABLE bookmarks (
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    lesson_id UUID REFERENCES lessons(id) ON DELETE CASCADE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    PRIMARY KEY (user_id, lesson_id)
);

-- Lesson Comments / Discussions
CREATE TABLE comments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lesson_id UUID REFERENCES lessons(id) ON DELETE CASCADE,
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    parent_id UUID REFERENCES comments(id) ON DELETE CASCADE, -- for replies
    content TEXT NOT NULL,
    is_pinned BOOLEAN DEFAULT false,
    is_resolved BOOLEAN DEFAULT false, -- for Q&A style comments
    like_count INT DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Achievements / Badges
CREATE TABLE achievements (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    slug VARCHAR(100) UNIQUE NOT NULL, -- 'first-lesson', '10-day-streak', 'api-master'
    name VARCHAR(200) NOT NULL, -- 'API Master'
    description TEXT, -- 'Completed all lessons in the API category'
    icon VARCHAR(100), -- emoji or icon name
    xp_reward INT DEFAULT 50,
    criteria JSONB NOT NULL, -- rules for earning
    -- { "type": "category_complete", "category_slug": "apis" }
    -- { "type": "streak", "days": 10 }
    -- { "type": "lessons_completed", "count": 50 }
    rarity VARCHAR(20) DEFAULT 'common', -- 'common', 'uncommon', 'rare', 'epic', 'legendary'
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE user_achievements (
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    achievement_id UUID REFERENCES achievements(id) ON DELETE CASCADE,
    earned_at TIMESTAMPTZ DEFAULT NOW(),
    PRIMARY KEY (user_id, achievement_id)
);

-- Glossary (IT term definitions shown as tooltips)
CREATE TABLE glossary_terms (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    term VARCHAR(100) UNIQUE NOT NULL, -- 'API', 'DNS', 'HTTP'
    definition TEXT NOT NULL, -- beginner-friendly definition
    related_lesson_id UUID REFERENCES lessons(id) ON DELETE SET NULL,
    category VARCHAR(100), -- 'networking', 'web', 'security'
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);
```

---

## 5. Interactive Visual Components Library

These are the **custom React components** embedded in MDX lessons to make concepts visual and interactive:

### Built-in Diagram Components

| Component | Used For | Interactive? |
|-----------|----------|-------------|
| `<HttpRequestFlow />` | Shows browser → DNS → server → response flow | Yes: click each step to expand |
| `<DnsResolution />` | Animated DNS lookup: browser → resolver → root → TLD → authoritative | Yes: step-through animation |
| `<TcpHandshake />` | 3-way handshake (SYN, SYN-ACK, ACK) visual | Yes: play/pause animation |
| `<ApiPlayground />` | Live HTTP request builder (method, URL, headers, body) + response viewer | Yes: edit & "send" request |
| `<StatusCodeExplorer />` | Browse HTTP status codes by category with explanations | Yes: click to explore |
| `<NetworkTopology />` | Drag nodes (PC, router, switch, server) to build network | Yes: build and simulate |
| `<IisPipeline />` | IIS request processing pipeline visualization | Yes: click modules to learn |
| `<DockerLayers />` | Docker image layer visualization (FROM, RUN, COPY stacking) | Yes: build layer by layer |
| `<SqlJoinVisual />` | Venn diagram + table visual for SQL JOINs (INNER, LEFT, RIGHT, FULL) | Yes: toggle join types |
| `<EncryptionDemo />` | Type plaintext → see encrypted output with different algorithms | Yes: type and see results |
| `<FirewallSimulator />` | Define rules, see which packets pass/block | Yes: configure rules |
| `<LoadBalancerDemo />` | Visualize Round Robin, Least Connections, IP Hash | Yes: send requests, watch distribution |
| `<GitFlowDiagram />` | Git branching visual (commit, branch, merge, rebase) | Yes: step-through |
| `<PortExplorer />` | Common ports (80, 443, 22, 3306...) with what runs on them | Yes: hover/click |
| `<BrowserDevTools />` | Simulated browser DevTools (Network tab, Console, Elements) | Yes: interact with fake page |
| `<OsProcessViewer />` | Simulated task manager showing processes, memory, CPU | Yes: sort, "kill" processes |
| `<MermaidRenderer />` | Render any Mermaid.js diagram from markdown code | Static (but author-flexible) |
| `<ExcalidrawEmbed />` | Embed hand-drawn style diagrams | View-only or editable |
| `<TerminalSimulator />` | Fake terminal that accepts specific commands and shows output | Yes: type commands |
| `<ComparisonTable />` | Side-by-side comparison (e.g., REST vs GraphQL, SQL vs NoSQL) | Yes: toggle highlight |
| `<MultiLanguageCode />` | Same concept shown in multiple languages (Python, JS, cURL, C#) with tab switcher | Yes: switch language tabs |
| `<CodeOutputPreview />` | Show code + its output/result side by side (before user runs it) | Yes: "Run" to verify |
| `<ProxyFlowDiagram />` | Forward proxy vs reverse proxy traffic flow visualization | Yes: toggle proxy type, see traffic path |

### Example: "What is HTTP?" Lesson (MDX) — with Code Samples

```mdx
---
title: "What is HTTP? The Language of the Web"
difficulty: beginner
estimated_minutes: 20
tags: [http, web, protocol, beginner]
---

# What is HTTP?

Every time you open a website, your browser and the server are having a conversation.
That conversation uses a language called **<Term definition="HyperText Transfer Protocol — the rules for how browsers and servers talk to each other">HTTP</Term>**.

## How Does It Work?

Think of it like ordering food at a restaurant:

1. 🧑 **You** (the browser) look at the menu and say: *"I'd like the homepage, please"*
2. 👨‍🍳 **The chef** (the server) prepares the page
3. 🍽️ **The waiter** (HTTP) carries your request and brings back the food (HTML page)

<HttpRequestFlow
  steps={[
    { label: "Browser", description: "You type www.example.com and hit Enter" },
    { label: "DNS Lookup", description: "Browser asks: What's the IP for example.com?" },
    { label: "TCP Connection", description: "Browser connects to server at 93.184.216.34" },
    { label: "HTTP Request", description: "GET / HTTP/1.1\\nHost: www.example.com" },
    { label: "Server Process", description: "Server finds the homepage file" },
    { label: "HTTP Response", description: "200 OK\\nContent-Type: text/html\\n\\n<html>..." },
    { label: "Browser Renders", description: "Browser displays the webpage" }
  ]}
/>

> 💡 **Click each step above** to see exactly what happens!

## HTTP Methods

When you talk to a server, you use different **<Term definition="The type of action you want to perform">methods</Term>**:

<ComparisonTable
  headers={["Method", "What It Does", "Real-World Analogy"]}
  rows={[
    ["GET", "Fetch/read data", "📖 Reading a book from the shelf"],
    ["POST", "Create new data", "📝 Filling out a form and submitting it"],
    ["PUT", "Replace/update data", "🔄 Replacing a page in a binder"],
    ["DELETE", "Remove data", "🗑️ Throwing a document in the trash"],
    ["PATCH", "Partially update data", "✏️ Correcting a typo on a page"]
  ]}
/>

## 💻 Now Let's See the Code!

That's the concept — now here's **how developers actually make HTTP requests in code**.
Every example below does the same thing: fetch a post from a server using GET.

<MultiLanguageCode
  title="Making a GET Request"
  description="Fetch data from a server — the most basic HTTP operation"
  tabs={[
    {
      language: "python",
      label: "Python (requests)",
      code: `import requests

# Make a GET request to fetch a blog post
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

# Check if the request was successful
print(response.status_code)   # 200
print(response.json())        # {"id": 1, "title": "...", "body": "..."}

# Access specific fields
data = response.json()
print(f"Title: {data['title']}")
print(f"Body: {data['body']}")`,
      output: `200
{'id': 1, 'title': 'sunt aut facere...', 'body': 'quia et suscipit...'}
Title: sunt aut facere repellat provident occaecati
Body: quia et suscipit...`
    },
    {
      language: "javascript",
      label: "JavaScript (fetch)",
      code: `// Using the built-in fetch API (works in browser & Node 18+)
const response = await fetch("https://jsonplaceholder.typicode.com/posts/1");
const data = await response.json();

console.log(response.status);   // 200
console.log(data.title);        // "sunt aut facere..."
console.log(data.body);         // "quia et suscipit..."`,
      output: `200
sunt aut facere repellat provident occaecati
quia et suscipit...`
    },
    {
      language: "bash",
      label: "cURL (Terminal)",
      code: `# cURL is the universal command-line HTTP tool
curl https://jsonplaceholder.typicode.com/posts/1

# With verbose output to see headers:
curl -v https://jsonplaceholder.typicode.com/posts/1

# Save response to a file:
curl -o post.json https://jsonplaceholder.typicode.com/posts/1`,
      output: `{
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere repellat provident occaecati",
  "body": "quia et suscipit..."
}`
    },
    {
      language: "csharp",
      label: "C# (HttpClient)",
      code: `using System.Net.Http;
using System.Text.Json;

var client = new HttpClient();
var response = await client.GetAsync("https://jsonplaceholder.typicode.com/posts/1");

Console.WriteLine(response.StatusCode);  // OK (200)

var json = await response.Content.ReadAsStringAsync();
var post = JsonSerializer.Deserialize<JsonElement>(json);
Console.WriteLine(post.GetProperty("title").GetString());`,
      output: `OK
sunt aut facere repellat provident occaecati`
    }
  ]}
/>

> 💡 **Click the tabs above** to see the same request in different languages.
> All 4 do the exact same thing — talk to the server using HTTP GET!

### Now Let's POST — Create New Data

<MultiLanguageCode
  title="Making a POST Request (Create Data)"
  description="Send data TO the server — like submitting a form"
  tabs={[
    {
      language: "python",
      label: "Python (requests)",
      code: `import requests

# POST = send data to create something new
new_post = {
    "title": "My First Post",
    "body": "Hello from CodePathway!",
    "userId": 1
}

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post  # automatically sets Content-Type: application/json
)

print(response.status_code)  # 201 (Created!)
print(response.json())       # the server returns the created object with an ID`,
      output: `201
{'id': 101, 'title': 'My First Post', 'body': 'Hello from CodePathway!', 'userId': 1}`
    },
    {
      language: "javascript",
      label: "JavaScript (fetch)",
      code: `const newPost = {
  title: "My First Post",
  body: "Hello from CodePathway!",
  userId: 1
};

const response = await fetch("https://jsonplaceholder.typicode.com/posts", {
  method: "POST",                          // tell the server we're creating
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(newPost)            // convert JS object to JSON string
});

console.log(response.status);             // 201 (Created!)
const created = await response.json();
console.log(created.id);                  // 101 — server assigned an ID`,
      output: `201
101`
    },
    {
      language: "bash",
      label: "cURL (Terminal)",
      code: `# POST with cURL: use -X POST and -d for data
curl -X POST https://jsonplaceholder.typicode.com/posts \\
  -H "Content-Type: application/json" \\
  -d '{"title": "My First Post", "body": "Hello from CodePathway!", "userId": 1}'`,
      output: `{
  "id": 101,
  "title": "My First Post",
  "body": "Hello from CodePathway!",
  "userId": 1
}`
    },
    {
      language: "csharp",
      label: "C# (HttpClient)",
      code: `using System.Net.Http;
using System.Text;
using System.Text.Json;

var client = new HttpClient();
var newPost = new { title = "My First Post", body = "Hello from CodePathway!", userId = 1 };
var json = JsonSerializer.Serialize(newPost);
var content = new StringContent(json, Encoding.UTF8, "application/json");

var response = await client.PostAsync("https://jsonplaceholder.typicode.com/posts", content);
Console.WriteLine(response.StatusCode);  // Created (201)`,
      output: `Created`
    }
  ]}
/>

## Try It Yourself!

Use the API playground below to send an HTTP request and see the response.
Try switching between GET and POST — notice how the server responds differently!

<ApiPlayground
  defaultMethod="GET"
  defaultUrl="https://jsonplaceholder.typicode.com/posts/1"
  allowedMethods={["GET", "POST", "PUT", "DELETE"]}
/>

## 🧪 Code Challenge

Now it's your turn! Write Python code to:
1. GET all posts from the API
2. Print how many posts there are

<CodeSandbox
  language="python"
  starterCode={`import requests

# TODO: Make a GET request to https://jsonplaceholder.typicode.com/posts
# TODO: Print the total number of posts

response = ___
posts = ___
print(f"Total posts: {___}")`}
  solutionCode={`import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts")
posts = response.json()
print(f"Total posts: {len(posts)}")`}
  testCases={[
    { expected_output: "Total posts: 100", description: "Should print total of 100 posts" }
  ]}
/>

## Quick Quiz

<Quiz questions={[
  {
    type: "multiple_choice",
    question: "What does the 'GET' method do?",
    options: ["Create new data", "Fetch/read data", "Delete data", "Update data"],
    correct: 1,
    explanation: "GET is used to retrieve (read) data from a server without modifying anything."
  },
  {
    type: "code_output",
    question: "What HTTP status code does a successful POST return?",
    options: ["200 OK", "201 Created", "404 Not Found", "301 Redirect"],
    correct: 1,
    explanation: "POST typically returns 201 Created when a new resource is successfully created."
  },
  {
    type: "true_false",
    question: "HTTP stands for HyperText Transfer Protocol",
    correct: true,
    explanation: "HTTP = HyperText Transfer Protocol. It defines how messages are formatted and transmitted on the web."
  },
  {
    type: "multiple_choice",
    question: "Which Python library is shown above for making HTTP requests?",
    options: ["urllib", "requests", "http.client", "aiohttp"],
    correct: 1,
    explanation: "The 'requests' library is the most popular and beginner-friendly Python HTTP library."
  },
  {
    type: "drag_drop_order",
    question: "Put these HTTP request steps in the correct order:",
    items: ["Browser renders page", "DNS lookup", "Server sends response", "Browser sends GET request"],
    correct: ["DNS lookup", "Browser sends GET request", "Server sends response", "Browser renders page"],
    explanation: "First DNS resolves the domain, then the browser sends the request, server responds, and browser renders."
  }
]} />
```

---

## 6. API Endpoints

### Authentication
```
POST   /api/v1/auth/register              - Register with email
POST   /api/v1/auth/login                 - Login
POST   /api/v1/auth/refresh               - Refresh token
GET    /api/v1/auth/me                    - Current user profile
PUT    /api/v1/auth/me                    - Update profile
```

### Categories
```
GET    /api/v1/categories                  - List all categories (with lesson counts)
GET    /api/v1/categories/{slug}           - Category detail with lesson list
GET    /api/v1/categories/{slug}/progress  - User's progress in this category
```

### Lessons
```
GET    /api/v1/lessons                     - List/search lessons (filter by category, difficulty, tag)
GET    /api/v1/lessons/{slug}              - Full lesson content (MDX) + metadata
GET    /api/v1/lessons/{slug}/sections     - Lesson sections (for progressive loading)
GET    /api/v1/lessons/{slug}/quiz         - Quiz for this lesson
GET    /api/v1/lessons/{slug}/sandboxes    - Code sandboxes for this lesson
GET    /api/v1/lessons/{slug}/diagrams     - Interactive diagrams for this lesson
GET    /api/v1/lessons/{slug}/related      - Related lessons
POST   /api/v1/lessons/{slug}/like         - Like a lesson
DELETE /api/v1/lessons/{slug}/like         - Unlike
POST   /api/v1/lessons/{slug}/bookmark     - Bookmark lesson
DELETE /api/v1/lessons/{slug}/bookmark     - Remove bookmark
GET    /api/v1/lessons/{slug}/comments     - Lesson comments/discussion
POST   /api/v1/lessons/{slug}/comments     - Post a comment
```

### Progress Tracking
```
GET    /api/v1/progress                    - Overall user progress summary
POST   /api/v1/progress/lesson/{id}/start  - Mark lesson started
POST   /api/v1/progress/lesson/{id}/section/{sid} - Mark section completed
POST   /api/v1/progress/lesson/{id}/complete - Mark lesson completed
GET    /api/v1/progress/lessons             - All lesson progress for user
GET    /api/v1/progress/paths               - Learning path progress
GET    /api/v1/progress/streak              - Current streak info
GET    /api/v1/progress/stats               - Total lessons, hours, XP, etc.
```

### Quizzes
```
POST   /api/v1/quizzes/{id}/submit         - Submit quiz attempt
GET    /api/v1/quizzes/{id}/attempts        - User's past attempts
GET    /api/v1/quizzes/{id}/leaderboard     - Top scores
```

### Code Sandboxes
```
GET    /api/v1/sandboxes/{id}               - Get sandbox details + starter code
POST   /api/v1/sandboxes/{id}/submit        - Submit code for validation
POST   /api/v1/sandboxes/{id}/run           - Run code (server-side, sandboxed)
GET    /api/v1/sandboxes/{id}/solution      - Reveal solution (after attempt)
```

### Learning Paths
```
GET    /api/v1/paths                        - List learning paths
GET    /api/v1/paths/{slug}                 - Path detail with lesson sequence
POST   /api/v1/paths/{slug}/enroll          - Start a learning path
GET    /api/v1/paths/{slug}/progress        - User's progress on this path
GET    /api/v1/paths/{slug}/next-lesson     - Next uncompleted lesson in path
```

### Search
```
GET    /api/v1/search?q=http               - Full-text search across lessons, glossary, categories
GET    /api/v1/search/suggest?q=ht         - Autocomplete suggestions
```

### Glossary
```
GET    /api/v1/glossary                     - Full glossary (paginated)
GET    /api/v1/glossary/{term}              - Single term definition
GET    /api/v1/glossary/search?q=dns        - Search glossary
```

### Gamification
```
GET    /api/v1/achievements                 - List all achievements
GET    /api/v1/achievements/mine            - User's earned achievements
GET    /api/v1/leaderboard                  - XP leaderboard
GET    /api/v1/leaderboard/weekly           - Weekly leaderboard
```

### Comments
```
GET    /api/v1/comments/{id}                - Comment detail
PUT    /api/v1/comments/{id}                - Edit own comment
DELETE /api/v1/comments/{id}                - Delete own comment
POST   /api/v1/comments/{id}/like           - Like a comment
POST   /api/v1/comments/{id}/resolve        - Mark as resolved (author/admin)
```

### Admin (Content Management)
```
POST   /api/v1/admin/categories             - Create category
PUT    /api/v1/admin/categories/{id}        - Update category
POST   /api/v1/admin/lessons                - Create lesson
PUT    /api/v1/admin/lessons/{id}           - Update lesson content
PUT    /api/v1/admin/lessons/{id}/publish    - Publish/unpublish lesson
POST   /api/v1/admin/quizzes                - Create quiz
PUT    /api/v1/admin/quizzes/{id}           - Update quiz
POST   /api/v1/admin/sandboxes              - Create sandbox
PUT    /api/v1/admin/sandboxes/{id}         - Update sandbox
POST   /api/v1/admin/paths                  - Create learning path
PUT    /api/v1/admin/paths/{id}             - Update path
POST   /api/v1/admin/glossary               - Add glossary term
PUT    /api/v1/admin/glossary/{id}          - Update term
POST   /api/v1/admin/achievements           - Create achievement
GET    /api/v1/admin/analytics/overview      - Total users, completions, popular lessons
GET    /api/v1/admin/analytics/lessons       - Per-lesson analytics (views, completion rate)
GET    /api/v1/admin/analytics/users         - User engagement metrics
POST   /api/v1/admin/content/import          - Bulk import lessons from MDX files
POST   /api/v1/admin/content/export          - Export all content as MDX
```

### System
```
GET    /api/v1/health                       - Health check
```

---

## 7. Frontend Pages

| Route | Page | Description |
|-------|------|-------------|
| `/` | Home / Landing | Hero, featured categories, learning paths, stats |
| `/login` | Login | Email/password login |
| `/register` | Register | Create account |
| `/explore` | Explore Categories | Grid of all categories with icons, progress bars |
| `/category/{slug}` | Category Page | Lesson list, subcategories, progress |
| `/lesson/{slug}` | **Lesson Viewer** | MDX content with embedded visuals, sandboxes, quizzes |
| `/lesson/{slug}/quiz` | Standalone Quiz | Full quiz page (if long quiz) |
| `/paths` | Learning Paths | Curated paths with progress |
| `/paths/{slug}` | Path Detail | Ordered lesson list with completion status |
| `/sandbox` | Sandbox Library | Browse all standalone code exercises |
| `/sandbox/{id}` | Code Sandbox | Monaco editor + instructions + tests |
| `/playground` | Visual Playground | Open-ended interactive diagrams (build a network, etc.) |
| `/glossary` | IT Glossary | Searchable A-Z term list |
| `/search` | Search Results | Full-text search across all content |
| `/profile` | User Profile | Stats, achievements, streak, recent activity |
| `/profile/progress` | Progress Dashboard | Per-category progress, completion rates |
| `/profile/achievements` | Achievements | Earned badges, next milestones |
| `/profile/bookmarks` | Bookmarked Lessons | Saved for later |
| `/leaderboard` | Leaderboard | XP rankings |
| `/admin` | Admin Dashboard | Content stats, user metrics |
| `/admin/lessons` | Manage Lessons | CRUD lessons, publish/draft |
| `/admin/lessons/new` | Create Lesson | MDX editor with live preview |
| `/admin/lessons/{id}/edit` | Edit Lesson | MDX editor + metadata |
| `/admin/categories` | Manage Categories | Category CRUD |
| `/admin/quizzes` | Manage Quizzes | Quiz builder |
| `/admin/sandboxes` | Manage Sandboxes | Code exercise builder |
| `/admin/paths` | Manage Paths | Learning path builder |
| `/admin/glossary` | Manage Glossary | Term CRUD |
| `/admin/analytics` | Analytics | User engagement, popular content |

### Lesson Viewer Layout

```
┌─────────────────────────────────────────────────────────────────┐
│  CodePathway  │  🔍 Search  │  Explore  │  Paths  │  [Profile] │
├───────────────┴─────────────────────────────────────────────────┤
│  📁 How the Internet Works  ›  What is HTTP?                    │
├──────────┬──────────────────────────────────────────────────────┤
│  IN THIS │                                                      │
│  LESSON  │  # What is HTTP?                                     │
│          │                                                      │
│  □ Intro │  Every time you open a website, your browser and     │
│  □ How   │  the server are having a conversation...             │
│    it    │                                                      │
│    works │  ┌────────────────────────────────────────────────┐  │
│  □ HTTP  │  │  🔄 INTERACTIVE: HTTP Request Flow             │  │
│    Method│  │                                                │  │
│  □ Try   │  │  [Browser] ──→ [DNS] ──→ [Server] ──→ [Back]  │  │
│    it!   │  │           click each step to learn more        │  │
│  □ Quiz  │  └────────────────────────────────────────────────┘  │
│          │                                                      │
│  ─────── │  ## HTTP Methods                                     │
│  PROGRESS│                                                      │
│  ███░░ 60%│  | Method | What It Does | Analogy |               │
│          │  |--------|-------------|---------|                  │
│          │  | GET    | Read data   | 📖 ... |                  │
│          │                                                      │
│          │  ## Try It Yourself!                                  │
│          │                                                      │
│          │  ┌────────────────────────────────────────────────┐  │
│          │  │  API PLAYGROUND                                │  │
│          │  │  Method: [GET ▼]                                │  │
│          │  │  URL: [https://jsonplaceholder.../posts/1    ]  │  │
│          │  │  [▶ Send Request]                               │  │
│          │  │                                                │  │
│          │  │  Response: 200 OK                              │  │
│          │  │  { "id": 1, "title": "..." }                   │  │
│          │  └────────────────────────────────────────────────┘  │
│          │                                                      │
│          │  ## Quick Quiz                                       │
│          │  ┌────────────────────────────────────────────────┐  │
│          │  │  Q: What does 'GET' do?                        │  │
│          │  │  ○ Create new data                             │  │
│          │  │  ● Fetch/read data  ← ✅                       │  │
│          │  │  ○ Delete data                                 │  │
│          │  └────────────────────────────────────────────────┘  │
│          │                                                      │
│          │  [← Previous: What is the Internet?]                 │
│          │  [→ Next: DNS — How Domains Find Servers]            │
│          │                                                      │
│          │  💬 Discussion (4 comments)                          │
├──────────┴──────────────────────────────────────────────────────┤
│  ✅ Lesson completed! +10 XP  │  🔥 3-day streak  │  ⭐ 240 XP │
└─────────────────────────────────────────────────────────────────┘
```

---

## 8. Gamification System

### XP Rewards

| Action | XP |
|--------|------|
| Complete a lesson | +10 |
| Complete a quiz (passing) | +20 |
| Complete a code sandbox exercise | +15 |
| Complete a learning path | +100 |
| First lesson of the day | +5 (daily bonus) |
| 7-day streak | +50 |
| 30-day streak | +200 |
| Complete an entire category | +150 |

### Achievement Examples

| Badge | Name | Criteria |
|-------|------|----------|
| 🌟 | First Steps | Complete your first lesson |
| 🔥 | On Fire | 7-day learning streak |
| 🏆 | Dedicated | 30-day learning streak |
| 🌐 | Internet Expert | Complete "How the Internet Works" category |
| 🔌 | API Master | Complete "APIs" category |
| 🛡️ | Security Guard | Complete "Security" category |
| 💻 | Code Warrior | Complete 20 code sandbox exercises |
| 🧠 | Quiz Champion | Score 100% on 10 quizzes |
| 📚 | Bookworm | Complete 50 lessons |
| 🗺️ | Pathfinder | Complete a learning path |
| 🏅 | Centurion | Earn 1000 XP |
| 💎 | Diamond Learner | Earn 10000 XP |

### Streak System

```
- Streak increments if user completes at least 1 lesson per day
- Streak resets at midnight (user's timezone)
- "Streak freeze" power available after 7-day streak (1 free miss)
- Streak calendar shown on profile (GitHub contribution graph style)
```

---

## 9. Starter Content Plan (Categories & Lessons)

### Category 1: How the Internet Works (10 lessons)
```
1. What is the Internet? (The worldwide network of networks)
2. What is HTTP? The Language of the Web
3. HTTPS & SSL/TLS — Why the Lock Icon Matters
4. DNS — How Domains Find Servers
5. IP Addresses & Ports — The Address System
6. TCP vs UDP — Reliable vs Fast
7. What Happens When You Type a URL (Full Journey)
8. CDN — Making Websites Fast Globally
9. Forward Proxy — The Middleman Between You and the Internet
10. Reverse Proxy — The Gateway to Your Servers
```

**Proxy Lessons Include:**
- Interactive `<ProxyFlowDiagram />` showing traffic path with/without proxy
- Code: Configure Python `requests` to use a proxy (`proxies={"http": "http://proxy:8080"}`)
- Code: Set up a basic reverse proxy with Nginx config
- Code: Use `http-proxy-middleware` in Node.js/Express
- Code: Configure system-level proxy with environment variables (`HTTP_PROXY`, `HTTPS_PROXY`)
- Real-world use cases: corporate firewalls, caching, anonymity, SSL termination

### Category 2: Web Servers (7 lessons)
```
1. What is a Web Server? (The Restaurant Kitchen Analogy)
2. IIS — Microsoft's Web Server Explained
3. Nginx — The High-Performance Server
4. Apache — The Classic Web Server
5. How a Web Server Processes a Request (Pipeline)
6. Reverse Proxy & Load Balancing — Handling Traffic
7. Configuring Proxy Servers — Nginx, Apache & IIS as Proxies
```

### Category 3: APIs (9 lessons)
```
1. What is an API? (The Restaurant Waiter Analogy)
2. REST API — The Most Common API Style
3. HTTP Methods — GET, POST, PUT, DELETE
4. HTTP Status Codes — What Do 200, 404, 500 Mean?
5. HTTP Headers — Metadata in Every Request
6. JSON — The Language APIs Speak
7. API Authentication — API Keys, Tokens, OAuth
8. GraphQL — A Different Way to Query
9. Calling APIs Through a Proxy — Real-World Scenarios
```

### Category 4: Networking (8 lessons)
```
1. What is a Network? (Your Home WiFi Explained)
2. IP Addresses — IPv4 & IPv6
3. Subnets & CIDR — Dividing Networks
4. Routers, Switches & Firewalls
5. NAT — How Your Router Shares One IP
6. DHCP — Automatic IP Assignment
7. VPN — Secure Tunnels Through the Internet
8. Proxy Servers in Network Architecture — Forward, Reverse & SOCKS
```

### Category 5: Databases (7 lessons)
```
1. What is a Database? (The Organized Filing Cabinet)
2. SQL Basics — SELECT, INSERT, UPDATE, DELETE
3. Tables, Columns, Rows — Database Structure
4. JOINs Explained Visually
5. Indexing — Why Searches Are Fast
6. SQL vs NoSQL — Choosing the Right Database
7. Transactions & ACID — Keeping Data Safe
```

### Category 6: Programming Fundamentals (8 lessons)
```
1. What is Programming? (Giving Instructions to Computers)
2. Variables & Data Types — Storing Information
3. Conditionals — If This, Then That
4. Loops — Repeating Tasks
5. Functions — Reusable Code Blocks
6. Arrays & Lists — Collections of Data
7. Objects & Classes — OOP Basics
8. Algorithms — Step-by-Step Problem Solving
```

### Category 7: DevOps & Deployment (7 lessons)
```
1. What is DevOps? (Bridging Dev and Operations)
2. Git — Version Control for Beginners (Visual)
3. Docker — Containers Explained (The Shipping Container Analogy)
4. CI/CD — Automating Code Deployment
5. Linux Command Line Basics
6. SSH — Securely Connecting to Remote Servers
7. Environment Variables — Configuration Without Hardcoding
```

### Category 8: Security (7 lessons)
```
1. Why Security Matters (Real-World Breach Stories)
2. Encryption — Scrambling Data to Keep it Safe
3. Hashing — One-Way Transformations (Passwords)
4. XSS — Cross-Site Scripting Explained & Prevented
5. SQL Injection — The Classic Database Attack
6. CSRF — Forged Requests Explained
7. Authentication vs Authorization — Who Are You vs What Can You Do
```

### Category 9: Cloud Concepts (6 lessons)
```
1. What is "The Cloud"? (Someone Else's Computer)
2. Virtual Machines vs Containers
3. Serverless — Running Code Without Managing Servers
4. Object Storage (S3-like) — Storing Files in the Cloud
5. Regions & Availability Zones
6. Cloud Deployment Models — Public, Private, Hybrid
```

### Category 10: Operating Systems (6 lessons)
```
1. What is an Operating System? (The Manager of Your Computer)
2. Processes & Threads — Running Programs
3. Memory Management — RAM Explained
4. File Systems — How Files Are Organized
5. Permissions — Who Can Do What
6. Task Manager Deep Dive (Interactive)
```

### Category 11: Frontend Basics (6 lessons)
```
1. HTML — The Skeleton of a Webpage
2. CSS — Making Webpages Pretty
3. JavaScript — Making Webpages Interactive
4. The DOM — How Browsers See HTML
5. Browser DevTools — Your Secret Weapon
6. Responsive Design — One Page, Every Screen Size
```

### Category 12: Software Architecture (6 lessons)
```
1. Monolith vs Microservices (The Restaurant Analogy Again)
2. MVC Pattern — Organizing Your Code
3. Event-Driven Architecture — Reacting to Changes
4. Message Queues — Handling Work Asynchronously
5. Caching — Making Things Faster
6. API Gateway — The Front Door Pattern
```

**Total: 12 categories, 88 lessons** as starter content.

---

## 9B. Code Samples Strategy — "Show Me The Code" in Every Topic

Every lesson follows a **Concept → Visual → Code → Practice** flow. The code samples use the `<MultiLanguageCode />` component to show the same operation in **Python, JavaScript, cURL, and C#** (with tabs), so learners see how real developers interact with each concept.

### Code Samples per Category

#### How the Internet Works
| Lesson | Code Samples |
|--------|-------------|
| What is HTTP? | `requests.get()` (Python), `fetch()` (JS), `curl` (terminal), `HttpClient` (C#) — GET & POST |
| HTTPS & SSL/TLS | `requests.get(verify=True)`, `openssl s_client -connect`, Node.js `https` module, checking certificate info in code |
| DNS | `socket.getaddrinfo()` (Python), `dns.resolve()` (Node.js), `nslookup`/`dig` (terminal), `Dns.GetHostEntry()` (C#) |
| IP & Ports | `socket.bind(('0.0.0.0', 8080))` (Python), `net.createServer().listen(8080)` (Node.js), `netstat` commands |
| TCP vs UDP | Simple TCP echo server (Python `socket`), UDP sender/receiver, show the difference in code |
| Forward Proxy | `requests.get(url, proxies={...})`, `fetch` with proxy agent, `curl --proxy`, `HttpClient` with `WebProxy` |
| Reverse Proxy | Nginx `proxy_pass` config, Apache `ProxyPass` config, Node.js `http-proxy` |

#### Web Servers
| Lesson | Code Samples |
|--------|-------------|
| What is a Web Server? | Start a minimal server: `python -m http.server 8000`, Node.js 5-line HTTP server, IIS Express launch |
| IIS | `web.config` examples, URL Rewrite rules, application pool settings, hosting ASP.NET app |
| Nginx | `nginx.conf` basics, server block, location directives, `proxy_pass` for reverse proxy |
| Apache | `.htaccess` examples, `VirtualHost` config, `mod_rewrite` rules, `mod_proxy` setup |
| Configuring Proxies | Nginx proxy config, Apache `ProxyPass`/`ProxyPassReverse`, IIS ARR (Application Request Routing) |

#### APIs
| Lesson | Code Samples |
|--------|-------------|
| What is an API? | Call a public API (weather/jokes) in Python + JS, show request → response |
| REST API | Build a mini REST API: FastAPI 10-line CRUD, Express.js 10-line CRUD |
| HTTP Methods | `requests.get/post/put/delete()`, `fetch` with all methods, `curl -X POST/PUT/DELETE` |
| Status Codes | Check `response.status_code` in Python, `response.status` in JS, handle 404/500 in code |
| Headers | Set custom headers: `requests.get(url, headers={...})`, `curl -H`, read `response.headers` |
| JSON | `json.dumps()`/`json.loads()` (Python), `JSON.stringify()`/`JSON.parse()` (JS), parse nested JSON |
| Authentication | Send API key in header, Bearer token auth, basic auth — all in Python + JS + cURL |
| GraphQL | `requests.post(url, json={"query": "..."})`, fetch with GraphQL query, compare to REST |
| API via Proxy | Route API calls through corporate proxy, set `HTTP_PROXY` env var, proxy auth |

#### Networking
| Lesson | Code Samples |
|--------|-------------|
| IP Addresses | `socket.gethostbyname()`, `ipconfig`/`ifconfig` commands, get public IP via API |
| Subnets | Python `ipaddress` module: `ipaddress.ip_network('192.168.1.0/24')`, calculate subnet range |
| Routers & Firewalls | `traceroute`/`tracert` commands, Python `scapy` packet inspection (demo only) |
| NAT | Explain with `curl ifconfig.me` (public IP) vs `ipconfig` (private IP) — see the difference |
| DHCP | Show DHCP lease info: `ipconfig /all` (Windows), `cat /var/lib/dhcp/dhclient.leases` (Linux) |
| VPN | Python `requests` showing IP before/after VPN, `curl` through SOCKS proxy |

#### Databases
| Lesson | Code Samples |
|--------|-------------|
| SQL Basics | Interactive SQL sandbox: `SELECT * FROM users`, `INSERT INTO`, `UPDATE`, `DELETE` — runs in browser (sql.js) |
| Tables & Columns | `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE` — with live schema viewer |
| JOINs | Side-by-side: SQL query + visual Venn diagram + result table updating in real-time |
| Indexing | `CREATE INDEX`, `EXPLAIN ANALYZE` showing before/after query speed |
| SQL vs NoSQL | Same data stored/queried in SQL vs MongoDB-style JSON, side by side |
| Transactions | `BEGIN; UPDATE ...; ROLLBACK;` vs `COMMIT;` — show what happens |

#### Programming Fundamentals
| Lesson | Code Samples |
|--------|-------------|
| Variables | Declare variables in Python + JS + C# side by side, show dynamic vs static typing |
| Conditionals | Same if/else logic in 3 languages, visual flowchart alongside |
| Loops | `for` loop counting, `while` loop, iterate over list — in Python + JS, with step-through animation |
| Functions | Define + call function in Python + JS, show parameters, return values |
| Arrays/Lists | Create, append, slice, sort — in Python list + JS array + C# List<T> |
| OOP | Simple `class Dog` with properties and methods — Python + JS + C# |

#### DevOps & Deployment
| Lesson | Code Samples |
|--------|-------------|
| Git | `git init`, `git add`, `git commit`, `git branch`, `git merge` — terminal commands + visual graph |
| Docker | `Dockerfile` example, `docker build`, `docker run`, `docker-compose.yml` — with layer diagram |
| CI/CD | GitHub Actions `.yml` file walkthrough, GitLab CI example |
| Linux CLI | `ls`, `cd`, `cat`, `grep`, `chmod`, `ps`, `kill` — in `<TerminalSimulator />` |
| SSH | `ssh user@server`, `ssh-keygen`, `scp`, `~/.ssh/config` — terminal commands |
| Environment Variables | `os.environ.get()` (Python), `process.env.` (Node.js), `$env:` (PowerShell), `.env` files |

#### Security
| Lesson | Code Samples |
|--------|-------------|
| Encryption | AES encryption with `cryptography` (Python), `crypto` (Node.js), show plaintext → ciphertext |
| Hashing | `hashlib.sha256()` (Python), `crypto.createHash()` (Node.js), bcrypt for passwords |
| XSS | Vulnerable code vs safe code side-by-side, HTML escaping, `DOMPurify` |
| SQL Injection | Vulnerable query vs parameterized query — `cursor.execute("SELECT * WHERE id = ?", [id])` |
| CSRF | Show how tokens work: generate token, embed in form, validate on server |
| Auth vs AuthZ | JWT decode, role-based access code example, middleware check |

#### Cloud Concepts
| Lesson | Code Samples |
|--------|-------------|
| VMs vs Containers | `Vagrantfile` (VM) vs `Dockerfile` (container) side by side |
| Serverless | AWS Lambda-style function (Python), Cloudflare Worker (JS) — show the pattern |
| Object Storage | `boto3` S3 upload (Python), `aws s3 cp` (CLI) — pattern shown without needing AWS account |

#### Frontend Basics
| Lesson | Code Samples |
|--------|-------------|
| HTML | Write HTML, see live preview in split-pane. `<h1>`, `<p>`, `<a>`, `<img>`, `<form>` |
| CSS | Edit CSS, see changes instantly. Flexbox, Grid, colors, spacing — live playground |
| JavaScript | `document.querySelector()`, `addEventListener()`, manipulate DOM — live in sandbox |
| DOM | `document.getElementById()`, create/remove elements, traverse tree — with DOM tree visual |
| DevTools | Screenshots of Network/Console/Elements tab with annotations, simulated DevTools |

#### Software Architecture
| Lesson | Code Samples |
|--------|-------------|
| Monolith vs Micro | Folder structure comparison, show how a single app splits into services |
| MVC | FastAPI (Python) + Express (JS) — same app structured in MVC pattern |
| Event-Driven | Python `asyncio` event loop, Node.js `EventEmitter`, Redis pub/sub |
| Message Queues | Celery task (Python), BullMQ job (Node.js) — producer/consumer pattern |
| Caching | `redis.set()`/`redis.get()` (Python), in-memory cache, cache-aside pattern |
| API Gateway | Nginx as API gateway config, simple Express gateway routing |

---

## 10. Learning Paths (Curated Sequences)

### Path 1: Absolute Beginner (15 lessons)
```
Target: Someone who knows nothing about IT
Sequence:
  1. What is the Internet?
  2. What is an Operating System?
  3. What is a Web Server?
  4. What is HTTP?
  5. What Happens When You Type a URL
  6. DNS — How Domains Find Servers
  7. What is an API?
  8. HTTP Methods
  9. JSON
  10. HTML — The Skeleton
  11. CSS — Making it Pretty
  12. JavaScript — Making it Interactive
  13. What is a Database?
  14. SQL Basics
  15. Git — Version Control
```

### Path 2: Web Developer Starter (20 lessons)
```
Target: Aspiring web developer
Sequence: Frontend basics → HTTP → APIs → Databases → Git → Docker → CI/CD
```

### Path 3: DevOps Fundamentals (18 lessons)
```
Target: Aspiring DevOps engineer
Sequence: Linux → Networking → Docker → CI/CD → Cloud → Security
```

### Path 4: Security Awareness (12 lessons)
```
Target: Anyone wanting to understand cybersecurity basics
Sequence: Encryption → Hashing → OWASP attacks → Authentication/Authorization
```

---

## 11. Implementation Phases

### Phase 1: Foundation (Week 1-3)
- [ ] Project scaffolding (FastAPI + Next.js + Docker)
- [ ] Database schema and migrations
- [ ] Auth system (JWT, user registration/login)
- [ ] Category and lesson CRUD (backend)
- [ ] MDX rendering pipeline (frontend)
- [ ] Basic lesson viewer page

### Phase 2: Content Rendering & Visuals (Week 4-6)
- [ ] MDX component library setup
- [ ] Mermaid.js diagram rendering in MDX
- [ ] `<HttpRequestFlow />` interactive component
- [ ] `<DnsResolution />` animated component
- [ ] `<ComparisonTable />` component
- [ ] `<Term />` glossary tooltip component
- [ ] `<TerminalSimulator />` component
- [ ] Category explore page with grid layout
- [ ] Lesson navigation (prev/next, sidebar TOC)

### Phase 3: Interactive Components (Week 7-9)
- [ ] `<ApiPlayground />` — live HTTP request builder
- [ ] `<MultiLanguageCode />` — tabbed code viewer (Python/JS/cURL/C#)
- [ ] `<CodeOutputPreview />` — code + output side-by-side
- [ ] `<ProxyFlowDiagram />` — forward/reverse proxy traffic visual
- [ ] `<SqlJoinVisual />` — visual JOIN explorer
- [ ] `<NetworkTopology />` — drag-and-drop network builder
- [ ] `<DockerLayers />` — layer stacking visual
- [ ] `<EncryptionDemo />` — encrypt/decrypt live
- [ ] `<StatusCodeExplorer />` — HTTP status code browser
- [ ] `<IisPipeline />` — IIS request flow visual
- [ ] `<PortExplorer />` — common ports reference
- [ ] `<LoadBalancerDemo />` — load balancing visual

### Phase 4: Code Sandboxes (Week 10-11)
- [ ] Monaco Editor integration (in-browser code editor)
- [ ] Pyodide integration (run Python in browser)
- [ ] JavaScript execution sandbox (eval in iframe)
- [ ] HTML/CSS live preview (iframe render)
- [ ] SQL executor (against in-browser SQLite via sql.js)
- [ ] Sandbox instructions + test case validation
- [ ] Hint system (progressive hints)
- [ ] Solution reveal

### Phase 5: Quizzes & Assessment (Week 12-13)
- [ ] Quiz engine (multiple choice, true/false, fill-blank)
- [ ] Drag-and-drop ordering questions
- [ ] Drag-and-drop matching questions
- [ ] Code output prediction questions
- [ ] Quiz scoring + pass/fail + explanations
- [ ] Quiz attempt history
- [ ] Inline quizzes within lessons (MDX `<Quiz />`)

### Phase 6: Progress & Gamification (Week 14-15)
- [ ] Lesson progress tracking (started, completed, %)
- [ ] Section-level progress (within long lessons)
- [ ] XP points system
- [ ] Streak tracking (daily activity)
- [ ] Achievements/badges system
- [ ] Achievement unlock notifications
- [ ] Profile page with stats, streak calendar
- [ ] Leaderboard (XP rankings)

### Phase 7: Learning Paths & Search (Week 16-17)
- [ ] Learning path CRUD and enrollment
- [ ] Path progress tracking
- [ ] "Next lesson" recommendation
- [ ] Meilisearch integration (full-text search)
- [ ] Search results page
- [ ] Autocomplete suggestions
- [ ] Glossary pages

### Phase 8: Content Authoring & Admin (Week 18-19)
- [ ] Admin dashboard (content stats, user metrics)
- [ ] MDX lesson editor with live preview
- [ ] Quiz builder UI
- [ ] Code sandbox builder
- [ ] Learning path builder (drag to reorder)
- [ ] Content import/export (bulk MDX)
- [ ] Lesson analytics (view count, completion rate, avg time)

### Phase 9: Community & Polish (Week 20-21)
- [ ] Lesson comments/discussion system
- [ ] Comment replies and threading
- [ ] Bookmark/save lessons
- [ ] PDF export of lessons
- [ ] Dark mode
- [ ] Mobile responsive design
- [ ] SEO optimization (meta tags, open graph, sitemap)
- [ ] API documentation

### Phase 10: Starter Content (Week 22-24)
- [ ] Write and publish 88 lessons across 12 categories
- [ ] Create interactive diagrams for key lessons
- [ ] Build code sandbox exercises
- [ ] Create quizzes for each lesson
- [ ] Build 4 learning paths
- [ ] Populate glossary (100+ terms)
- [ ] Seed achievement definitions

---

## 12. Environment Variables

```env
# Application
APP_NAME=CodePathway
APP_ENV=development
APP_SECRET_KEY=<random-64-char-string>
APP_JWT_SECRET=<random-64-char-string>

# Database
DATABASE_URL=postgresql+asyncpg://codepathway:password@localhost:5432/codepathway

# Redis
REDIS_URL=redis://localhost:6379/0

# Meilisearch
MEILISEARCH_URL=http://localhost:7700
MEILISEARCH_API_KEY=<master-key>

# Content
CONTENT_DIR=/app/content  # where MDX files are stored (if file-based)
MAX_UPLOAD_SIZE_MB=10

# Gamification
XP_LESSON_COMPLETE=10
XP_QUIZ_PASS=20
XP_SANDBOX_COMPLETE=15
XP_DAILY_BONUS=5
XP_PATH_COMPLETE=100
STREAK_RESET_HOUR=0  # midnight
```
