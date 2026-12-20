"use client";

import MiniSearch from "minisearch";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useMemo, useState } from "react";
import type { SearchDoc } from "@/lib/types";
import Inline from "@/components/Inline";

const KIND_LABEL: Record<SearchDoc["kind"], string> = { lesson: "Lesson", project: "Project", pitfall: "Pitfall" };

export default function SearchPalette() {
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState("");
  const [index, setIndex] = useState<MiniSearch<SearchDoc> | null>(null);
  const [cursor, setCursor] = useState(0);
  const router = useRouter();

  const load = useCallback(async () => {
    if (index) return;
    const docs = (await fetch("/search-index.json").then((r) => r.json())) as SearchDoc[];
    const ms = new MiniSearch<SearchDoc>({
      fields: ["title", "summary", "module", "text"],
      storeFields: ["title", "summary", "module", "kind", "href"],
      searchOptions: { boost: { title: 4, summary: 2, module: 1.5 }, prefix: true, fuzzy: 0.2 },
    });
    ms.addAll(docs);
    setIndex(ms);
  }, [index]);

  useEffect(() => {
    const show = () => {
      setOpen(true);
      void load();
    };
    const onKey = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        show();
      } else if (e.key === "/" && !(e.target instanceof HTMLElement && e.target.closest("input, textarea, .cm-editor"))) {
        e.preventDefault();
        show();
      }
    };
    const onOpen = show;
    window.addEventListener("keydown", onKey);
    window.addEventListener("open-search", onOpen);
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener("open-search", onOpen);
    };
  }, [load]);

  const results = useMemo(() => (index && query.trim() ? index.search(query).slice(0, 12) : []), [index, query]);

  const go = (href: string) => {
    setOpen(false);
    setQuery("");
    router.push(href);
  };

  if (!open) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-start justify-center bg-black/40 px-4 pt-[12vh] backdrop-blur-sm"
      onClick={() => setOpen(false)}
      role="dialog"
      aria-modal="true"
      aria-label="Search"
    >
      <div className="card w-full max-w-xl overflow-hidden shadow-2xl" onClick={(e) => e.stopPropagation()}>
        <input
          autoFocus
          value={query}
          onChange={(e) => {
            setQuery(e.target.value);
            setCursor(0);
          }}
          onKeyDown={(e) => {
            if (e.key === "Escape") setOpen(false);
            if (e.key === "ArrowDown") {
              e.preventDefault();
              setCursor((c) => Math.min(c + 1, results.length - 1));
            }
            if (e.key === "ArrowUp") {
              e.preventDefault();
              setCursor((c) => Math.max(c - 1, 0));
            }
            if (e.key === "Enter" && results[cursor]) go(String(results[cursor].href));
          }}
          placeholder="Search lessons, projects, pitfalls…  (try: slicing, f-string, KeyError)"
          className="w-full border-b border-line bg-transparent px-5 py-4 text-base outline-none placeholder:text-muted"
        />
        <ul className="max-h-[55vh] overflow-y-auto p-2">
          {!index && <li className="px-3 py-4 text-sm text-muted">Loading index…</li>}
          {index && query && results.length === 0 && <li className="px-3 py-4 text-sm text-muted">No matches.</li>}
          {results.map((r, i) => (
            <li key={r.id}>
              <button
                type="button"
                onMouseEnter={() => setCursor(i)}
                onClick={() => go(String(r.href))}
                className={`flex w-full flex-col items-start rounded-xl px-3 py-2.5 text-left ${i === cursor ? "bg-accent-soft" : ""}`}
              >
                <span className="flex items-center gap-2 text-[0.72rem] font-semibold uppercase tracking-wider text-muted">
                  {KIND_LABEL[r.kind as SearchDoc["kind"]]} · {String(r.module)}
                </span>
                <span className="font-medium">
                  <Inline text={String(r.title)} />
                </span>
                <span className="line-clamp-1 text-sm text-muted">{String(r.summary).replace(/`/g, "")}</span>
              </button>
            </li>
          ))}
        </ul>
        <div className="flex gap-4 border-t border-line px-5 py-2 text-[0.72rem] text-muted">
          <span>↑↓ navigate</span>
          <span>Enter open</span>
          <span>Esc close</span>
        </div>
      </div>
    </div>
  );
}
