"use client";

import { useState } from "react";
import { progress, useProgress } from "@/lib/progress";
import type { QuizQuestion } from "@/lib/types";
import Inline from "@/components/Inline";

type Answer = number | string | undefined;

const normaliseOutput = (s: string) =>
  s
    .replace(/\r\n/g, "\n")
    .split("\n")
    .map((l) => l.trimEnd())
    .join("\n")
    .trim()
    .replace(/^['"]([\s\S]*)['"]$/, "$1");

function isCorrect(q: QuizQuestion, a: Answer): boolean {
  if (a === undefined || a === "") return false;
  if (q.type === "mcq") return a === q.answer;
  if (q.type === "output") return normaliseOutput(String(a)) === normaliseOutput(q.answer);
  const given = String(a).trim().toLowerCase().replace(/`/g, "");
  return q.answer.some((x) => x.trim().toLowerCase() === given);
}

export default function Quiz({
  itemId,
  questions,
  codeHtml,
  totalExercises,
}: {
  itemId: string;
  questions: QuizQuestion[];
  /** Pre-highlighted code for questions that have a `code` block, by index */
  codeHtml: Record<number, string>;
  totalExercises: number;
}) {
  const [answers, setAnswers] = useState<Answer[]>(() => questions.map(() => undefined));
  const [checked, setChecked] = useState(false);
  const best = useProgress().items[itemId]?.quiz;

  const score = questions.reduce((n, q, i) => n + (isCorrect(q, answers[i]) ? 1 : 0), 0);
  const answeredAll = answers.every((a) => a !== undefined && a !== "");

  const set = (i: number, a: Answer) => {
    if (checked) return;
    setAnswers((prev) => prev.map((x, j) => (j === i ? a : x)));
  };

  const submit = () => {
    setChecked(true);
    progress.saveQuiz(itemId, score, questions.length, totalExercises);
  };

  const retry = () => {
    setAnswers(questions.map(() => undefined));
    setChecked(false);
  };

  return (
    <div className="space-y-4">
      {best && !checked && (
        <p className="text-sm text-muted">
          Your best score: <strong className="text-ink">{best.score}/{best.total}</strong>. Take it again any time.
        </p>
      )}
      <ol className="space-y-4">
        {questions.map((q, i) => {
          const correct = checked && isCorrect(q, answers[i]);
          const wrong = checked && !correct;
          return (
            <li
              key={i}
              className={`card p-5 transition ${correct ? "border-ok/60 bg-ok-soft/40" : wrong ? "border-bad/50 bg-bad-soft/40" : ""}`}
            >
              <p className="mb-3 font-medium">
                <span className="mr-2 font-mono text-sm text-muted">{i + 1}.</span>
                <Inline text={q.q} />
              </p>

              {q.code && (
                <div
                  className="code-block mb-3 overflow-hidden rounded-xl bg-code"
                  dangerouslySetInnerHTML={{ __html: codeHtml[i] ?? "" }}
                />
              )}

              {q.type === "mcq" ? (
                <div className="grid gap-2 sm:grid-cols-2">
                  {q.choices.map((choice, c) => {
                    const selected = answers[i] === c;
                    const isAnswer = checked && c === q.answer;
                    return (
                      <button
                        key={c}
                        type="button"
                        onClick={() => set(i, c)}
                        aria-pressed={selected}
                        className={`rounded-xl border px-3.5 py-2.5 text-left text-[0.95rem] transition ${
                          isAnswer
                            ? "border-ok bg-ok-soft"
                            : selected && checked
                              ? "border-bad bg-bad-soft"
                              : selected
                                ? "border-accent bg-accent-soft"
                                : "border-line bg-surface hover:border-ink/30"
                        }`}
                      >
                        <Inline text={choice} />
                      </button>
                    );
                  })}
                </div>
              ) : q.type === "output" ? (
                <textarea
                  rows={Math.max(1, q.answer.split("\n").length)}
                  value={String(answers[i] ?? "")}
                  onChange={(e) => set(i, e.target.value)}
                  readOnly={checked}
                  placeholder="Type the exact output…"
                  spellCheck={false}
                  className="w-full resize-y rounded-xl border border-line bg-surface px-3.5 py-2.5 font-mono text-[0.9rem] outline-none focus:border-accent"
                />
              ) : (
                <input
                  value={String(answers[i] ?? "")}
                  onChange={(e) => set(i, e.target.value)}
                  readOnly={checked}
                  placeholder="Your answer"
                  spellCheck={false}
                  className="w-full rounded-xl border border-line bg-surface px-3.5 py-2.5 font-mono text-[0.9rem] outline-none focus:border-accent"
                />
              )}

              {checked && (
                <div className="mt-3 text-[0.93rem]">
                  <p className={`font-semibold ${correct ? "text-ok" : "text-bad"}`}>
                    {correct ? "✓ Correct" : "✗ Not quite"}
                    {!correct && q.type !== "mcq" && (
                      <>
                        {": answer: "}
                        <code className="whitespace-pre-wrap rounded-md bg-surface-2 px-1.5 py-0.5 font-mono text-ink">
                          {q.type === "short" ? q.answer[0] : q.answer}
                        </code>
                      </>
                    )}
                  </p>
                  <p className="mt-1 text-muted">
                    <Inline text={q.explain} />
                  </p>
                </div>
              )}
            </li>
          );
        })}
      </ol>

      <div className="flex flex-wrap items-center gap-3">
        {!checked ? (
          <button type="button" className="btn-primary" onClick={submit} disabled={!answeredAll}>
            Check answers
          </button>
        ) : (
          <>
            <p className="font-display text-xl font-bold">
              {score}/{questions.length}{" "}
              <span className="text-base font-normal text-muted">
                {score === questions.length ? "Perfect recall!" : score >= questions.length * 0.7 ? "Solid." : "Re-read the lesson and try again."}
              </span>
            </p>
            <button type="button" className="btn" onClick={retry}>
              Try again
            </button>
          </>
        )}
        {!checked && !answeredAll && <span className="text-sm text-muted">Answer every question to check.</span>}
      </div>
    </div>
  );
}
