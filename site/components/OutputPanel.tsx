"use client";

import { useEffect, useRef } from "react";

export interface Chunk {
  stream: "stdout" | "stderr" | "info";
  text: string;
}

export function appendChunk(chunks: Chunk[], stream: Chunk["stream"], text: string): Chunk[] {
  if (!text) return chunks;
  const last = chunks[chunks.length - 1];
  if (last && last.stream === stream) {
    return [...chunks.slice(0, -1), { stream, text: last.text + text }];
  }
  return [...chunks, { stream, text }];
}

export default function OutputPanel({
  chunks,
  status,
  placeholder = "Output appears here. Press Run (Ctrl+Enter).",
  className = "",
}: {
  chunks: Chunk[];
  status?: string;
  placeholder?: string;
  className?: string;
}) {
  const ref = useRef<HTMLPreElement>(null);
  useEffect(() => {
    if (ref.current) ref.current.scrollTop = ref.current.scrollHeight;
  }, [chunks]);

  return (
    <pre
      ref={ref}
      aria-live="polite"
      className={`m-0 overflow-auto whitespace-pre-wrap break-words p-4 font-mono text-[0.84rem] leading-relaxed text-code-fg ${className}`}
    >
      {chunks.length === 0 && !status && <span className="text-code-muted">{placeholder}</span>}
      {chunks.map((c, i) => (
        <span
          key={i}
          className={c.stream === "stderr" ? "text-[#ff9b8f]" : c.stream === "info" ? "text-code-muted italic" : ""}
        >
          {c.text}
        </span>
      ))}
      {status && <span className="block animate-pulse text-yellow">{status}</span>}
    </pre>
  );
}
