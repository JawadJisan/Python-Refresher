import type { Metadata } from "next";
import ProgressBoard from "@/components/ProgressBoard";
import { getModules } from "@/lib/content";

export const metadata: Metadata = { title: "Your progress" };

export default function ProgressPage() {
  return (
    <div className="mx-auto max-w-4xl px-4 pt-10 sm:px-6">
      <p className="eyebrow">Tracking</p>
      <h1 className="mt-2 font-display text-4xl font-bold tracking-tight sm:text-5xl">Your progress</h1>
      <ProgressBoard modules={getModules()} />
    </div>
  );
}
