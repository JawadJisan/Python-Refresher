"use client";

import LZString from "lz-string";
import { useCallback, useMemo, useState, useSyncExternalStore } from "react";
import { drafts, useDrafts } from "@/lib/progress";
import { preloadPython, runnerStore, runPython, stop } from "@/lib/python/runner";
import type { Runtime, SourceFile } from "@/lib/types";
import CopyButton from "./CopyButton";
import Editor from "./Editor";
import OutputPanel, { appendChunk, type Chunk } from "./OutputPanel";

export interface CodeRunnerProps {
  files: SourceFile[];
  /** File to execute (defaults to the first file) */
  entry?: string;
  runtime?: Runtime;
  packages?: string[];
  /** Shell command shown for runtime "local", e.g. "uv run path/to/file.py" */
  localCommand?: string;
  /** Persist edits in localStorage under this key */
  draftKey?: string;
  /** Pre-filled stdin lines */
  stdin?: string;
  /** Show the "Open in playground" share action */
  shareable?: boolean;
  /** Taller layout for the playground page */
  size?: "normal" | "large";
  /** Called whenever the user edits a file */
  onFilesChange?: (files: SourceFile[]) => void;
}

const usesInput = (files: SourceFile[]) =>
  files.some((f) => /\binput\s*\(/.test(f.code.replace(/#.*$/gm, "")));

export function playgroundUrl(code: string, stdin = ""): string {
  const params = new URLSearchParams({ code: LZString.compressToEncodedURIComponent(code) });
  if (stdin) params.set("stdin", LZString.compressToEncodedURIComponent(stdin));
  return `/playground#${params.toString()}`;
}

export default function CodeRunner({
  files: initialFiles,
  entry,
  runtime = "browser",
  packages = [],
  localCommand,
  draftKey,
  stdin: initialStdin = "",
  shareable = true,
  size = "normal",
  onFilesChange,
}: CodeRunnerProps) {
  // Unsaved edits (when there's no draftKey); saved drafts come from localStorage
  const [edits, setEdits] = useState<Record<string, string>>({});
  const draftKeys = useMemo(() => initialFiles.map((f) => `${draftKey}:${f.path}`), [initialFiles, draftKey]);
  const saved = useDrafts(draftKey ? draftKeys : []);
  const files = useMemo(
    () => initialFiles.map((f, i) => ({ ...f, code: edits[f.path] ?? saved[i] ?? f.code })),
    [initialFiles, edits, saved],
  );
  const [activePath, setActivePath] = useState(entry ?? initialFiles[0]?.path ?? "main.py");
  const [chunks, setChunks] = useState<Chunk[]>([]);
  const [status, setStatus] = useState("");
  const [running, setRunning] = useState(false);
  const [stdin, setStdin] = useState(initialStdin);
  const [showStdin, setShowStdin] = useState(Boolean(initialStdin) || usesInput(initialFiles));
  const runner = useSyncExternalStore(runnerStore.subscribe, runnerStore.getSnapshot, runnerStore.getServerSnapshot);

  const active = files.find((f) => f.path === activePath) ?? files[0];
  const entryPath = entry ?? files[0]?.path;
  // Tab label: the path relative to the entry's folder, so store/__init__.py stays distinguishable
  const baseDir = entryPath ? entryPath.slice(0, entryPath.lastIndexOf("/") + 1) : "";
  const label = (p: string) => (baseDir && p.startsWith(baseDir) ? p.slice(baseDir.length) : p.split("/").pop());
  const edited = files.some((f, i) => f.code !== initialFiles[i].code);

  const onChange = (code: string) => {
    const next = files.map((f) => (f.path === active.path ? { ...f, code } : f));
    if (draftKey) drafts.set(`${draftKey}:${active.path}`, code);
    else setEdits((prev) => ({ ...prev, [active.path]: code }));
    onFilesChange?.(next);
  };

  const run = useCallback(async () => {
    setChunks([]);
    setRunning(true);
    setStatus(runner.ready ? "" : "Starting Python…");
    const result = await runPython(
      {
        files: Object.fromEntries(files.map((f) => [f.path, f.code])),
        entry: entryPath,
        stdin,
        packages,
      },
      {
        onStdout: (t) => setChunks((c) => appendChunk(c, "stdout", t)),
        onStderr: (t) => setChunks((c) => appendChunk(c, "stderr", t)),
        onStatus: (t) => setStatus(t),
      },
    );
    setStatus("");
    setRunning(false);
    setChunks((c) => (c.length === 0 && result.ok ? [{ stream: "info", text: "(ran with no output)" }] : c));
  }, [files, entryPath, stdin, packages, runner.ready]);

  const reset = () => {
    setEdits({});
    setChunks([]);
    if (draftKey) initialFiles.forEach((f) => drafts.clear(`${draftKey}:${f.path}`));
  };

  const shareHref = playgroundUrl(active?.code ?? "", stdin);
  const isLocal = runtime === "local";
  const tall = size === "large";

  return (
    <div className="not-prose my-6 overflow-hidden rounded-2xl border border-code-line bg-code text-code-fg shadow-[0_1px_0_rgba(0,0,0,0.04),0_12px_32px_-16px_rgba(36,28,42,0.45)]">
      {/* Header: file tabs */}
      <div className="flex items-center gap-1 border-b border-code-line bg-code-2 px-3 py-2 font-mono text-[0.8rem]">
        <span className="mr-1 select-none text-code-muted" aria-hidden>
          &gt;_
        </span>
        {files.map((f) => (
          <button
            key={f.path}
            title={f.path}
            type="button"
            onClick={() => setActivePath(f.path)}
            className={`rounded-md px-2 py-0.5 transition ${
              f.path === active?.path ? "bg-code text-code-fg" : "text-code-muted hover:text-code-fg"
            }`}
          >
            {label(f.path)}
          </button>
        ))}
        {isLocal && (
          <span className="ml-auto rounded-full border border-yellow/40 px-2 py-0.5 text-[0.7rem] text-yellow">
            run locally
          </span>
        )}
      </div>

      <div className={`grid ${isLocal ? "" : "md:grid-cols-[minmax(0,1.35fr)_minmax(0,1fr)]"}`}>
        <div className={isLocal ? "" : "md:border-r md:border-code-line"}>
          <Editor
            value={active?.code ?? ""}
            onChange={onChange}
            onSubmit={isLocal ? undefined : run}
            readOnly={isLocal}
            minHeight={tall ? "24rem" : "6rem"}
            maxHeight={tall ? "70vh" : "30rem"}
          />
        </div>
        {!isLocal && (
          <div className="flex min-h-[8rem] flex-col border-t border-code-line md:border-t-0">
            <div className="flex items-center justify-between border-b border-code-line bg-code-2 px-4 py-2 text-[0.75rem] font-semibold uppercase tracking-wider text-code-muted">
              <span>Output</span>
              {chunks.length > 0 && (
                <button type="button" className="normal-case tracking-normal hover:text-code-fg" onClick={() => setChunks([])}>
                  clear
                </button>
              )}
            </div>
            <OutputPanel chunks={chunks} status={status} className={tall ? "max-h-[60vh] flex-1" : "max-h-80 flex-1"} />
            {showStdin && (
              <div className="border-t border-code-line">
                <label className="block px-4 pt-2 text-[0.7rem] font-semibold uppercase tracking-wider text-code-muted">
                  stdin: one line per input() call
                </label>
                <textarea
                  value={stdin}
                  onChange={(e) => setStdin(e.target.value)}
                  rows={2}
                  spellCheck={false}
                  className="w-full resize-y bg-transparent px-4 pb-2 font-mono text-[0.82rem] text-code-fg outline-none placeholder:text-code-muted"
                  placeholder={"Ada\n36"}
                />
              </div>
            )}
          </div>
        )}
      </div>

      {/* Footer: actions */}
      <div className="flex flex-wrap items-center gap-2 border-t border-code-line bg-code-2/60 px-3 py-2.5">
        {isLocal ? (
          localCommand && (
            <div className="flex min-w-0 flex-1 items-center gap-2 font-mono text-[0.8rem] text-code-muted">
              <span className="truncate">$ {localCommand}</span>
              <CopyButton text={localCommand} label="Copy command" dark />
            </div>
          )
        ) : (
          <>
            {running ? (
              <button type="button" onClick={stop} className="btn-dark border-[#ff9b8f]/50 text-[#ffb3aa]">
                ■ Stop
              </button>
            ) : (
              <button
                type="button"
                onClick={run}
                onPointerEnter={preloadPython}
                onFocus={preloadPython}
                className="rounded-lg bg-accent px-4 py-1.5 text-sm font-semibold text-accent-ink transition hover:bg-accent-strong"
              >
                ▷ Run
              </button>
            )}
            {edited && (
              <button type="button" onClick={reset} className="btn-dark">
                ↺ Reset
              </button>
            )}
            <button type="button" onClick={() => setShowStdin((s) => !s)} className="btn-dark">
              {showStdin ? "Hide stdin" : "stdin"}
            </button>
            <span className="ml-auto hidden text-[0.72rem] text-code-muted sm:inline">Ctrl/⌘ + Enter to run</span>
          </>
        )}
        {shareable && !isLocal && (
          <a href={shareHref} target="_blank" rel="noreferrer" className="btn-dark">
            ↗ Playground
          </a>
        )}
      </div>
    </div>
  );
}
