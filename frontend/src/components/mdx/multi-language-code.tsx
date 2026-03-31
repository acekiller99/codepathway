"use client";

import { useState } from "react";
import { CodeBlock } from "./code-block";

interface CodeTab {
  language: string;
  label: string;
  code: string;
  output?: string;
}

interface MultiLanguageCodeProps {
  title?: string;
  description?: string;
  tabs: CodeTab[];
}

export function MultiLanguageCode({ title, description, tabs }: MultiLanguageCodeProps) {
  const [active, setActive] = useState(0);

  if (tabs.length === 0) return null;

  const current = tabs[active];

  return (
    <div className="rounded-xl border border-border overflow-hidden my-6">
      {/* Header */}
      {(title || description) && (
        <div className="px-4 py-3 bg-secondary/50 border-b border-border">
          {title && <h4 className="font-semibold text-sm">{title}</h4>}
          {description && (
            <p className="text-xs text-muted-foreground mt-0.5">{description}</p>
          )}
        </div>
      )}

      {/* Tabs */}
      <div className="flex border-b border-border bg-secondary/30 overflow-x-auto">
        {tabs.map((tab, i) => (
          <button
            key={tab.language}
            onClick={() => setActive(i)}
            className={`px-4 py-2 text-sm font-medium whitespace-nowrap border-b-2 transition-colors ${
              i === active
                ? "border-brand-500 text-brand-500"
                : "border-transparent text-muted-foreground hover:text-foreground"
            }`}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {/* Code */}
      <div>
        <CodeBlock language={current.language}>
          {current.code}
        </CodeBlock>

        {current.output && (
          <div className="border-t border-border">
            <div className="px-4 py-1.5 bg-secondary/50 text-xs font-medium text-muted-foreground">
              Output
            </div>
            <pre className="p-4 bg-[#1e1e2e] text-[#a6e3a1] text-sm overflow-x-auto">
              <code>{current.output}</code>
            </pre>
          </div>
        )}
      </div>
    </div>
  );
}
