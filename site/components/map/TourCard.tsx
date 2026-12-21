"use client";

import Link from "next/link";
import type { ConceptGraph } from "@/lib/concept-graph";
import Inline from "@/components/Inline";

/** Good first targets: each is a long, useful path through the course. */
export const SUGGESTED_TARGETS = [
  "advanced/decorators",
  "advanced/iterators-and-generators",
  "oop/classes-and-objects",
  "files-time/json",
  "collections/comprehensions",
  "concurrency-web/json-apis",
  "testing/fixtures-and-mocking",
];

interface TourCardProps {
  graph: ConceptGraph;
  target: string;
  steps: string[];
  index: number;
  playing: boolean;
  onTarget: (id: string) => void;
  onStep: (index: number) => void;
  onPlay: (playing: boolean) => void;
  ref?: React.Ref<HTMLDivElement>;
}

export default function TourCard({ graph, target, steps, index, playing, onTarget, onStep, onPlay, ref }: TourCardProps) {
  const id = steps[index];
  const c = graph.get(id);
  const mod = graph.moduleOf(id);
  const option = (cid: string) => (
    <option key={cid} value={cid}>
      {graph.get(cid).title} ({graph.ancestors(cid).size + 1} steps)
    </option>
  );
  const suggested = SUGGESTED_TARGETS.filter((t) => graph.byId.has(t));
  const atEnd = index >= steps.length - 1;

  return (
    <div ref={ref} className="cm-tour">
      <label className="flex flex-wrap items-center gap-2 text-sm font-semibold">
        Path to
        <select value={target} onChange={(e) => onTarget(e.target.value)} className="cm-select">
          <optgroup label="Suggested">{suggested.map(option)}</optgroup>
          {graph.modules.map((m) => (
            <optgroup key={m.id} label={`${m.code} · ${m.title}`}>
              {graph.moduleById.get(m.id)!.concepts.map((x) => option(x.id))}
            </optgroup>
          ))}
        </select>
      </label>

      <div className="cm-tsegs" role="group" aria-label="Tour steps">
        {steps.map((s, j) => (
          <button
            key={s}
            type="button"
            className={j < index ? "cm-seg-done" : j === index ? "cm-seg-now" : ""}
            aria-label={`Step ${j + 1}: ${graph.get(s).title}`}
            aria-current={j === index ? "step" : undefined}
            onClick={() => {
              onPlay(false);
              onStep(j);
            }}
          />
        ))}
      </div>

      <div aria-live="polite">
        <p className="text-xs font-semibold text-muted">
          Step {index + 1} of {steps.length} · {mod.code} {mod.title}
        </p>
        <h3 className="mt-1 font-display text-xl font-bold">{c.title}</h3>
        <p className="cm-tour-summary">
          <Inline text={c.summary} />
        </p>
      </div>
      {c.code && <pre className="cm-tour-code">{c.code.split("\n").slice(0, 5).join("\n")}</pre>}

      <div className="mt-3 flex flex-wrap items-center gap-2">
        <button type="button" className="btn h-10" onClick={() => { onPlay(false); onStep(index - 1); }} disabled={index === 0}>
          ← Back
        </button>
        <button type="button" className="cm-btn-yellow h-10" onClick={() => (atEnd && !playing ? (onStep(0), onPlay(true)) : onPlay(!playing))}>
          {playing ? "❚❚ Pause" : atEnd ? "↺ Replay" : "▶ Play"}
        </button>
        <button type="button" className="btn h-10" onClick={() => { onPlay(false); onStep(index + 1); }} disabled={atEnd}>
          Next →
        </button>
        <Link href={c.lesson} className="ml-auto text-sm font-semibold text-accent hover:underline">
          Open lesson
        </Link>
      </div>
    </div>
  );
}
