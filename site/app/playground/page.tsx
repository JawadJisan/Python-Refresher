import type { Metadata } from "next";
import Playground from "@/components/Playground";

export const metadata: Metadata = {
  title: "Playground",
  description: "A Python scratchpad in your browser. Share code with a link.",
};

export default function PlaygroundPage() {
  return (
    <div className="mx-auto max-w-[90rem] px-4 pt-10 sm:px-6">
      <p className="eyebrow">Scratchpad</p>
      <h1 className="mt-2 font-display text-4xl font-bold tracking-tight">Playground</h1>
      <p className="mt-3 max-w-2xl text-muted">
        Write any Python and run it in your browser. <strong className="text-ink">Share</strong> puts your code in the link itself, so it works
        without an account and there&apos;s no server involved.
      </p>
      <Playground />
    </div>
  );
}
