import Link from "next/link";
import CodeRunner from "@/components/CodeRunner";
import CourseProgress from "@/components/CourseProgress";
import ModuleCard from "@/components/ModuleCard";
import MultiverseHero from "@/components/multiverse/MultiverseHero";
import { getConceptOutline } from "@/lib/concepts";
import { getCourse, getModules, getPitfalls } from "@/lib/content";

const HERO_CODE = `# Edit me, then press Run (or Ctrl+Enter)
langs = {"JavaScript": 1995, "Python": 1991}

for name, year in sorted(langs.items(), key=lambda kv: kv[1]):
    print(f"{name:<12} born {year}, {2026 - year} years ago")

squares = [n * n for n in range(1, 6)]
print("squares:", squares)
`;

export default function Home() {
  const modules = getModules();
  const { lessons, projects } = getCourse();
  const order = modules.flatMap((m) => [...m.lessons, ...m.projects]);
  const pitfallCount = getPitfalls().length;

  return (
    <>
      <MultiverseHero data={getConceptOutline()} />
      <div className="mx-auto max-w-[90rem] px-4 sm:px-6">
        <section className="grid items-center gap-10 py-14 lg:grid-cols-[1fr_1.1fr] lg:py-20">
          <div>
            <p className="eyebrow">Python for JavaScript developers</p>
            <h2 className="mt-3 font-display text-5xl font-bold leading-[1.02] tracking-tight sm:text-6xl">
              Python, refreshed.
              <br />
              <span className="text-accent">See it run.</span>
            </h2>
            <p className="mt-5 max-w-xl text-lg leading-relaxed text-muted">
              Short lessons that compare every idea with the JavaScript you already know. Runnable examples, exercises checked by real pytest tests, and recall quizzes,
              all running in your browser. No install needed.
            </p>
            <div className="mt-8">
              <CourseProgress items={order} />
            </div>
            <dl className="mt-10 flex flex-wrap gap-8 text-sm">
              {[
                [lessons.length, "lessons"],
                [lessons.reduce((n, l) => n + l.exercises.length, 0), "tested exercises"],
                [projects.length, "★ projects"],
                [pitfallCount, "real pitfalls"],
              ].map(([n, label]) => (
                <div key={label as string}>
                  <dt className="font-display text-3xl font-bold">{n}</dt>
                  <dd className="text-muted">{label}</dd>
                </div>
              ))}
            </dl>
          </div>
          <div>
            <CodeRunner files={[{ path: "hello.py", code: HERO_CODE }]} />
          </div>
        </section>

        <section className="border-t border-line py-14">
          <div className="flex flex-wrap items-end justify-between gap-4">
            <div>
              <p className="eyebrow">The course</p>
              <h2 className="mt-2 font-display text-3xl font-bold tracking-tight">Your learning path</h2>
            </div>
            <Link href="/learn" className="text-sm font-semibold text-accent hover:underline">
              See all modules →
            </Link>
          </div>
          <div className="mt-8 grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
            {modules
              .filter((m) => !m.optional)
              .map((m) => (
                <ModuleCard key={m.slug} module={m} />
              ))}
          </div>
        </section>

        <section className="border-t border-line py-14">
          <p className="eyebrow">Practice</p>
          <h2 className="mt-2 font-display text-3xl font-bold tracking-tight">Play with what you learned</h2>
          <div className="mt-8 grid gap-4 md:grid-cols-3">
            {[
              { href: "/projects", title: "★ Projects", body: "Madlibs to a FastAPI CRUD app. Each one has a spec, starter code, a guide and tests." },
              { href: "/pitfalls", title: "Common pitfalls", body: "Real bugs from real practice code, with the cause and the fix. Built from stuck-log.md." },
              { href: "/playground", title: "Playground", body: "A scratch editor. Share any snippet with a link, which works great for teaching." },
            ].map((c) => (
              <Link key={c.href} href={c.href} className="card group p-6 transition hover:-translate-y-0.5 hover:border-accent">
                <h3 className="font-display text-xl font-bold group-hover:text-accent">{c.title}</h3>
                <p className="mt-2 text-muted">{c.body}</p>
              </Link>
            ))}
          </div>
        </section>
      </div>
    </>
  );
}
