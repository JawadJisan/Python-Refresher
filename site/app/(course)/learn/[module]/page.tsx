import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { getModule, getModules } from "@/lib/content";
import Inline from "@/components/Inline";

// Every real slug is prerendered from generateStaticParams; unknown slugs 404, so
// blocking on params (instead of a Suspense fallback) is intended.
export const instant = false;

export function generateStaticParams() {
  return getModules().map((m) => ({ module: m.slug }));
}

export async function generateMetadata({ params }: PageProps<"/learn/[module]">): Promise<Metadata> {
  const mod = getModule((await params).module);
  return mod ? { title: `${mod.code} · ${mod.title}`, description: mod.summary } : {};
}

export default async function ModulePage({ params }: PageProps<"/learn/[module]">) {
  const mod = getModule((await params).module);
  if (!mod) notFound();

  return (
    <div className="max-w-3xl">
      <Link href="/learn" className="text-sm font-semibold text-accent hover:underline">
        ← All modules
      </Link>
      <p className="eyebrow mt-6">Module {mod.code}</p>
      <h1 className="mt-2 font-display text-4xl font-bold tracking-tight sm:text-5xl">{mod.title}</h1>
      <p className="mt-4 text-lg text-muted">
        <Inline text={mod.summary} />
      </p>

      <ol className="mt-10 space-y-3">
        {mod.lessons.map((l, i) => (
          <li key={l.id}>
            <Link href={l.href} className="card group flex gap-4 p-5 transition hover:border-accent">
              <span className="font-mono text-sm font-semibold text-muted">{String(i + 1).padStart(2, "0")}</span>
              <span className="flex-1">
                <span className="block font-semibold group-hover:text-accent">
                  <Inline text={l.title} />
                </span>
                <span className="mt-1 block text-[0.93rem] text-muted">
                  <Inline text={l.summary} />
                </span>
              </span>
              <span className="hidden shrink-0 self-center text-xs text-muted sm:block">
                {l.exerciseCount} exercises{l.runtime === "local" ? " · local" : ""}
              </span>
            </Link>
          </li>
        ))}
      </ol>

      {mod.projects.length > 0 && (
        <>
          <h2 className="mt-12 font-display text-2xl font-bold tracking-tight">★ Projects</h2>
          <div className="mt-4 grid gap-3 sm:grid-cols-2">
            {mod.projects.map((p) => (
              <Link key={p.id} href={p.href} className="card group p-5 transition hover:border-accent">
                <span className="block font-semibold group-hover:text-accent">{p.title}</span>
                <span className="mt-1 block text-[0.93rem] text-muted">{p.summary}</span>
              </Link>
            ))}
          </div>
        </>
      )}
    </div>
  );
}
