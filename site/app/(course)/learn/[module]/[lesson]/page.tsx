import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import ExerciseCard from "@/components/ExerciseCard";
import { CompleteToggle, CopyLink, LessonStatus } from "@/components/LessonActions";
import Markdown from "@/components/Markdown";
import PrevNext from "@/components/PrevNext";
import Quiz from "@/components/Quiz";
import Toc from "@/components/Toc";
import Highlighted from "@/components/Highlighted";
import { getCourse, getLesson, getModule, getNeighbours, getTestingHelperSource } from "@/lib/content";
import { getPrerequisites } from "@/lib/concepts";
import { highlight } from "@/lib/highlight";
import type { Heading } from "@/lib/types";
import Inline from "@/components/Inline";

// Every real slug is prerendered from generateStaticParams; unknown slugs 404, so
// blocking on params (instead of a Suspense fallback) is intended.
export const instant = false;

export function generateStaticParams() {
  return getCourse().lessons.map((l) => ({ module: l.moduleSlug, lesson: l.slug }));
}

export async function generateMetadata({ params }: PageProps<"/learn/[module]/[lesson]">): Promise<Metadata> {
  const { module, lesson: slug } = await params;
  const lesson = getLesson(module, slug);
  return lesson ? { title: lesson.title, description: lesson.summary } : {};
}

export default async function LessonPage({ params }: PageProps<"/learn/[module]/[lesson]">) {
  const { module: moduleSlug, lesson: slug } = await params;
  const lesson = getLesson(moduleSlug, slug);
  const mod = getModule(moduleSlug);
  if (!lesson || !mod) notFound();

  const total = getCourse().lessons.length;
  const { prev, next } = getNeighbours(lesson.id);
  const helper = getTestingHelperSource();
  const hasQuiz = lesson.quiz.length > 0;
  const prerequisites = getPrerequisites(lesson.id);
  const codeHtml = Object.fromEntries(
    await Promise.all(
      lesson.quiz.flatMap((q, i) => (q.code ? [highlight(q.code, "python").then((html) => [i, html] as const)] : [])),
    ),
  );

  const toc: Heading[] = [
    ...lesson.headings.filter((h) => h.depth === 2),
    ...(lesson.originals.length ? [{ depth: 2 as const, text: "Your original code", id: "your-original-code" }] : []),
    ...(lesson.exercises.length ? [{ depth: 2 as const, text: "Exercises", id: "exercises" }] : []),
    ...(hasQuiz ? [{ depth: 2 as const, text: "Recall quiz", id: "quiz" }] : []),
  ];

  return (
    <div className="flex gap-10">
      <article className="min-w-0 max-w-3xl flex-1">
        <Link href={`/learn/${mod.slug}`} className="text-sm font-semibold text-accent hover:underline">
          ← {mod.code} · {mod.title}
        </Link>
        <p className="eyebrow mt-6">
          Lesson {lesson.position} of {total}
        </p>
        <h1 className="mt-2 font-display text-4xl font-bold tracking-tight sm:text-5xl">
          <Inline text={lesson.title} />
        </h1>
        <p className="mt-4 text-lg text-muted">
          <Inline text={lesson.summary} />
        </p>
        <div className="mt-5 flex flex-wrap items-center gap-2">
          {lesson.runtime === "local" ? (
            <span className="chip border-yellow/60 text-ink">⚠ Run locally</span>
          ) : (
            <span className="chip">▷ Runs in your browser</span>
          )}
          <LessonStatus id={lesson.id} exercises={lesson.exercises.length} quiz={hasQuiz} />
          <CopyLink />
          <Link href={`/map#tree/${lesson.id}`} className="btn">
            🗺 See on concept map
          </Link>
        </div>
        {prerequisites.length > 0 && (
          <p className="mt-4 flex flex-wrap items-center gap-2 text-sm text-muted">
            <span className="font-semibold text-ink">Learn first:</span>
            {prerequisites.map((p) => (
              <Link key={p.id} href={p.href} className="chip hover:border-accent hover:text-accent">
                <Inline text={p.title} />
              </Link>
            ))}
          </p>
        )}

        <div className="prose mt-8">
          <Markdown files={lesson.examples} runtime={lesson.runtime} packages={lesson.packages} baseDir={lesson.dir}>
            {lesson.body}
          </Markdown>
        </div>

        {lesson.originals.length > 0 && (
          <section className="prose mt-12">
            <h2 id="your-original-code">Your original code</h2>
            <p className="text-muted">
              The practice files this lesson grew from, kept exactly as written in <code>originals/</code>. Spot anything you&apos;d now write differently?
            </p>
            {lesson.originals.map((f) => (
              <details key={f.path}>
                <summary className="font-mono text-sm">{f.path}</summary>
                <Highlighted
                  code={f.code}
                  lang={f.path.endsWith(".py") ? "python" : "text"}
                  className="code-block not-prose mt-3 overflow-hidden rounded-xl bg-code"
                />
              </details>
            ))}
          </section>
        )}

        {lesson.exercises.length > 0 && (
          <section className="mt-14">
            <h2 id="exercises" className="font-display text-[1.75rem] font-bold tracking-tight">
              Exercises
            </h2>
            <p className="mt-2 text-muted">
              Write code in the editor and press <strong className="text-ink">Check</strong> to run the real pytest tests in your browser.
              Locally: <code className="rounded-md bg-surface-2 px-1.5 font-mono text-sm">uv run pytest {lesson.dir}</code>
            </p>
            {lesson.exercises.map((ex) => (
              <ExerciseCard
                key={ex.name}
                itemId={lesson.id}
                exercise={ex}
                helperSource={helper}
                totalExercises={lesson.exercises.length}
                hasQuiz={hasQuiz}
                prompt={<Markdown tryable={false}>{ex.prompt}</Markdown>}
                packages={lesson.packages}
                localCommand={
                  lesson.exerciseRuntime === "local" ? `uv run pytest ${lesson.dir}/tests/test_${ex.name}.py` : undefined
                }
              />
            ))}
          </section>
        )}

        {hasQuiz && (
          <section className="mt-14">
            <h2 id="quiz" className="mb-2 font-display text-[1.75rem] font-bold tracking-tight">
              Recall quiz
            </h2>
            <p className="mb-6 text-muted">{lesson.quiz.length} quick questions. Answer from memory first, then check.</p>
            <Quiz itemId={lesson.id} questions={lesson.quiz} codeHtml={codeHtml} totalExercises={lesson.exercises.length} />
          </section>
        )}

        <div className="mt-14 flex flex-wrap items-center gap-3 border-t border-line pt-8">
          <CompleteToggle id={lesson.id} />
          <span className="text-sm text-muted">Lessons complete automatically when every exercise passes and you&apos;ve taken the quiz.</span>
        </div>
        <PrevNext prev={prev} next={next} />
      </article>
      <Toc headings={toc} />
    </div>
  );
}
