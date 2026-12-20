import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import ExerciseCard from "@/components/ExerciseCard";
import { CompleteToggle, CopyLink } from "@/components/LessonActions";
import Markdown from "@/components/Markdown";
import PrevNext from "@/components/PrevNext";
import Toc from "@/components/Toc";
import { extractHeadings, getCourse, getModule, getNeighbours, getProject, getTestingHelperSource } from "@/lib/content";
import Highlighted from "@/components/Highlighted";
import Inline from "@/components/Inline";

// Every real slug is prerendered from generateStaticParams; unknown slugs 404, so
// blocking on params (instead of a Suspense fallback) is intended.
export const instant = false;

export function generateStaticParams() {
  return getCourse().projects.map((p) => ({ project: p.slug }));
}

export async function generateMetadata({ params }: PageProps<"/projects/[project]">): Promise<Metadata> {
  const project = getProject((await params).project);
  return project ? { title: `★ ${project.title}`, description: project.summary } : {};
}

export default async function ProjectPage({ params }: PageProps<"/projects/[project]">) {
  const project = getProject((await params).project);
  if (!project) notFound();
  const mod = getModule(project.moduleSlug)!;
  const { prev, next } = getNeighbours(project.id);

  // Browser projects get a live editor wired to the project's tests. Multi-file projects get
  // one tab per file; main.py (or the file with the game loop) opens first.
  const editable = project.starter.filter((f) => f.path.endsWith(".py"));
  const starter = editable.find((f) => f.path === "main.py") ?? editable[0];
  const others = editable.filter((f) => f !== starter);
  const name = starter?.path.replace(/\.py$/, "") ?? "";
  const test = project.tests.find((t) => /(^|\/)test_[^/]*\.py$/.test(t.path));
  const solution = project.solution.find((s) => s.path === starter?.path);
  const multi = others.length > 0 || project.tests.length > 1;
  const runnable = project.runtime === "browser" && starter && test;

  const toc = [
    { depth: 2 as const, text: "Spec", id: "spec" },
    ...extractHeadings(project.spec).filter((h) => h.depth === 2),
    { depth: 2 as const, text: "Build it", id: "build-it" },
    { depth: 2 as const, text: "Step-by-step guide", id: "guide" },
  ];

  return (
    <div className="flex gap-10">
      <article className="min-w-0 max-w-3xl flex-1">
        <Link href={`/learn/${mod.slug}`} className="text-sm font-semibold text-accent hover:underline">
          ← {mod.code} · {mod.title}
        </Link>
        <p className="eyebrow mt-6">★ Project</p>
        <h1 className="mt-2 font-display text-4xl font-bold tracking-tight sm:text-5xl">{project.title}</h1>
        <p className="mt-4 text-lg text-muted">
          <Inline text={project.summary} />
        </p>
        <div className="mt-5 flex flex-wrap items-center gap-2">
          {project.skills.map((s) => (
            <span key={s} className="chip">
              {s}
            </span>
          ))}
          <CopyLink />
        </div>

        <div className="prose mt-8">
          <h2 id="spec">Spec</h2>
          <Markdown tryable={false}>{project.spec}</Markdown>
        </div>

        <section className="mt-12">
          <h2 id="build-it" className="font-display text-[1.75rem] font-bold tracking-tight">
            Build it
          </h2>
          <p className="mt-2 text-muted">
            Locally: open <code className="rounded-md bg-surface-2 px-1.5 font-mono text-sm">{project.dir}/starter/</code> and run{" "}
            <code className="rounded-md bg-surface-2 px-1.5 font-mono text-sm">uv run pytest {project.dir}</code>.
          </p>
          {runnable ? (
            <ExerciseCard
              itemId={project.id}
              exercise={{ name, number: 1, title: project.title, starter: starter.code, solution: solution?.code ?? "", test: test.code }}
              prompt={
                <p>
                  Write your solution here and press <strong>Check</strong> to run <code>{test.path}</code>. To play the game, press Run and put your answers
                  in the stdin box. Your code is saved in this browser.
                </p>
              }
              helperSource={getTestingHelperSource()}
              totalExercises={1}
              hasQuiz={false}
              starterDir="starter"
              testFileName={test.path}
              extraFiles={others}
              extraSolutions={others.map((f) => project.solution.find((s) => s.path === f.path)).filter((s) => s !== undefined)}
              tests={multi ? project.tests : undefined}
              packages={project.packages}
            />
          ) : (
            <div className="mt-4 space-y-4">
              {project.starter.map((f) => (
                <details key={f.path} className="card p-4" open>
                  <summary className="cursor-pointer font-mono text-sm">starter/{f.path}</summary>
                  <Highlighted code={f.code} className="code-block mt-3 overflow-hidden rounded-xl bg-code" />
                </details>
              ))}
            </div>
          )}
        </section>

        <div className="prose mt-12">
          <h2 id="guide">Step-by-step guide</h2>
          <Markdown tryable={false}>{project.guide.replace(/^# .*\n/, "")}</Markdown>
        </div>

        <div className="mt-14 flex flex-wrap items-center gap-3 border-t border-line pt-8">
          <CompleteToggle id={project.id} />
        </div>
        <PrevNext prev={prev} next={next} />
      </article>
      <Toc headings={toc} />
    </div>
  );
}
