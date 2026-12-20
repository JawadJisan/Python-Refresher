import Link from "next/link";
import type { LessonMeta, ProjectMeta } from "@/lib/types";
import Inline from "@/components/Inline";

export default function PrevNext({ prev, next }: { prev?: LessonMeta | ProjectMeta; next?: LessonMeta | ProjectMeta }) {
  return (
    <nav aria-label="Previous and next" className="mt-10 grid gap-3 sm:grid-cols-2">
      {prev ? (
        <Link href={prev.href} className="card group p-4 transition hover:border-accent">
          <span className="text-xs font-semibold uppercase tracking-wider text-muted">← Previous</span>
          <span className="mt-1 block font-semibold group-hover:text-accent">
            {prev.kind === "project" ? "★ " : ""}
            <Inline text={prev.title} />
          </span>
        </Link>
      ) : (
        <span />
      )}
      {next && (
        <Link href={next.href} className="card group p-4 text-right transition hover:border-accent">
          <span className="text-xs font-semibold uppercase tracking-wider text-muted">Next →</span>
          <span className="mt-1 block font-semibold group-hover:text-accent">
            {next.kind === "project" ? "★ " : ""}
            <Inline text={next.title} />
          </span>
        </Link>
      )}
    </nav>
  );
}
