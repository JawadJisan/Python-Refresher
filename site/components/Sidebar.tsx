"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState } from "react";
import { exercisesPassed, useProgress } from "@/lib/progress";
import type { ModuleMeta } from "@/lib/types";
import Inline from "@/components/Inline";

function StatusDot({ done, partial }: { done: boolean; partial: boolean }) {
  if (done)
    return (
      <span className="flex h-4 w-4 shrink-0 items-center justify-center rounded-full bg-ok text-[0.6rem] text-white" aria-label="complete">
        ✓
      </span>
    );
  return (
    <span
      className={`h-4 w-4 shrink-0 rounded-full border-2 ${partial ? "border-yellow bg-yellow-soft" : "border-line"}`}
      aria-label={partial ? "in progress" : "not started"}
    />
  );
}

export default function Sidebar({ modules }: { modules: ModuleMeta[] }) {
  const pathname = usePathname();
  const state = useProgress();
  const [mobileOpen, setMobileOpen] = useState(false);
  const activeModule = modules.find(
    (m) => pathname.startsWith(`/learn/${m.slug}`) || m.projects.some((p) => pathname === p.href),
  );
  const [openModules, setOpenModules] = useState<Set<string>>(() => new Set(activeModule ? [activeModule.slug] : []));

  const toggle = (slug: string) =>
    setOpenModules((prev) => {
      const next = new Set(prev);
      if (next.has(slug)) next.delete(slug);
      else next.add(slug);
      return next;
    });

  const nav = (
    <nav aria-label="Course" className="space-y-1 pb-10 text-[0.92rem]">
      {modules.map((m) => {
        const items = [...m.lessons, ...m.projects];
        const doneCount = items.filter((i) => state.items[i.id]?.done).length;
        const isOpen = openModules.has(m.slug) || activeModule?.slug === m.slug;
        return (
          <div key={m.slug}>
            <button
              type="button"
              onClick={() => toggle(m.slug)}
              aria-expanded={isOpen}
              className="flex w-full items-center gap-2 rounded-lg px-2 py-1.5 text-left hover:bg-surface-2"
            >
              <span className="w-9 shrink-0 font-mono text-[0.72rem] font-semibold text-accent">{m.code}</span>
              <span className="flex-1 font-semibold">{m.title}</span>
              <span className="font-mono text-[0.7rem] text-muted">
                {doneCount}/{items.length}
              </span>
            </button>
            {isOpen && (
              <ul className="mb-2 ml-[1.15rem] border-l border-line pl-3">
                {m.lessons.map((l) => {
                  const item = state.items[l.id];
                  const active = pathname === l.href;
                  return (
                    <li key={l.id}>
                      <Link
                        href={l.href}
                        onClick={() => setMobileOpen(false)}
                        aria-current={active ? "page" : undefined}
                        className={`flex items-center gap-2 rounded-lg px-2 py-1.5 ${active ? "bg-accent-soft font-semibold text-accent-strong" : "text-ink/80 hover:bg-surface-2 hover:text-ink"}`}
                      >
                        <StatusDot done={Boolean(item?.done)} partial={exercisesPassed(item) > 0 || Boolean(item?.quiz)} />
                        <span className="leading-snug">
                          <Inline text={l.title} />
                        </span>
                      </Link>
                    </li>
                  );
                })}
                {m.projects.map((p) => {
                  const active = pathname === p.href;
                  return (
                    <li key={p.id}>
                      <Link
                        href={p.href}
                        onClick={() => setMobileOpen(false)}
                        aria-current={active ? "page" : undefined}
                        className={`flex items-center gap-2 rounded-lg px-2 py-1.5 ${active ? "bg-accent-soft font-semibold text-accent-strong" : "text-ink/80 hover:bg-surface-2 hover:text-ink"}`}
                      >
                        <StatusDot done={Boolean(state.items[p.id]?.done)} partial={false} />
                        <span className="leading-snug">
                          <span className="text-yellow" aria-hidden>
                            ★{" "}
                          </span>
                          {p.title}
                        </span>
                      </Link>
                    </li>
                  );
                })}
              </ul>
            )}
          </div>
        );
      })}
    </nav>
  );

  return (
    <>
      <button
        type="button"
        className="btn mb-4 lg:hidden"
        onClick={() => setMobileOpen((o) => !o)}
        aria-expanded={mobileOpen}
      >
        ☰ {activeModule ? `${activeModule.code} · ${activeModule.title}` : "Topics"}
      </button>
      {mobileOpen && <div className="mb-6 lg:hidden">{nav}</div>}
      <aside className="sticky top-20 hidden max-h-[calc(100vh-6rem)] w-64 shrink-0 overflow-y-auto pr-2 lg:block">{nav}</aside>
    </>
  );
}
