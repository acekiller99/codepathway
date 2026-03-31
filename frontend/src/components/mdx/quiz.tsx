"use client";

import { useState } from "react";
import { CheckCircle, XCircle, ArrowRight, RotateCcw } from "lucide-react";

interface QuizQuestion {
  type: "multiple_choice" | "true_false" | "code_output" | "drag_drop_order";
  question: string;
  options?: string[];
  items?: string[];
  correct: number | boolean | string[];
  explanation?: string;
}

interface QuizProps {
  questions: QuizQuestion[];
  title?: string;
}

export function Quiz({ questions, title = "Quick Quiz" }: QuizProps) {
  const [current, setCurrent] = useState(0);
  const [selected, setSelected] = useState<number | boolean | null>(null);
  const [answered, setAnswered] = useState(false);
  const [score, setScore] = useState(0);
  const [finished, setFinished] = useState(false);

  const q = questions[current];
  if (!q) return null;

  const isCorrect = () => {
    if (q.type === "true_false") return selected === q.correct;
    if (q.type === "multiple_choice" || q.type === "code_output") return selected === q.correct;
    return false;
  };

  const handleAnswer = () => {
    setAnswered(true);
    if (isCorrect()) setScore(score + 1);
  };

  const handleNext = () => {
    if (current + 1 >= questions.length) {
      setFinished(true);
      return;
    }
    setCurrent(current + 1);
    setSelected(null);
    setAnswered(false);
  };

  const handleReset = () => {
    setCurrent(0);
    setSelected(null);
    setAnswered(false);
    setScore(0);
    setFinished(false);
  };

  if (finished) {
    const pct = Math.round((score / questions.length) * 100);
    return (
      <div className="rounded-xl border border-border p-6 my-6 text-center">
        <h3 className="text-xl font-bold mb-2">{title} — Results</h3>
        <div className={`text-4xl font-bold mb-2 ${pct >= 70 ? "text-green-500" : "text-red-500"}`}>
          {pct}%
        </div>
        <p className="text-muted-foreground mb-4">
          {score} of {questions.length} correct
        </p>
        {pct >= 70 ? (
          <p className="text-green-600 font-medium mb-4">Great job! You passed!</p>
        ) : (
          <p className="text-orange-500 font-medium mb-4">Keep learning and try again!</p>
        )}
        <button
          onClick={handleReset}
          className="inline-flex items-center gap-2 rounded-md bg-secondary px-4 py-2 text-sm font-medium hover:bg-accent transition-colors"
        >
          <RotateCcw className="h-4 w-4" />
          Try Again
        </button>
      </div>
    );
  }

  return (
    <div className="rounded-xl border border-border p-6 my-6">
      <div className="flex items-center justify-between mb-4">
        <h3 className="font-bold">{title}</h3>
        <span className="text-sm text-muted-foreground">
          {current + 1} of {questions.length}
        </span>
      </div>

      <p className="font-medium mb-4">{q.question}</p>

      {/* Multiple choice / code output */}
      {(q.type === "multiple_choice" || q.type === "code_output") && q.options && (
        <div className="space-y-2 mb-4">
          {q.options.map((opt, i) => {
            let style = "border border-border bg-background hover:bg-accent";
            if (answered) {
              if (i === q.correct) style = "border-2 border-green-500 bg-green-50 dark:bg-green-950/30";
              else if (i === selected) style = "border-2 border-red-500 bg-red-50 dark:bg-red-950/30";
            } else if (i === selected) {
              style = "border-2 border-brand-500 bg-brand-50 dark:bg-brand-950/30";
            }

            return (
              <button
                key={i}
                onClick={() => !answered && setSelected(i)}
                disabled={answered}
                className={`w-full text-left rounded-lg px-4 py-3 text-sm transition-all ${style}`}
              >
                <span className="font-mono text-xs mr-2 text-muted-foreground">
                  {String.fromCharCode(65 + i)}.
                </span>
                {opt}
                {answered && i === q.correct && <CheckCircle className="inline h-4 w-4 ml-2 text-green-500" />}
                {answered && i === selected && i !== q.correct && <XCircle className="inline h-4 w-4 ml-2 text-red-500" />}
              </button>
            );
          })}
        </div>
      )}

      {/* True/False */}
      {q.type === "true_false" && (
        <div className="flex gap-3 mb-4">
          {[true, false].map((val) => {
            let style = "border border-border bg-background hover:bg-accent";
            if (answered) {
              if (val === q.correct) style = "border-2 border-green-500 bg-green-50 dark:bg-green-950/30";
              else if (val === selected) style = "border-2 border-red-500 bg-red-50 dark:bg-red-950/30";
            } else if (val === selected) {
              style = "border-2 border-brand-500 bg-brand-50 dark:bg-brand-950/30";
            }

            return (
              <button
                key={String(val)}
                onClick={() => !answered && setSelected(val)}
                disabled={answered}
                className={`flex-1 rounded-lg px-4 py-3 text-sm font-medium transition-all ${style}`}
              >
                {val ? "True" : "False"}
              </button>
            );
          })}
        </div>
      )}

      {/* Explanation */}
      {answered && q.explanation && (
        <div className="rounded-lg bg-secondary/50 p-4 text-sm text-muted-foreground mb-4">
          💡 {q.explanation}
        </div>
      )}

      {/* Actions */}
      <div className="flex justify-end gap-2">
        {!answered ? (
          <button
            onClick={handleAnswer}
            disabled={selected === null}
            className="inline-flex items-center gap-1 rounded-md bg-brand-500 px-4 py-2 text-sm font-medium text-white hover:bg-brand-600 disabled:opacity-50 transition-colors"
          >
            Check Answer
          </button>
        ) : (
          <button
            onClick={handleNext}
            className="inline-flex items-center gap-1 rounded-md bg-brand-500 px-4 py-2 text-sm font-medium text-white hover:bg-brand-600 transition-colors"
          >
            {current + 1 >= questions.length ? "See Results" : "Next"}
            <ArrowRight className="h-4 w-4" />
          </button>
        )}
      </div>
    </div>
  );
}
