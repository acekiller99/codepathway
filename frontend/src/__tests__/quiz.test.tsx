/**
 * Tests for the Quiz component.
 */
import React from "react";
import { render, screen, fireEvent } from "@testing-library/react";
import { Quiz } from "@/components/mdx/quiz";

const sampleQuestions = [
  {
    type: "multiple_choice" as const,
    question: "What does GET do?",
    options: ["Create data", "Read data", "Delete data", "Update data"],
    correct: 1,
    explanation: "GET retrieves data from a server.",
  },
  {
    type: "true_false" as const,
    question: "HTTP stands for HyperText Transfer Protocol",
    correct: true,
    explanation: "That is the correct full form.",
  },
];

describe("Quiz component", () => {
  it("renders the quiz title", () => {
    render(<Quiz questions={sampleQuestions} title="HTTP Quiz" />);
    expect(screen.getByText("HTTP Quiz")).toBeInTheDocument();
  });

  it("renders the first question", () => {
    render(<Quiz questions={sampleQuestions} />);
    expect(screen.getByText("What does GET do?")).toBeInTheDocument();
  });

  it("renders multiple choice options", () => {
    render(<Quiz questions={sampleQuestions} />);
    expect(screen.getByText("Create data")).toBeInTheDocument();
    expect(screen.getByText("Read data")).toBeInTheDocument();
    expect(screen.getByText("Delete data")).toBeInTheDocument();
    expect(screen.getByText("Update data")).toBeInTheDocument();
  });

  it("shows question counter", () => {
    render(<Quiz questions={sampleQuestions} />);
    expect(screen.getByText(/1\s*of\s*2/i)).toBeInTheDocument();
  });

  it("shows Check Answer button", () => {
    render(<Quiz questions={sampleQuestions} />);
    expect(screen.getByText(/check answer/i)).toBeInTheDocument();
  });

  it("renders with default title when none provided", () => {
    render(<Quiz questions={sampleQuestions} />);
    expect(screen.getByText("Quick Quiz")).toBeInTheDocument();
  });
});
