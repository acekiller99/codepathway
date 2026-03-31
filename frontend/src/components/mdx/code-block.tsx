"use client";

import { useState, useRef, useEffect } from "react";
import { Check, Copy } from "lucide-react";

interface CodeBlockProps {
  language: string;
  children: string;
  filename?: string;
}

export function CodeBlock({ language, children, filename }: CodeBlockProps) {
  const [copied, setCopied] = useState(false);
  const codeRef = useRef<HTMLPreElement>(null);

  const handleCopy = () => {
    navigator.clipboard.writeText(children);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="rounded-lg border border-border overflow-hidden my-4 group">
      <div className="flex items-center justify-between bg-secondary px-4 py-2 text-xs">
        <span className="font-mono text-muted-foreground">
          {filename || language}
        </span>
        <button
          onClick={handleCopy}
          className="flex items-center gap-1 text-muted-foreground hover:text-foreground transition-colors"
        >
          {copied ? (
            <>
              <Check className="h-3.5 w-3.5" />
              Copied
            </>
          ) : (
            <>
              <Copy className="h-3.5 w-3.5" />
              Copy
            </>
          )}
        </button>
      </div>
      <pre ref={codeRef} className="p-4 overflow-x-auto bg-[#1e1e2e] text-[#cdd6f4] text-sm leading-relaxed">
        <code className={`language-${language}`}>{children}</code>
      </pre>
    </div>
  );
}
