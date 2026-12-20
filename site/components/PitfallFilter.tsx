"use client";

import { type ReactNode, useMemo, useState } from "react";

interface Item {
  id: string;
  module: string;
  moduleLabel: string;
  tags: string[];
}

export default function PitfallFilter({ items, cards }: { items: Item[]; cards: ReactNode[] }) {
  const [module, setModule] = useState<string | null>(null);
  const [query, setQuery] = useState("");

  const modules = useMemo(() => {
    const seen = new Map<string, string>();
    items.forEach((i) => seen.set(i.module, i.moduleLabel));
    return [...seen.entries()].sort((a, b) => a[1].localeCompare(b[1], undefined, { numeric: true }));
  }, [items]);

  const q = query.trim().toLowerCase();
  const visible = items.map(
    (i) => (!module || i.module === module) && (!q || i.tags.some((t) => t.includes(q)) || i.id.includes(q.replace(/\s+/g, "-"))),
  );
  const count = visible.filter(Boolean).length;

  return (
    <>
      <div className="mt-8 flex flex-wrap items-center gap-2">
        <button type="button" onClick={() => setModule(null)} className={module === null ? "btn border-accent bg-accent-soft" : "btn"}>
          All ({items.length})
        </button>
        {modules.map(([slug, label]) => (
          <button key={slug} type="button" onClick={() => setModule(slug)} className={module === slug ? "btn border-accent bg-accent-soft" : "btn"}>
            {label}
          </button>
        ))}
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Filter by tag or title…"
          className="ml-auto min-w-48 rounded-lg border border-line bg-surface px-3 py-1.5 text-sm outline-none focus:border-accent"
        />
      </div>
      <p className="mt-4 text-sm text-muted">{count} shown</p>
      <div className="mt-4 space-y-5">
        {cards.map((card, i) => (
          <div key={items[i].id} hidden={!visible[i]}>
            {card}
          </div>
        ))}
      </div>
    </>
  );
}
