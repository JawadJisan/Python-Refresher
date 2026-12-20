"use client";

import { exercisesPassed, progress, useProgress } from "@/lib/progress";
import CopyButton from "./CopyButton";

export function CopyLink() {
  return <CopyButton text={() => window.location.href.split("#")[0]} label="🔗 Copy link" copiedLabel="Link copied!" />;
}

export function CompleteToggle({ id }: { id: string }) {
  const done = Boolean(useProgress().items[id]?.done);
  return (
    <button
      type="button"
      onClick={() => progress.setDone(id, !done)}
      aria-pressed={done}
      className={done ? "btn border-ok/50 bg-ok-soft text-ok" : "btn-primary"}
    >
      {done ? "✓ Completed" : "Mark complete"}
    </button>
  );
}

export function LessonStatus({ id, exercises, quiz }: { id: string; exercises: number; quiz: boolean }) {
  const item = useProgress().items[id];
  const passed = exercisesPassed(item);
  return (
    <span className="chip">
      {passed}/{exercises} exercises{quiz && item?.quiz ? ` · quiz ${item.quiz.score}/${item.quiz.total}` : ""}
    </span>
  );
}
