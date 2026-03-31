"use client";

interface ComparisonTableProps {
  headers: string[];
  rows: string[][];
  highlightFirst?: boolean;
}

export function ComparisonTable({ headers, rows, highlightFirst = false }: ComparisonTableProps) {
  return (
    <div className="overflow-x-auto my-6 rounded-lg border border-border">
      <table className="w-full border-collapse">
        <thead>
          <tr className="bg-secondary">
            {headers.map((header, i) => (
              <th
                key={i}
                className="p-3 text-left text-sm font-semibold border-b border-border"
              >
                {header}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, ri) => (
            <tr
              key={ri}
              className="hover:bg-accent/50 transition-colors border-b border-border last:border-0"
            >
              {row.map((cell, ci) => (
                <td
                  key={ci}
                  className={`p-3 text-sm ${
                    ci === 0 && highlightFirst ? "font-semibold text-brand-500" : ""
                  }`}
                >
                  {cell}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
