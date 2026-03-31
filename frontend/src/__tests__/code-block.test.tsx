/**
 * Tests for the CodeBlock component.
 */
import React from "react";
import { render, screen, fireEvent } from "@testing-library/react";
import { CodeBlock } from "@/components/mdx/code-block";

// Mock clipboard API
Object.assign(navigator, {
  clipboard: {
    writeText: jest.fn().mockResolvedValue(undefined),
  },
});

describe("CodeBlock component", () => {
  const code = 'print("Hello, World!")';

  it("renders the code content", () => {
    render(<CodeBlock language="python">{code}</CodeBlock>);
    expect(screen.getByText(code)).toBeInTheDocument();
  });

  it("shows language label", () => {
    render(<CodeBlock language="python">{code}</CodeBlock>);
    expect(screen.getByText("python")).toBeInTheDocument();
  });

  it("shows filename when provided", () => {
    render(
      <CodeBlock language="python" filename="hello.py">
        {code}
      </CodeBlock>
    );
    expect(screen.getByText("hello.py")).toBeInTheDocument();
  });

  it("shows copy button", () => {
    render(<CodeBlock language="python">{code}</CodeBlock>);
    expect(screen.getByText("Copy")).toBeInTheDocument();
  });

  it("copies code to clipboard on click", () => {
    render(<CodeBlock language="python">{code}</CodeBlock>);
    fireEvent.click(screen.getByText("Copy"));
    expect(navigator.clipboard.writeText).toHaveBeenCalledWith(code);
  });

  it("shows 'Copied' after clicking copy", () => {
    render(<CodeBlock language="python">{code}</CodeBlock>);
    fireEvent.click(screen.getByText("Copy"));
    expect(screen.getByText("Copied")).toBeInTheDocument();
  });

  it("renders with correct language class", () => {
    const { container } = render(
      <CodeBlock language="javascript">{"const x = 1;"}</CodeBlock>
    );
    const codeEl = container.querySelector("code");
    expect(codeEl?.className).toContain("language-javascript");
  });
});
