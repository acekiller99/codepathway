import Link from "next/link";
import {
  Globe,
  Server,
  Code,
  Network,
  Database,
  Terminal,
  Shield,
  Cloud,
  Monitor,
  Layout,
  Boxes,
  BookOpen,
  ArrowRight,
  Zap,
  Eye,
  Gamepad2,
} from "lucide-react";

const CATEGORIES = [
  { slug: "how-internet-works", name: "How the Internet Works", icon: Globe, color: "#3B82F6" },
  { slug: "web-servers", name: "Web Servers", icon: Server, color: "#8B5CF6" },
  { slug: "apis", name: "APIs", icon: Code, color: "#10B981" },
  { slug: "networking", name: "Networking", icon: Network, color: "#F59E0B" },
  { slug: "databases", name: "Databases", icon: Database, color: "#EF4444" },
  { slug: "programming-fundamentals", name: "Programming Fundamentals", icon: Terminal, color: "#6366F1" },
  { slug: "devops-deployment", name: "DevOps & Deployment", icon: Boxes, color: "#14B8A6" },
  { slug: "security", name: "Security", icon: Shield, color: "#F43F5E" },
  { slug: "cloud-concepts", name: "Cloud Concepts", icon: Cloud, color: "#0EA5E9" },
  { slug: "operating-systems", name: "Operating Systems", icon: Monitor, color: "#A855F7" },
  { slug: "frontend-basics", name: "Frontend Basics", icon: Layout, color: "#F97316" },
  { slug: "software-architecture", name: "Software Architecture", icon: Boxes, color: "#64748B" },
];

const FEATURES = [
  {
    icon: Eye,
    title: "Visual-First Learning",
    description: "Interactive diagrams, animations, and flowcharts make complex concepts click instantly.",
  },
  {
    icon: Code,
    title: "Code in Every Lesson",
    description: "Real, runnable code samples in Python, JavaScript, cURL, and C# — not just theory.",
  },
  {
    icon: Gamepad2,
    title: "Learn by Doing",
    description: "In-browser code sandboxes, quizzes, and exercises right alongside explanations.",
  },
  {
    icon: Zap,
    title: "Progressive Difficulty",
    description: "Beginner → Intermediate → Advanced paths within each topic. Start from zero.",
  },
];

export default function HomePage() {
  return (
    <div className="flex flex-col">
      {/* Hero */}
      <section className="relative overflow-hidden bg-gradient-to-b from-brand-50 to-background dark:from-brand-950 dark:to-background">
        <div className="container mx-auto px-4 py-24 text-center">
          <h1 className="text-5xl md:text-6xl font-bold tracking-tight mb-6">
            Learn IT the{" "}
            <span className="text-brand-500">Visual</span> Way
          </h1>
          <p className="text-xl text-muted-foreground max-w-2xl mx-auto mb-8">
            Interactive tutorials that teach technology concepts through diagrams, animations,
            code samples, and hands-on exercises. From absolute beginner to confident developer.
          </p>
          <div className="flex gap-4 justify-center">
            <Link
              href="/explore"
              className="inline-flex items-center gap-2 rounded-lg bg-brand-500 px-6 py-3 text-lg font-semibold text-white hover:bg-brand-600 transition-colors"
            >
              Start Learning
              <ArrowRight className="h-5 w-5" />
            </Link>
            <Link
              href="/paths"
              className="inline-flex items-center gap-2 rounded-lg border border-border px-6 py-3 text-lg font-semibold hover:bg-accent transition-colors"
            >
              Learning Paths
            </Link>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="container mx-auto px-4 py-16">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {FEATURES.map((feature) => (
            <div
              key={feature.title}
              className="rounded-xl border border-border p-6 hover:shadow-md transition-shadow"
            >
              <feature.icon className="h-10 w-10 text-brand-500 mb-4" />
              <h3 className="font-semibold text-lg mb-2">{feature.title}</h3>
              <p className="text-sm text-muted-foreground">{feature.description}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Categories Grid */}
      <section className="container mx-auto px-4 py-16">
        <div className="text-center mb-12">
          <h2 className="text-3xl font-bold mb-3">What Would You Like to Learn?</h2>
          <p className="text-muted-foreground">
            12 categories covering the essential topics every IT professional needs to know.
          </p>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
          {CATEGORIES.map((cat) => (
            <Link
              key={cat.slug}
              href={`/category/${cat.slug}`}
              className="group flex items-center gap-3 rounded-xl border border-border p-4 hover:shadow-md hover:border-brand-300 transition-all"
            >
              <div
                className="flex h-10 w-10 items-center justify-center rounded-lg"
                style={{ backgroundColor: `${cat.color}20` }}
              >
                <cat.icon className="h-5 w-5" style={{ color: cat.color }} />
              </div>
              <span className="font-medium group-hover:text-brand-500 transition-colors">
                {cat.name}
              </span>
            </Link>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="bg-brand-500 text-white">
        <div className="container mx-auto px-4 py-16 text-center">
          <BookOpen className="h-12 w-12 mx-auto mb-4 opacity-80" />
          <h2 className="text-3xl font-bold mb-3">Ready to Start Your Journey?</h2>
          <p className="text-lg opacity-90 mb-6 max-w-xl mx-auto">
            88 lessons across 12 categories. Interactive diagrams. Code sandboxes. Quizzes. All free.
          </p>
          <Link
            href="/register"
            className="inline-flex items-center gap-2 rounded-lg bg-white text-brand-600 px-6 py-3 text-lg font-semibold hover:bg-brand-50 transition-colors"
          >
            Create Free Account
            <ArrowRight className="h-5 w-5" />
          </Link>
        </div>
      </section>
    </div>
  );
}
