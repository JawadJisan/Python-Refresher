"use client";

import { type ReactNode, useCallback, useMemo, useState } from "react";
import { drafts, progress, useDrafts, useProgress } from "@/lib/progress";
import { preloadPython, runPython, stop, testPython, type TestResult } from "@/lib/python/runner";
import type { Exercise, SourceFile } from "@/lib/types";
import CopyButton from "./CopyButton";
import Editor from "./Editor";
import OutputPanel, { appendChunk, type Chunk } from "./OutputPanel";

interface Props {
  itemId: string;
  exercise: Pick<Exercise, "name" | "number" | "title" | "starter" | "solution" | "test">;
  prompt: ReactNode;
  helperSource: string;
  totalExercises: number;
  hasQuiz: boolean;
  /** Folder names used inside the sandbox; mirrors the repo layout so load_exercise works */
  starterDir?: string;
  testFileName?: string;
  /** More editable starter files (multi-file projects), paths relative to starterDir */
  extraFiles?: SourceFile[];
  /** Solutions for extraFiles, shown on reveal */
  extraSolutions?: SourceFile[];
  /** Every test file (multi-file projects); the whole tests/ folder is run */
  tests?: SourceFile[];
  /** Pyodide packages the code needs (from lesson frontmatter) */
  packages?: string[];
  /** File that Run executes, relative to starterDir (default: the main file) */
  runEntry?: string;
  /** Set when the tests need a local Python (threads, real servers, GUI): shows this command instead of Check */
  localCommand?: string;
}

export default function ExerciseCard({
  itemId,
  exercise,
  prompt,
  helperSource,
  totalExercises,
  hasQuiz,
  starterDir = "exercises",
  testFileName,
  extraFiles = [],
  extraSolutions = [],
  tests,
  packages = [],
  runEntry,
  localCommand,
}: Props) {
  const mainPath = `${exercise.name}.py`;
  const starters = useMemo(() => [{ path: mainPath, code: exercise.starter }, ...extraFiles], [mainPath, exercise.starter, extraFiles]);
  // The main file keeps its original draft key so saved work survives this change
  const keys = useMemo(
    () => starters.map((f, i) => (i === 0 ? `${itemId}:${exercise.name}` : `${itemId}:${f.path}`)),
    [starters, itemId, exercise.name],
  );
  const saved = useDrafts(keys);
  const current = starters.map((f, i) => saved[i] ?? f.code);
  const [active, setActive] = useState(0);
  const code = current[active];
  const [chunks, setChunks] = useState<Chunk[]>([]);
  const [status, setStatus] = useState("");
  const [busy, setBusy] = useState<"run" | "test" | null>(null);
  const [results, setResults] = useState<TestResult[] | null>(null);
  const [revealStep, setRevealStep] = useState<0 | 1 | 2>(0);
  const state = useProgress();
  const passedBefore = Boolean(state.items[itemId]?.exercises?.[exercise.name]);

  const onChange = (value: string) => drafts.set(keys[active], value);

  const testFiles = tests ?? [{ path: testFileName ?? `test_${exercise.name}.py`, code: exercise.test }];
  const testPath = tests ? "lesson/tests" : `lesson/tests/${testFiles[0].path}`;
  const currentKey = current.join("\u0000");

  const files = useCallback(() => {
    const out: Record<string, string> = { "pyrefresh_testing/__init__.py": helperSource };
    starters.forEach((f, i) => (out[`lesson/${starterDir}/${f.path}`] = current[i]));
    for (const t of testFiles) out[`lesson/tests/${t.path}`] = t.code;
    return out;
    // currentKey stands in for `current`; testFiles is derived from props
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [helperSource, starterDir, starters, currentKey, tests, exercise.test, testFileName]);

  const handlers = {
    onStdout: (t: string) => setChunks((c) => appendChunk(c, "stdout", t)),
    onStderr: (t: string) => setChunks((c) => appendChunk(c, "stderr", t)),
    onStatus: (t: string) => setStatus(t),
  };

  const run = async () => {
    setBusy("run");
    setResults(null);
    setChunks([]);
    const result = await runPython({ files: files(), entry: `lesson/${starterDir}/${runEntry ?? mainPath}`, packages }, handlers);
    setChunks((c) =>
      c.length === 0 && result.ok
        ? [{ stream: "info", text: "Your code ran without errors and printed nothing.\nPress Check to run the tests." }]
        : c,
    );
    setStatus("");
    setBusy(null);
  };

  const check = async () => {
    setBusy("test");
    setChunks([]);
    setResults(null);
    const result = await testPython({ files: files(), testPath, packages }, handlers);
    setStatus("");
    setBusy(null);
    if (result.results) {
      setResults(result.results);
      if (result.ok && result.results.length > 0) {
        progress.markExercise(itemId, exercise.name, true, totalExercises, hasQuiz);
      }
    }
  };

  const reset = () => {
    keys.forEach((k) => drafts.clear(k));
    setResults(null);
    setChunks([]);
  };

  const passed = results?.filter((r) => r.outcome === "passed").length ?? 0;
  const allPassed = results !== null && results.length > 0 && passed === results.length;

  return (
    <section id={`ex-${exercise.number}`} className="card my-8 scroll-mt-24 overflow-hidden">
      <header className="flex flex-wrap items-baseline gap-x-3 gap-y-1 border-b border-line px-5 py-4">
        <span className="eyebrow">Exercise {exercise.number}</span>
        <h3 className="font-display text-xl font-bold tracking-tight">{exercise.title}</h3>
        {(passedBefore || allPassed) && (
          <span className="ml-auto rounded-full bg-ok-soft px-2.5 py-0.5 text-xs font-semibold text-ok">✓ solved</span>
        )}
      </header>

      <div className="prose px-5 py-4 text-[0.98rem]">{prompt}</div>

      <div className="mx-3 mb-3 overflow-hidden rounded-xl border border-code-line bg-code">
        <div className="flex flex-wrap items-center gap-1 border-b border-code-line bg-code-2 px-2 py-1.5 font-mono text-[0.78rem] text-code-muted">
          <span className="px-1">&gt;_</span>
          {starters.length === 1 ? (
            <span>
              {starterDir}/{mainPath}
            </span>
          ) : (
            starters.map((f, i) => (
              <button
                key={f.path}
                type="button"
                onClick={() => setActive(i)}
                className={`rounded-md px-2 py-0.5 transition ${i === active ? "bg-code text-code-fg" : "hover:text-code-fg"}`}
              >
                {f.path}
              </button>
            ))
          )}
        </div>
        <Editor
          key={starters[active].path}
          value={code}
          onChange={onChange}
          onSubmit={localCommand ? undefined : check}
          minHeight="7rem"
          label={`Exercise ${exercise.number} code`}
        />

        <div className="flex flex-wrap items-center gap-2 border-t border-code-line bg-code-2/60 px-3 py-2.5">
          {localCommand ? (
            <span className="flex flex-wrap items-center gap-2 text-[0.8rem] text-code-muted">
              These tests need a local Python. Run:
              <code className="rounded-md bg-black/25 px-2 py-1 text-code-fg">{localCommand}</code>
              <CopyButton text={localCommand} />
            </span>
          ) : busy ? (
            <button type="button" onClick={stop} className="btn-dark text-[#ffb3aa]">
              ■ Stop
            </button>
          ) : (
            <>
              <button
                type="button"
                onClick={check}
                onPointerEnter={preloadPython}
                className="rounded-lg bg-yellow px-4 py-1.5 text-sm font-semibold text-[#2a2110] transition hover:brightness-95"
              >
                ✓ Check
              </button>
              <button type="button" onClick={run} onPointerEnter={preloadPython} className="btn-dark">
                ▷ Run
              </button>
              <button type="button" onClick={reset} className="btn-dark">
                ↺ Reset
              </button>
            </>
          )}
          {!localCommand && <span className="ml-auto text-[0.72rem] text-code-muted">Ctrl/⌘ + Enter checks</span>}
        </div>

        {(chunks.length > 0 || status) && (
          <div className="border-t border-code-line">
            <OutputPanel chunks={chunks} status={status} className="max-h-64" />
          </div>
        )}

        {results && (
          <div className="border-t border-code-line px-4 py-3">
            <p className={`mb-2 text-sm font-semibold ${allPassed ? "text-[#9fe0b4]" : "text-[#ffb3aa]"}`}>
              {results.length === 0
                ? "No tests ran."
                : allPassed
                  ? `All ${results.length} tests passed. Nice work! 🎉`
                  : `${passed} of ${results.length} tests passed`}
            </p>
            <ul className="space-y-1.5">
              {results.map((r, i) => (
                <li key={i} className="text-[0.82rem]">
                  <span className={r.outcome === "passed" ? "text-[#9fe0b4]" : "text-[#ffb3aa]"}>
                    {r.outcome === "passed" ? "✓" : "✗"}
                  </span>{" "}
                  <span className="font-mono text-code-fg">{r.name}</span>
                  {r.message && (
                    <details className="mt-1">
                      <summary className="cursor-pointer text-code-muted">why it failed</summary>
                      <pre className="mt-1 max-h-56 overflow-auto whitespace-pre-wrap rounded-lg bg-black/25 p-3 font-mono text-[0.76rem] leading-relaxed text-code-fg">
                        {r.message}
                      </pre>
                    </details>
                  )}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>

      <footer className="flex flex-wrap items-center gap-2 px-5 pb-4 text-sm">
        {revealStep === 0 && exercise.solution && (
          <button type="button" className="text-muted underline underline-offset-4 hover:text-ink" onClick={() => setRevealStep(1)}>
            Reveal solution
          </button>
        )}
        {revealStep === 1 && (
          <span className="flex flex-wrap items-center gap-2 text-muted">
            Sure? Struggling a bit longer is where the learning happens.
            <button type="button" className="btn" onClick={() => setRevealStep(2)}>
              Show it
            </button>
            <button type="button" className="btn" onClick={() => setRevealStep(0)}>
              Not yet
            </button>
          </span>
        )}
      </footer>
      {revealStep === 2 && (
        <div className="mx-3 mb-4 overflow-hidden rounded-xl border border-code-line bg-code">
          <div className="flex items-center justify-between border-b border-code-line bg-code-2 px-3 py-1.5 font-mono text-[0.78rem] text-code-muted">
            <span>solution: {mainPath}</span>
            <button type="button" className="hover:text-code-fg" onClick={() => setRevealStep(0)}>
              hide
            </button>
          </div>
          <Editor value={exercise.solution} readOnly minHeight="4rem" label="Solution code" />
          {extraSolutions.map((f) => (
            <div key={f.path} className="border-t border-code-line">
              <div className="bg-code-2 px-3 py-1.5 font-mono text-[0.78rem] text-code-muted">solution: {f.path}</div>
              <Editor value={f.code} readOnly minHeight="3rem" label={`Solution ${f.path}`} />
            </div>
          ))}
        </div>
      )}
    </section>
  );
}
