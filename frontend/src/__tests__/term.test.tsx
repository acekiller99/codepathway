/**
 * Tests for the Term (glossary tooltip) component.
 */
import React from "react";
import { render, screen, fireEvent } from "@testing-library/react";
import { Term } from "@/components/mdx/term";

describe("Term component", () => {
  const definition = "HyperText Transfer Protocol — the web's language";

  it("renders children text", () => {
    render(<Term definition={definition}>HTTP</Term>);
    expect(screen.getByText("HTTP")).toBeInTheDocument();
  });

  it("does not show tooltip by default", () => {
    render(<Term definition={definition}>HTTP</Term>);
    expect(screen.queryByText(definition)).not.toBeInTheDocument();
  });

  it("shows tooltip on hover", () => {
    render(<Term definition={definition}>HTTP</Term>);
    fireEvent.mouseEnter(screen.getByText("HTTP"));
    expect(screen.getByText(definition)).toBeInTheDocument();
  });

  it("hides tooltip on mouse leave", () => {
    render(<Term definition={definition}>HTTP</Term>);
    const term = screen.getByText("HTTP");
    fireEvent.mouseEnter(term);
    expect(screen.getByText(definition)).toBeInTheDocument();
    fireEvent.mouseLeave(term);
    expect(screen.queryByText(definition)).not.toBeInTheDocument();
  });

  it("toggles tooltip on click", () => {
    render(<Term definition={definition}>HTTP</Term>);
    const term = screen.getByText("HTTP");
    fireEvent.click(term);
    expect(screen.getByText(definition)).toBeInTheDocument();
    fireEvent.click(term);
    expect(screen.queryByText(definition)).not.toBeInTheDocument();
  });

  it("has dashed underline styling", () => {
    render(<Term definition={definition}>HTTP</Term>);
    const term = screen.getByText("HTTP");
    expect(term.className).toContain("border-dashed");
  });
});
