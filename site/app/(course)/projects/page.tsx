import type { Metadata } from "next";
import Link from "next/link";
import { getModules } from "@/lib/content";

export const metadata: Metadata = { title: "Projects" };

export default function ProjectsPage() {
  const modules = getModules().filter((m) => m.projects.length > 0);
  return (
    <div className="max-w-4xl">
      <p className="eyebrow">Practice</p>
      <h1 className="mt-2 font-display text-4xl font-bold tracking-tight sm:text-5xl">★ Projects</h1>
      <p className="mt-4 max-w-2xl text-lg text-muted">
        Small programs that combine a module&apos;s ideas. Each one has a spec, starter code, a step-by-step guide, tests and a reference solution.
      </p>
      {modules.map((m) => (
        <section key={m.slug} className="mt-10">
          <h2 className="font-display text-xl font-bold">
            <span className="mr-2 font-mono text-sm text-accent">{m.code}</span>
            {m.title}
          </h2>
          <div className="mt-3 grid gap-3 sm:grid-cols-2">
            {m.projects.map((p) => (
              <Link key={p.id} href={p.href} className="card group p-5 transition hover:border-accent">
                <span className="block font-semibold group-hover:text-accent">{p.title}</span>
                <span className="mt-1 block text-[0.93rem] text-muted">{p.summary}</span>
                {p.runtime === "local" && <span className="chip mt-3">run locally</span>}
              </Link>
            ))}
          </div>
        </section>
      ))}
    </div>
  );
}
