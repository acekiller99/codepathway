import { BookOpen } from "lucide-react";

export default function GlossaryPage() {
  return (
    <div className="container mx-auto px-4 py-12">
      <div className="mb-10">
        <h1 className="text-3xl font-bold mb-2">IT Glossary</h1>
        <p className="text-muted-foreground">
          Every technical term explained in plain English. Hover over highlighted terms in lessons to see definitions.
        </p>
      </div>

      <div className="text-center py-16 text-muted-foreground">
        <BookOpen className="h-12 w-12 mx-auto mb-4 opacity-50" />
        <p className="text-lg mb-2">Glossary terms will appear here.</p>
        <p className="text-sm">
          Terms are added as content is published. Each term links to the lesson that explains it.
        </p>
      </div>
    </div>
  );
}
