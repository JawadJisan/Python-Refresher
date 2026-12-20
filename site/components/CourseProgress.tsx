"use client";

import Link from "next/link";
import { useProgress } from "@/lib/progress";
import type { LessonMeta, ProjectMeta } from "@/lib/types";

/** "3 of 7 lessons complete" + a continue link to the first unfinished item. */
export default function CourseProgress({ items }: { items: (LessonMeta | ProjectMeta)[] }) {
  const state = useProgress();
  const lessons = items.filter((i) => i.kind === "lesson");
  const done = lessons.filter((l) => state.items[l.id]?.done).length;
  const nextUp = items.find((i) => !state.items[i.id]?.done) ?? items[0];
  const started = Object.keys(state.items).length > 0;

  return (
    <div className="flex flex-wrap items-center gap-4">
      {nextUp && (
        <Link href={nextUp.href} className="btn-primary px-5 py-2.5 text-base">
          {started ? "Continue" : "Start learning"}: {nextUp.title.replace(/`/g, "")} →
        </Link>
      )}
      <span className="text-sm text-muted">
        <strong className="text-ink">{done}</strong> of {lessons.length} lessons complete
      </span>
    </div>
  );
}
