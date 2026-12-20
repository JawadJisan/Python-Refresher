"use client";

import Link from "next/link";
import { useRef, useState } from "react";
import { exercisesPassed, progress, useProgress } from "@/lib/progress";
import type { ModuleMeta } from "@/lib/types";

export default function ProgressBoard({ modules }: { modules: ModuleMeta[] }) {
  const state = useProgress();
  const fileRef = useRef<HTMLInputElement>(null);
  const [message, setMessage] = useState("");
  const [confirmReset, setConfirmReset] = useState(false);

  const all = modules.flatMap((m) => [...m.lessons, ...m.projects]);
  const done = all.filter((i) => state.items[i.id]?.done).length;

  const download = () => {
    const blob = new Blob([progress.export()], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `python-refresher-progress-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(a.href);
  };

  const upload = async (file: File) => {
    try {
      progress.import(await file.text());
      setMessage("Progress imported.");
    } catch (e) {
      setMessage(e instanceof Error ? e.message : "Import failed.");
    }
  };

  return (
    <div>
      <div className="card mt-8 flex flex-wrap items-center gap-6 p-6">
        <div>
          <p className="font-display text-4xl font-bold">
            {done}
            <span className="text-xl text-muted">/{all.length}</span>
          </p>
          <p className="text-sm text-muted">lessons & projects complete</p>
        </div>
        <div className="h-2 min-w-48 flex-1 overflow-hidden rounded-full bg-surface-2">
          <div className="h-full rounded-full bg-ok" style={{ width: `${all.length ? (done / all.length) * 100 : 0}%` }} />
        </div>
        <div className="flex flex-wrap gap-2">
          <button type="button" className="btn" onClick={download}>
            ⤓ Export
          </button>
          <button type="button" className="btn" onClick={() => fileRef.current?.click()}>
            ⤒ Import
          </button>
          <input ref={fileRef} type="file" accept="application/json" hidden onChange={(e) => e.target.files?.[0] && upload(e.target.files[0])} />
          {confirmReset ? (
            <>
              <button
                type="button"
                className="btn border-bad/50 text-bad"
                onClick={() => {
                  progress.reset();
                  setConfirmReset(false);
                  setMessage("Progress and saved code cleared.");
                }}
              >
                Yes, erase everything
              </button>
              <button type="button" className="btn" onClick={() => setConfirmReset(false)}>
                Cancel
              </button>
            </>
          ) : (
            <button type="button" className="btn" onClick={() => setConfirmReset(true)}>
              Reset…
            </button>
          )}
        </div>
      </div>
      {message && <p className="mt-3 text-sm text-muted">{message}</p>}
      <p className="mt-3 text-sm text-muted">
        Progress is stored only in this browser. Export it to move it to another device, or ask students to send you their export file.
      </p>

      <div className="mt-10 space-y-8">
        {modules.map((m) => (
          <section key={m.slug}>
            <h2 className="font-display text-xl font-bold">
              <span className="mr-2 font-mono text-sm text-accent">{m.code}</span>
              {m.title}
            </h2>
            <ul className="mt-3 divide-y divide-line rounded-2xl border border-line bg-surface">
              {[...m.lessons, ...m.projects].map((item) => {
                const p = state.items[item.id];
                return (
                  <li key={item.id} className="flex flex-wrap items-center gap-3 px-4 py-3 text-[0.95rem]">
                    <span className={p?.done ? "text-ok" : "text-line"}>{p?.done ? "✓" : "○"}</span>
                    <Link href={item.href} className="flex-1 hover:text-accent">
                      {item.kind === "project" ? "★ " : ""}
                      {item.title}
                    </Link>
                    {item.kind === "lesson" && (
                      <span className="font-mono text-xs text-muted">
                        ex {exercisesPassed(p)}/{item.exerciseCount}
                        {p?.quiz ? ` · quiz ${p.quiz.score}/${p.quiz.total}` : ""}
                      </span>
                    )}
                  </li>
                );
              })}
            </ul>
          </section>
        ))}
      </div>
    </div>
  );
}
