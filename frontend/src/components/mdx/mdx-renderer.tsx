"use client";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import rehypeSlug from "rehype-slug";
import { ComparisonTable } from "./comparison-table";
import { Term } from "./term";
import { MultiLanguageCode } from "./multi-language-code";
import { Quiz } from "./quiz";
import { CodeBlock } from "./code-block";

interface MdxRendererProps {
  content: string;
}

export function MdxRenderer({ content }: MdxRendererProps) {
  return (
    <ReactMarkdown
      remarkPlugins={[remarkGfm]}
      rehypePlugins={[rehypeSlug]}
      components={{
        code({ className, children, ...props }) {
          const match = /language-(\w+)/.exec(className || "");
          const isInline = !match;

          if (isInline) {
            return (
              <code className="rounded bg-secondary px-1.5 py-0.5 text-sm font-mono" {...props}>
                {children}
              </code>
            );
          }

          return (
            <CodeBlock language={match[1]}>
              {String(children).replace(/\n$/, "")}
            </CodeBlock>
          );
        },
        table({ children }) {
          return (
            <div className="overflow-x-auto my-4">
              <table className="w-full border-collapse">{children}</table>
            </div>
          );
        },
        blockquote({ children }) {
          return (
            <blockquote className="border-l-4 border-brand-500 pl-4 italic my-4 text-muted-foreground bg-brand-50/50 dark:bg-brand-950/30 rounded-r-lg py-3 pr-4">
              {children}
            </blockquote>
          );
        },
      }}
    >
      {content}
    </ReactMarkdown>
  );
}

// Re-export components for MDX use
export { ComparisonTable, Term, MultiLanguageCode, Quiz };
