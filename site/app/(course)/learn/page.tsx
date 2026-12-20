import type { Metadata } from "next";
import ModuleCard from "@/components/ModuleCard";
import { getModules } from "@/lib/content";

export const metadata: Metadata = { title: "All lessons" };

export default function LearnPage() {
  const modules = getModules();
  const core = modules.filter((m) => !m.optional);
  const extra = modules.filter((m) => m.optional);
  return (
    <div>
      <p className="eyebrow">The course</p>
      <h1 className="mt-2 font-display text-4xl font-bold tracking-tight sm:text-5xl">Your learning path</h1>
      <p className="mt-4 max-w-2xl text-lg text-muted">
        Each lesson takes 15 to 30 minutes: the idea, a JS → Python comparison, examples you can run, exercises checked by real tests, and a recall quiz.
      </p>
      <div className="mt-10 grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
        {core.map((m) => (
          <ModuleCard key={m.slug} module={m} />
        ))}
      </div>
      {extra.length > 0 && (
        <>
          <h2 className="mt-14 font-display text-2xl font-bold">Optional</h2>
          <div className="mt-4 grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
            {extra.map((m) => (
              <ModuleCard key={m.slug} module={m} />
            ))}
          </div>
        </>
      )}
    </div>
  );
}
