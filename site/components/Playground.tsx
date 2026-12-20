"use client";

import LZString from "lz-string";
import { useEffect, useRef, useState } from "react";
import CodeRunner from "./CodeRunner";
import CopyButton from "./CopyButton";

const DEFAULT_CODE = `# Your scratchpad. Ctrl/⌘ + Enter runs it.
name = input("Your name? ")
print(f"Hello, {name}! 👋")
`;

function readHash(): { code: string; stdin: string } | null {
  const params = new URLSearchParams(window.location.hash.slice(1));
  const code = params.get("code");
  if (!code) return null;
  return {
    code: LZString.decompressFromEncodedURIComponent(code) ?? "",
    stdin: LZString.decompressFromEncodedURIComponent(params.get("stdin") ?? "") ?? "",
  };
}

export default function Playground() {
  const [initial, setInitial] = useState<{ code: string; stdin: string; key: number } | null>(null);
  const current = useRef("");

  useEffect(() => {
    const load = () => {
      const fromHash = readHash();
      const saved = localStorage.getItem("pyrefresh:playground");
      const code = fromHash?.code ?? saved ?? DEFAULT_CODE;
      current.current = code;
      setInitial({
        code,
        stdin: fromHash?.stdin ?? (fromHash ? "" : "Ada"),
        key: Date.now(),
      });
    };
    load();
    window.addEventListener("hashchange", load);
    return () => window.removeEventListener("hashchange", load);
  }, []);

  const shareUrl = () => {
    const code = current.current;
    localStorage.setItem("pyrefresh:playground", code);
    const params = new URLSearchParams({ code: LZString.compressToEncodedURIComponent(code) });
    return `${window.location.origin}/playground#${params.toString()}`;
  };

  if (!initial) return <div className="mt-6 h-[30rem] animate-pulse rounded-2xl bg-code" />;

  return (
    <div className="mt-6">
      <div className="mb-2 flex justify-end">
        <CopyButton text={shareUrl} label="🔗 Share link" copiedLabel="Link copied!" />
      </div>
      <CodeRunner
        key={initial.key}
        files={[{ path: "main.py", code: initial.code }]}
        stdin={initial.stdin}
        onFilesChange={(files) => {
          current.current = files[0]?.code ?? "";
          localStorage.setItem("pyrefresh:playground", current.current);
        }}
        shareable={false}
        size="large"
      />
    </div>
  );
}
