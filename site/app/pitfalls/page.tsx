import type { Metadata } from "next";
import Markdown from "@/components/Markdown";
import PitfallFilter from "@/components/PitfallFilter";
import { getPitfalls, moduleLabel } from "@/lib/content";
import Inline from "@/components/Inline";

export const metadata: Metadata = {
  title: "Common pitfalls",
  description: "Real Python bugs, with the cause and the fix.",
};

export default function PitfallsPage() {
  const pitfalls = getPitfalls();

  return (
    <div className="mx-auto max-w-4xl px-4 pt-10 sm:px-6">
      <p className="eyebrow">Learn from mistakes</p>
      <h1 className="mt-2 font-display text-4xl font-bold tracking-tight sm:text-5xl">Common pitfalls</h1>
      <p className="mt-4 max-w-2xl text-lg text-muted">
        Problems that actually got someone stuck, each with the cause and the fix. This page is built from{" "}
        <code className="rounded-md bg-surface-2 px-1.5 font-mono text-base">stuck-log.md</code> in the repo, so add your own and redeploy.
      </p>

      <PitfallFilter
        items={pitfalls.map((p) => ({ id: p.id, module: p.module, moduleLabel: moduleLabel(p.module), tags: p.tags }))}
        cards={pitfalls.map((p) => (
          <article key={p.id} id={p.id} className="card scroll-mt-24 p-6">
            <div className="flex flex-wrap items-center gap-2">
              <span className="font-mono text-xs font-semibold text-accent">{moduleLabel(p.module)}</span>
              {p.tags.map((t) => (
                <span key={t} className="chip">
                  {t}
                </span>
              ))}
            </div>
            <h2 className="mt-3 font-display text-2xl font-bold tracking-tight">
              <a href={`#${p.id}`} className="hover:text-accent">
                <Inline text={p.title} />
              </a>
            </h2>
            <dl className="prose mt-4 space-y-3 text-[0.98rem]">
              {(
                [
                  ["Problem", p.problem, "text-bad"],
                  ["Cause", p.cause, "text-muted"],
                  ["Fix", p.fix, "text-ok"],
                ] as const
              ).map(([label, text, color]) => (
                <div key={label} className="grid gap-1 sm:grid-cols-[5.5rem_1fr]">
                  <dt className={`text-sm font-semibold uppercase tracking-wider ${color}`}>{label}</dt>
                  <dd>
                    <Markdown tryable={false}>{text}</Markdown>
                  </dd>
                </div>
              ))}
            </dl>
            {p.notes && (
              <div className="prose mt-4">
                <Markdown>{p.notes}</Markdown>
              </div>
            )}
            {p.source && <p className="mt-4 text-xs text-muted">Source: {p.source}</p>}
          </article>
        ))}
      />
    </div>
  );
}
