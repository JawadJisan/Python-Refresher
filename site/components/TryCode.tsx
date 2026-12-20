"use client";

import { type ReactNode, useState } from "react";
import CodeRunner from "./CodeRunner";

/** A static highlighted block that can turn into a live runner. */
export default function TryCode({ code, children }: { code: string; children: ReactNode }) {
  const [live, setLive] = useState(false);
  if (live) return <CodeRunner files={[{ path: "snippet.py", code }]} />;
  return (
    <div className="group relative">
      {children}
      <button
        type="button"
        onClick={() => setLive(true)}
        className="absolute right-2.5 top-2.5 rounded-md border border-code-line bg-code-2 px-2 py-0.5 font-mono text-[0.72rem] text-code-muted opacity-70 transition hover:text-code-fg group-hover:opacity-100"
      >
        ▷ try it
      </button>
    </div>
  );
}
