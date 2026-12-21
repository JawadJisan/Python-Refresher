"use client";

// The full view's HTML on top of the canvas: the journey / ripple toolbar and the caption card.
import Link from "next/link";
import type { ConceptGraph } from "@/lib/concept-graph";
import type { Journey } from "@/lib/multiverse-layout";
import Inline from "@/components/Inline";

export interface JourneyState {
  key: string;
  label: string;
  steps: string[];
  index: number;
  playing: boolean;
}

export interface RippleState {
  source: string;
  depth: Map<string, number>;
  t0: number;
}

interface BarProps {
  journeys: Journey[];
  rippleSource: string;
  graph: ConceptGraph;
  activeKey: string | null;
  onJourney: (j: Journey) => void;
  onRipple: (id: string) => void;
  onHome: () => void;
}

export function MultiverseBar({ journeys, rippleSource, graph, activeKey, onJourney, onRipple, onHome }: BarProps) {
  return (
    <div className="mv-bar" role="toolbar" aria-label="Multiverse journeys">
      {journeys.map((j) => (
        <button key={j.key} type="button" aria-pressed={activeKey === j.key} title={j.note} onClick={() => onJourney(j)}>
          ✦ {j.label}
        </button>
      ))}
      {rippleSource && (
        <button type="button" aria-pressed={activeKey === "ripple"} onClick={() => onRipple(rippleSource)}>
          ◎ Ripple from {graph.get(rippleSource).title}
        </button>
      )}
      <button type="button" onClick={onHome}>
        ⌂ Whole universe
      </button>
    </div>
  );
}

interface JourneyCardProps {
  graph: ConceptGraph;
  journey: JourneyState;
  onStep: (index: number) => void;
  onPlay: (playing: boolean) => void;
  onEnd: () => void;
  ref?: React.Ref<HTMLDivElement>;
}

export function JourneyCard({ graph, journey, onStep, onPlay, onEnd, ref }: JourneyCardProps) {
  const { steps, index, playing } = journey;
  const id = steps[index];
  const c = graph.get(id);
  const mod = graph.moduleOf(id);
  const before = c.prerequisites.filter((p) => graph.byId.has(p)).map((p) => graph.get(p).title);
  const atEnd = index >= steps.length - 1;
  return (
    <div ref={ref} className="cm-tour mv-card">
      <p className="flex items-center justify-between gap-2 text-sm font-semibold">
        <span>✦ {journey.label}</span>
        <button type="button" className="mv-x" onClick={onEnd} aria-label="End the journey">
          ✕
        </button>
      </p>
      <div className="cm-tsegs" role="group" aria-label="Journey steps">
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
        {before.length > 0 && <p className="mt-1 text-xs text-muted">Built on {before.join(", ")}</p>}
        <p className="cm-tour-summary">
          <Inline text={c.summary} />
        </p>
      </div>
      <div className="mt-3 flex flex-wrap items-center gap-2">
        <button type="button" className="btn h-10" onClick={() => (onPlay(false), onStep(index - 1))} disabled={index === 0}>
          ← Back
        </button>
        <button type="button" className="cm-btn-yellow h-10" onClick={() => (atEnd && !playing ? (onStep(0), onPlay(true)) : onPlay(!playing))}>
          {playing ? "❚❚ Pause" : atEnd ? "↺ Replay" : "▶ Play"}
        </button>
        <button type="button" className="btn h-10" onClick={() => (onPlay(false), onStep(index + 1))} disabled={atEnd}>
          Next →
        </button>
        <Link href={c.lesson} className="ml-auto text-sm font-semibold text-accent hover:underline">
          Open lesson
        </Link>
      </div>
    </div>
  );
}

export function RippleCard({ graph, ripple, onEnd }: { graph: ConceptGraph; ripple: RippleState; onEnd: () => void }) {
  const powered = ripple.depth.size - 1;
  const waves = Math.max(0, ...ripple.depth.values());
  return (
    <div className="cm-tour mv-card" aria-live="polite">
      <p className="flex items-center justify-between gap-2 text-sm font-semibold">
        <span>◎ Ripple</span>
        <button type="button" className="mv-x" onClick={onEnd} aria-label="Clear the ripple">
          ✕
        </button>
      </p>
      <h3 className="mt-1 font-display text-xl font-bold">{graph.get(ripple.source).title}</h3>
      <p className="cm-tour-summary">
        {powered === 0
          ? "Nothing in the course builds on this one yet."
          : `powers ${powered} concept${powered === 1 ? "" : "s"}, lighting up in ${waves} wave${waves === 1 ? "" : "s"}. Each wave is everything the one before unlocks.`}
      </p>
    </div>
  );
}
