/**
 * Tests for the ComparisonTable component.
 */
import React from "react";
import { render, screen } from "@testing-library/react";
import { ComparisonTable } from "@/components/mdx/comparison-table";

describe("ComparisonTable component", () => {
  const headers = ["Method", "Description", "Analogy"];
  const rows = [
    ["GET", "Read data", "Reading a book"],
    ["POST", "Create data", "Submitting a form"],
    ["DELETE", "Remove data", "Throwing in trash"],
  ];

  it("renders all headers", () => {
    render(<ComparisonTable headers={headers} rows={rows} />);
    headers.forEach((h) => {
      expect(screen.getByText(h)).toBeInTheDocument();
    });
  });

  it("renders all row data", () => {
    render(<ComparisonTable headers={headers} rows={rows} />);
    expect(screen.getByText("GET")).toBeInTheDocument();
    expect(screen.getByText("POST")).toBeInTheDocument();
    expect(screen.getByText("DELETE")).toBeInTheDocument();
    expect(screen.getByText("Reading a book")).toBeInTheDocument();
  });

  it("renders correct number of rows", () => {
    const { container } = render(
      <ComparisonTable headers={headers} rows={rows} />
    );
    const tbody = container.querySelector("tbody");
    expect(tbody?.querySelectorAll("tr")).toHaveLength(3);
  });

  it("renders empty table with no rows", () => {
    const { container } = render(
      <ComparisonTable headers={headers} rows={[]} />
    );
    const tbody = container.querySelector("tbody");
    expect(tbody?.querySelectorAll("tr")).toHaveLength(0);
  });
});
