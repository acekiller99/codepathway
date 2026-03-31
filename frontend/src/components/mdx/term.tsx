"use client";

import { useState } from "react";

interface TermProps {
  definition: string;
  children: React.ReactNode;
}

export function Term({ definition, children }: TermProps) {
  const [show, setShow] = useState(false);

  return (
    <span className="relative inline-block">
      <span
        className="border-b border-dashed border-brand-400 cursor-help text-brand-600 dark:text-brand-400 font-medium"
        onMouseEnter={() => setShow(true)}
        onMouseLeave={() => setShow(false)}
        onClick={() => setShow(!show)}
      >
        {children}
      </span>
      {show && (
        <span className="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 w-64 rounded-lg bg-foreground text-background p-3 text-xs shadow-lg z-50 leading-relaxed">
          {definition}
          <span className="absolute top-full left-1/2 -translate-x-1/2 border-4 border-transparent border-t-foreground" />
        </span>
      )}
    </span>
  );
}
