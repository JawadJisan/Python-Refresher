"use client";

import Link from "next/link";
import { useProgress } from "@/lib/progress";
import type { ModuleMeta } from "@/lib/types";
import Inline from "@/components/Inline";

export default function ModuleCard({ module: m }: { module: ModuleMeta }) {
  const state = useProgress();
  const items = [...m.lessons, ...m.projects];
  const done = items.filter((i) => state.items[i.id]?.done).length;
  const pct = items.length ? Math.round((done / items.length) * 100) : 0;
  const first = m.lessons[0] ?? m.projects[0];

  return (
    <Link href={`/learn/${m.slug}`} className="card group flex flex-col p-5 transition hover:-translate-y-0.5 hover:border-accent">
      <div className="flex items-baseline justify-between">
        <span className="font-mono text-sm font-semibold text-accent">{m.code}</span>
        <span className="font-mono text-xs text-muted">
          {m.lessons.length} lessons{m.projects.length ? ` · ${m.projects.length} ★` : ""}
        </span>
      </div>
      <h3 className="mt-2 font-display text-xl font-bold tracking-tight group-hover:text-accent">{m.title}</h3>
      <p className="mt-1.5 flex-1 text-[0.93rem] leading-relaxed text-muted">
        <Inline text={m.summary} />
      </p>
      <div className="mt-4">
        <div className="h-1.5 overflow-hidden rounded-full bg-surface-2">
          <div className="h-full rounded-full bg-ok transition-all" style={{ width: `${pct}%` }} />
        </div>
        <p className="mt-1.5 text-xs text-muted">
          {done}/{items.length} complete{first && done === 0 ? ` · start with “${first.title}”` : ""}
        </p>
      </div>
    </Link>
  );
}
