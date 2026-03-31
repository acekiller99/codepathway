/**
 * Tests for the MultiLanguageCode component.
 */
import React from "react";
import { render, screen, fireEvent } from "@testing-library/react";
import { MultiLanguageCode } from "@/components/mdx/multi-language-code";

const tabs = [
  {
    language: "python",
    label: "Python",
    code: 'import requests\nresponse = requests.get("https://example.com")',
    output: "200 OK",
  },
  {
    language: "javascript",
    label: "JavaScript",
    code: 'const response = await fetch("https://example.com")',
    output: "200",
  },
  {
    language: "bash",
    label: "cURL",
    code: "curl https://example.com",
  },
];

describe("MultiLanguageCode component", () => {
  it("renders title and description", () => {
    render(
      <MultiLanguageCode
        title="GET Request"
        description="Fetch data from server"
        tabs={tabs}
      />
    );
    expect(screen.getByText("GET Request")).toBeInTheDocument();
    expect(screen.getByText("Fetch data from server")).toBeInTheDocument();
  });

  it("renders all language tabs", () => {
    render(<MultiLanguageCode tabs={tabs} />);
    expect(screen.getByText("Python")).toBeInTheDocument();
    expect(screen.getByText("JavaScript")).toBeInTheDocument();
    expect(screen.getByText("cURL")).toBeInTheDocument();
  });

  it("shows first tab code by default", () => {
    render(<MultiLanguageCode tabs={tabs} />);
    expect(screen.getByText(/import requests/)).toBeInTheDocument();
  });

  it("switches tab on click", () => {
    render(<MultiLanguageCode tabs={tabs} />);
    fireEvent.click(screen.getByText("JavaScript"));
    expect(screen.getByText(/await fetch/)).toBeInTheDocument();
  });

  it("shows output when available", () => {
    render(<MultiLanguageCode tabs={tabs} />);
    expect(screen.getByText(/Output/i)).toBeInTheDocument();
    expect(screen.getByText("200 OK")).toBeInTheDocument();
  });

  it("returns null for empty tabs", () => {
    const { container } = render(<MultiLanguageCode tabs={[]} />);
    expect(container.firstChild).toBeNull();
  });
});
