"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { STATUS_LABELS, type ConceptGraph, type Status } from "@/lib/concept-graph";
import { defaultRippleSource } from "@/lib/multiverse-layout";
import { progress } from "@/lib/progress";
import { runPython, stop } from "@/lib/python/runner";
import { playgroundUrl } from "@/components/CodeRunner";
import CopyButton from "@/components/CopyButton";
import Inline from "@/components/Inline";
import OutputPanel, { appendChunk, type Chunk } from "@/components/OutputPanel";
import ConceptDemo from "./demos";

const usesInput = (code: string) => /\binput\s*\(/.test(code.replace(/#.*$/gm, ""));

/** A small status dot: filled = done, half = learning, ring = not started. */
export function StatusDot({ color, status }: { color: string; status: Status }) {
  const background =
    status === 2 ? color : status === 1 ? `linear-gradient(0deg, ${color} 50%, transparent 50%)` : "transparent";
  return <i className="cm-dot" style={{ color, background }} aria-hidden />;
}

interface PanelProps {
  graph: ConceptGraph;
  id: string | null;
  statusOf: (id: string) => Status;
  codeHtml: Record<string, string>;
  onClose: () => void;
  onGo: (id: string) => void;
  onShowPath: (id: string) => void;
  onPlayTour: (id: string) => void;
  /** Multiverse view only: light up everything this concept powers */
  onRipple?: (id: string) => void;
  /** Multiverse view only: fly the path from Variables (the first concept) to this one */
  onJourney?: (from: string, to: string) => void;
}

export default function ConceptPanel({ id, ...rest }: PanelProps) {
  // Keyed by id so the output, stdin and demo state reset for each concept
  return (
    <aside className={`cm-panel ${id ? "cm-open" : ""}`} aria-label="Concept details" aria-hidden={!id} inert={!id}>
      {id && <PanelBody key={id} id={id} {...rest} />}
    </aside>
  );
}

function PanelBody({ graph, id, statusOf, codeHtml, onClose, onGo, onShowPath, onPlayTour, onRipple, onJourney }: PanelProps & { id: string }) {
  const c = graph.get(id);
  const mod = graph.moduleOf(id);
  const status = statusOf(id);
  const unlocks = graph.unlocks(id);
  const steps = graph.ancestors(id).size;
  const journeyFrom = defaultRippleSource(graph);
  const journeyLength = onJourney ? graph.pathBetween(journeyFrom, id).length : 0;
  const closeRef = useRef<HTMLButtonElement>(null);
  const [chunks, setChunks] = useState<Chunk[]>([]);
  const [runStatus, setRunStatus] = useState("");
  const [running, setRunning] = useState(false);
  const needsStdin = usesInput(c.code);
  const [stdin, setStdin] = useState("");

  useEffect(() => {
    closeRef.current?.focus({ preventScroll: true });
  }, []);

  const run = async () => {
    setChunks([]);
    setRunning(true);
    setRunStatus("Starting Python… (about 10 MB the first time, then cached)");
    const result = await runPython(
      { files: { "main.py": c.code, ...(c.files ?? {}) }, entry: "main.py", stdin, packages: c.packages },
      {
        onStdout: (t) => {
          setRunStatus("");
          setChunks((x) => appendChunk(x, "stdout", t));
        },
        onStderr: (t) => {
          setRunStatus("");
          setChunks((x) => appendChunk(x, "stderr", t));
        },
        onStatus: (t) => setRunStatus(t),
      },
    );
    setRunStatus("");
    setRunning(false);
    setChunks((x) => (x.length === 0 && result.ok ? [{ stream: "info", text: "(ran with no output)" }] : x));
  };

  const chip = (cid: string) => {
    const other = graph.get(cid);
    return (
      <button key={cid} type="button" className="cm-chip" onClick={() => onGo(cid)}>
        <StatusDot color={graph.colorOf(cid)} status={statusOf(cid)} />
        {other.title}
      </button>
    );
  };

  return (
    <div className="cm-panel-in">
      <button ref={closeRef} type="button" className="cm-close" onClick={onClose} aria-label="Close concept details">
        ×
      </button>
      <p className="cm-mtag">
        <span className="cm-mdot" style={{ background: mod.color }} aria-hidden />
        {mod.code} · {mod.title}
      </p>
      <h2 className="mt-1 font-display text-[1.75rem] font-bold leading-tight tracking-tight">{c.title}</h2>
      <p className="mt-2 text-[0.97rem] text-muted">
        <Inline text={c.summary} />
      </p>

      <div className="cm-seg" role="group" aria-label="Your status">
        {STATUS_LABELS.map((label, i) => (
          <button key={label} type="button" aria-pressed={status === i} onClick={() => progress.setStatus(id, i as Status)}>
            {label}
          </button>
        ))}
      </div>

      <div className="cm-links">
        <Link href={c.lesson} className="btn-primary">
          Open lesson →
        </Link>
        {c.quiz && (
          <Link href={c.quiz} className="btn">
            Take the quiz
          </Link>
        )}
      </div>

      <h3 className="cm-lbl">Example</h3>
      <div className="cm-codebox">
        {c.files && (
          <p className="cm-codebox-files">
            main.py + {Object.keys(c.files).join(", ")}
          </p>
        )}
        {codeHtml[id] ? (
          <div className="code-block cm-code" dangerouslySetInnerHTML={{ __html: codeHtml[id] }} />
        ) : (
          <pre className="cm-code">{c.code}</pre>
        )}
        {needsStdin && c.runnable && (
          <label className="block border-t border-code-line px-4 pt-2 text-[0.7rem] font-semibold uppercase tracking-wider text-code-muted">
            stdin: one line per input() call
            <textarea
              value={stdin}
              onChange={(e) => setStdin(e.target.value)}
              rows={2}
              spellCheck={false}
              className="mt-1 block w-full resize-y bg-transparent pb-2 font-mono text-[0.82rem] normal-case tracking-normal text-code-fg outline-none"
            />
          </label>
        )}
        <div className="cm-codebox-row">
          {c.runnable ? (
            running ? (
              <button type="button" className="btn-dark border-[#ff9b8f]/50 text-[#ffb3aa]" onClick={stop}>
                ■ Stop
              </button>
            ) : (
              <button type="button" className="cm-btn-yellow" onClick={run}>
                ▷ Run
              </button>
            )
          ) : (
            <span className="text-[0.8rem] text-code-muted">Runs on your machine, not in the browser</span>
          )}
          <CopyButton text={c.code} dark />
          {c.runnable && !c.files && (
            <a href={playgroundUrl(c.code)} target="_blank" rel="noreferrer" className="btn-dark">
              ↗ Playground
            </a>
          )}
        </div>
        {(chunks.length > 0 || runStatus) && <OutputPanel chunks={chunks} status={runStatus} className="max-h-60 border-t border-code-line" />}
      </div>

      {c.demo && <ConceptDemo name={c.demo} />}

      <h3 className="cm-lbl">Learn first</h3>
      <div>{c.prerequisites.length ? c.prerequisites.map(chip) : <span className="text-sm text-muted">Nothing. Start here.</span>}</div>
      <h3 className="cm-lbl">Unlocks</h3>
      <div>{unlocks.length ? unlocks.map((u) => chip(u.id)) : <span className="text-sm text-muted">The end of this branch, for now.</span>}</div>

      <div className="mt-5 grid gap-2">
        <button type="button" className="cm-btn-yellow cm-wide" onClick={() => onShowPath(id)} disabled={steps === 0}>
          {steps === 0 ? "No prerequisites: nothing to highlight" : `Show path to ${c.title} (${steps} step${steps === 1 ? "" : "s"} before it)`}
        </button>
        <button type="button" className="btn cm-wide justify-center" onClick={() => onPlayTour(id)}>
          Play this path as a tour
        </button>
        {onRipple && (
          <button type="button" className="btn cm-wide justify-center" onClick={() => onRipple(id)} disabled={unlocks.length === 0}>
            {unlocks.length === 0 ? "Nothing builds on this yet" : `◎ Ripple: what ${c.title} powers`}
          </button>
        )}
        {onJourney && journeyFrom !== id && journeyLength > 1 && (
          <button type="button" className="btn cm-wide justify-center" onClick={() => onJourney(journeyFrom, id)}>
            ✦ Fly here from {graph.get(journeyFrom).title} ({journeyLength} stops)
          </button>
        )}
      </div>
    </div>
  );
}
