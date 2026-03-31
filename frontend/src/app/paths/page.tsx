import { Map } from "lucide-react";

export default function PathsPage() {
  return (
    <div className="container mx-auto px-4 py-12">
      <div className="mb-10">
        <h1 className="text-3xl font-bold mb-2">Learning Paths</h1>
        <p className="text-muted-foreground">
          Curated sequences of lessons designed to take you from beginner to confident in a specific area.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {[
          {
            title: "Absolute Beginner",
            description: "Start from zero. Learn what the internet is, how web servers work, and build your first understanding of IT.",
            lessons: 15,
            difficulty: "Beginner",
            color: "#10B981",
          },
          {
            title: "Web Developer Starter",
            description: "Frontend basics → HTTP → APIs → Databases → Git → Docker → CI/CD. Everything you need to start building.",
            lessons: 20,
            difficulty: "Beginner → Intermediate",
            color: "#3B82F6",
          },
          {
            title: "DevOps Fundamentals",
            description: "Linux → Networking → Docker → CI/CD → Cloud → Security. The essential DevOps toolkit.",
            lessons: 18,
            difficulty: "Intermediate",
            color: "#8B5CF6",
          },
          {
            title: "Security Awareness",
            description: "Encryption → Hashing → OWASP attacks → Authentication. Understand how to build secure systems.",
            lessons: 12,
            difficulty: "Beginner → Intermediate",
            color: "#F43F5E",
          },
        ].map((path) => (
          <div
            key={path.title}
            className="rounded-xl border border-border p-6 hover:shadow-md transition-shadow"
          >
            <div className="flex items-center gap-3 mb-3">
              <div
                className="flex h-10 w-10 items-center justify-center rounded-lg"
                style={{ backgroundColor: `${path.color}20` }}
              >
                <Map className="h-5 w-5" style={{ color: path.color }} />
              </div>
              <div>
                <h2 className="font-semibold text-lg">{path.title}</h2>
                <span className="text-xs text-muted-foreground">
                  {path.lessons} lessons · {path.difficulty}
                </span>
              </div>
            </div>
            <p className="text-sm text-muted-foreground">{path.description}</p>
            <p className="text-xs text-muted-foreground mt-4 italic">
              Learning path enrollment coming soon.
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
