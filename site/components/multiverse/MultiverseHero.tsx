"use client";

// The home page hero: a light, slowly turning multiverse behind the headline. Planets link to their lessons.
import Link from "next/link";
import { useCallback, useMemo } from "react";
import { ConceptGraph, conceptStatus, type ConceptMapData } from "@/lib/concept-graph";
import { useProgress } from "@/lib/progress";
import Multiverse from "./Multiverse";

export default function MultiverseHero({ data }: { data: ConceptMapData }) {
  const graph = useMemo(() => new ConceptGraph(data), [data]);
  const state = useProgress();
  const statusOf = useCallback((id: string) => conceptStatus(state.items[id]), [state]);

  return (
    <section className="mv-hero" aria-labelledby="mv-hero-title">
      <div className="mv-hero-stage">
        <Multiverse mode="hero" graph={graph} statusOf={statusOf} />
      </div>
      <div className="mv-hero-copy mx-auto w-full max-w-[90rem] px-4 sm:px-6">
        <div className="max-w-xl">
          <p className="eyebrow mv-hero-eyebrow">
            {graph.concepts.length} concepts · {graph.modules.length} modules · one map
          </p>
          <h1 id="mv-hero-title" className="mt-3 font-display text-5xl font-bold leading-[1.02] tracking-tight sm:text-6xl">
            Every Python idea, <span className="text-[#ffd43b]">connected.</span>
          </h1>
          <p className="mt-5 text-lg leading-relaxed text-[#d8e6f3]">
            Each planet is a module, each moon a concept, and each beam of light means &ldquo;learn this first&rdquo;. Your finished
            concepts glow yellow. Click a planet to start its lessons.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link href="/map#multiverse" className="cm-btn-yellow mv-hero-btn">
              Explore the multiverse →
            </Link>
            <Link href="/learn" className="mv-hero-btn mv-hero-btn-ghost">
              Start learning
            </Link>
          </div>
        </div>
      </div>
    </section>
  );
}
