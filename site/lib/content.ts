// Build-time content layer: reads ../curriculum, ../stuck-log.md and ../pyrefresh_testing.
// Everything here uses synchronous fs so Next.js can prerender every page (see the
// "Predictable values" section of the Cache Components docs).
import fs from "node:fs";
import path from "node:path";
import GithubSlugger from "github-slugger";
import YAML from "yaml";
import type {
  Exercise,
  Heading,
  Lesson,
  LessonMeta,
  ModuleMeta,
  Pitfall,
  Project,
  ProjectMeta,
  QuizQuestion,
  Runtime,
  SearchDoc,
  SourceFile,
} from "./types";

export const REPO_ROOT = process.env.CONTENT_ROOT
  ? path.resolve(process.env.CONTENT_ROOT)
  : path.resolve(process.cwd(), "..");
const CURRICULUM = path.join(REPO_ROOT, "curriculum");

// ---------- small helpers ----------

const read = (file: string) => fs.readFileSync(file, "utf-8").replace(/\r\n/g, "\n");
const isDir = (p: string) => fs.existsSync(p) && fs.statSync(p).isDirectory();
const listDir = (dir: string) => (isDir(dir) ? fs.readdirSync(dir).sort() : []);

/** "m01-basics" -> "basics", "03-user-input" -> "user-input" */
export const stripPrefix = (name: string) => name.replace(/^[a-z]?\d+-/, "");

function frontmatter(text: string): { meta: Record<string, unknown>; body: string } {
  const m = text.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) return { meta: {}, body: text };
  return { meta: (YAML.parse(m[1]) ?? {}) as Record<string, unknown>, body: m[2] };
}

function readPyFiles(dir: string, base = dir): SourceFile[] {
  const out: SourceFile[] = [];
  for (const name of listDir(dir)) {
    const full = path.join(dir, name);
    if (name === "__pycache__") continue;
    if (isDir(full)) out.push(...readPyFiles(full, base));
    else if (/\.(py|txt|csv|json)$/.test(name)) {
      out.push({ path: path.relative(base, full).replace(/\\/g, "/"), code: read(full) });
    }
  }
  return out;
}

/** Headings (## and ###) outside fenced code, with the same ids rehype-slug will generate. */
export function extractHeadings(markdown: string): Heading[] {
  const slugger = new GithubSlugger();
  const headings: Heading[] = [];
  let inFence = false;
  for (const line of markdown.split("\n")) {
    if (/^\s*(```|~~~)/.test(line)) inFence = !inFence;
    if (inFence) continue;
    const m = line.match(/^(#{2,3})\s+(.+?)\s*#*\s*$/);
    if (m) {
      const text = m[2].replace(/`([^`]+)`/g, "$1").replace(/\*\*?([^*]+)\*\*?/g, "$1");
      headings.push({ depth: m[1].length as 2 | 3, text, id: slugger.slug(text) });
    }
  }
  return headings;
}

/** Split a Python file into its leading docstring and the code after it. */
export function splitDocstring(source: string): { doc: string; code: string } {
  const m = source.match(/^\s*(?:"""([\s\S]*?)"""|'''([\s\S]*?)''')\s*\n?/);
  if (!m) return { doc: "", code: source };
  return { doc: (m[1] ?? m[2] ?? "").trim(), code: source.slice(m[0].length).replace(/^\n+/, "") };
}

function dedent(text: string): string {
  const lines = text.split("\n");
  const indents = lines.filter((l) => l.trim()).map((l) => l.match(/^ */)![0].length);
  const min = indents.length ? Math.min(...indents) : 0;
  return lines.map((l) => l.slice(min)).join("\n");
}

function normaliseQuiz(raw: unknown): QuizQuestion[] {
  const questions = ((raw as { questions?: unknown[] })?.questions ?? []) as Record<string, unknown>[];
  return questions.map((q) => {
    const code = q.code ? String(q.code).replace(/\n$/, "") : undefined;
    const base = { q: String(q.q ?? ""), explain: String(q.explain ?? ""), ...(code ? { code } : {}) };
    if (q.type === "mcq") {
      return { type: "mcq", ...base, choices: (q.choices as unknown[]).map(String), answer: Number(q.answer) };
    }
    if (q.type === "output") {
      return { type: "output", ...base, code: code ?? "", answer: String(q.answer) };
    }
    const answers = Array.isArray(q.answer) ? q.answer : [q.answer];
    return { type: "short", ...base, answer: answers.map(String) };
  });
}

// ---------- lessons & projects ----------

function loadExercises(dir: string): Exercise[] {
  const exDir = path.join(dir, "exercises");
  return listDir(exDir)
    .filter((f) => /^ex\d+.*\.py$/.test(f))
    .map((file) => {
      const name = file.replace(/\.py$/, "");
      const { doc, code } = splitDocstring(read(path.join(exDir, file)));
      const [first = "", ...rest] = doc.split("\n");
      const title = first.includes("·") ? first.split("·").slice(1).join("·").trim() : first.trim();
      const solutionFile = path.join(dir, "solutions", file);
      const testFile = path.join(dir, "tests", `test_${file}`);
      return {
        name,
        number: Number(name.match(/^ex(\d+)/)?.[1] ?? 0),
        title,
        prompt: dedent(rest.join("\n")).trim(),
        starter: code,
        solution: fs.existsSync(solutionFile) ? splitDocstring(read(solutionFile)).code : "",
        test: fs.existsSync(testFile) ? read(testFile) : "",
      };
    });
}

function loadLesson(moduleDir: string, folder: string, moduleSlug: string): Omit<Lesson, "position"> {
  const dir = path.join(moduleDir, folder);
  const { meta, body } = frontmatter(read(path.join(dir, "lesson.md")));
  const slug = stripPrefix(folder);
  const exercises = loadExercises(dir);
  const originals = ((meta.originals as string[] | undefined) ?? [])
    .map((name) => path.join(moduleDir, "originals", name))
    .filter((p) => fs.existsSync(p))
    .map((p) => ({ path: path.basename(p), code: read(p) }));
  const quizFile = path.join(dir, "quiz.yaml");
  return {
    id: `${moduleSlug}/${slug}`,
    kind: "lesson",
    moduleSlug,
    slug,
    dir: path.relative(REPO_ROOT, dir).replace(/\\/g, "/"),
    title: String(meta.title ?? slug),
    summary: String(meta.summary ?? ""),
    runtime: (meta.runtime as Runtime) ?? "browser",
    packages: (meta.packages as string[] | undefined) ?? [],
    exerciseRuntime: (meta.exercise_runtime as Runtime) ?? "browser",
    href: `/learn/${moduleSlug}/${slug}`,
    exerciseCount: exercises.length,
    body,
    headings: extractHeadings(body),
    examples: readPyFiles(path.join(dir, "examples")).map((f) => ({ ...f, path: `examples/${f.path}` })),
    exercises,
    quiz: fs.existsSync(quizFile) ? normaliseQuiz(YAML.parse(read(quizFile))) : [],
    originals,
  };
}

function loadProject(moduleDir: string, folder: string, moduleSlug: string): Project {
  const dir = path.join(moduleDir, "projects", folder);
  const specFile = path.join(dir, "SPEC.md");
  const guideFile = path.join(dir, "GUIDE.md");
  const { meta, body } = frontmatter(fs.existsSync(specFile) ? read(specFile) : "");
  return {
    id: `project/${folder}`,
    kind: "project",
    moduleSlug,
    slug: folder,
    dir: path.relative(REPO_ROOT, dir).replace(/\\/g, "/"),
    title: String(meta.title ?? folder),
    summary: String(meta.summary ?? ""),
    runtime: (meta.runtime as Runtime) ?? "browser",
    skills: (meta.skills as string[] | undefined) ?? [],
    packages: (meta.packages as string[] | undefined) ?? [],
    href: `/projects/${folder}`,
    spec: body,
    guide: fs.existsSync(guideFile) ? read(guideFile) : "",
    starter: readPyFiles(path.join(dir, "starter")),
    solution: readPyFiles(path.join(dir, "solution")),
    tests: readPyFiles(path.join(dir, "tests")),
  };
}

// ---------- the course ----------

interface Course {
  modules: ModuleMeta[];
  lessons: Lesson[];
  projects: Project[];
}

let cache: Course | null = null;

export function getCourse(): Course {
  if (cache && process.env.NODE_ENV === "production") return cache;
  const modules: ModuleMeta[] = [];
  const lessons: Lesson[] = [];
  const projects: Project[] = [];

  for (const folder of listDir(CURRICULUM)) {
    const moduleDir = path.join(CURRICULUM, folder);
    const metaFile = path.join(moduleDir, "module.yaml");
    if (!fs.existsSync(metaFile)) continue; // modules still being written
    const meta = (YAML.parse(read(metaFile)) ?? {}) as Record<string, unknown>;
    const slug = stripPrefix(folder);
    const optional = folder.startsWith("x") || Boolean(meta.optional);
    const number = Number(folder.match(/\d+/)?.[0] ?? 0);

    const moduleLessons = listDir(moduleDir)
      .filter((f) => /^\d\d-/.test(f) && fs.existsSync(path.join(moduleDir, f, "lesson.md")))
      .map((f) => {
        const lesson = { ...loadLesson(moduleDir, f, slug), position: lessons.length + 1 };
        lessons.push(lesson);
        return lesson;
      });
    const moduleProjects = listDir(path.join(moduleDir, "projects"))
      .filter((f) => isDir(path.join(moduleDir, "projects", f)))
      .map((f) => {
        const project = loadProject(moduleDir, f, slug);
        projects.push(project);
        return project;
      });

    modules.push({
      slug,
      code: optional ? String(meta.code ?? "Extra") : `M${number}`,
      number,
      title: String(meta.title ?? slug),
      summary: String(meta.summary ?? ""),
      optional,
      lessons: moduleLessons.map(toLessonMeta),
      projects: moduleProjects.map(toProjectMeta),
    });
  }
  cache = { modules, lessons, projects };
  return cache;
}

export function toLessonMeta(l: Lesson): LessonMeta {
  const { id, kind, moduleSlug, slug, title, summary, runtime, position, exerciseCount, href } = l;
  return { id, kind, moduleSlug, slug, title, summary, runtime, position, exerciseCount, href };
}

export function toProjectMeta(p: Project): ProjectMeta {
  const { id, kind, moduleSlug, slug, title, summary, runtime, href } = p;
  return { id, kind, moduleSlug, slug, title, summary, runtime, href };
}

export const getModules = () => getCourse().modules;
export const getModule = (slug: string) => getCourse().modules.find((m) => m.slug === slug);
export const getLesson = (moduleSlug: string, slug: string) =>
  getCourse().lessons.find((l) => l.moduleSlug === moduleSlug && l.slug === slug);
export const getProject = (slug: string) => getCourse().projects.find((p) => p.slug === slug);

/**
 * "M4 · Collections" for any module folder, including ones that only hold originals so far
 * (stuck-log entries can point at modules that haven't been written yet).
 */
export function moduleLabel(slug: string): string {
  const mod = getModule(slug);
  if (mod) return `${mod.code} · ${mod.title}`;
  const folder = listDir(CURRICULUM).find((f) => stripPrefix(f) === slug);
  if (!folder) return slug;
  const title = slug.replace(/-/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
  return `${folder.startsWith("x") ? "Extra" : `M${Number(folder.match(/\d+/)?.[0] ?? 0)}`} · ${title}`;
}

/** Previous/next items in reading order (lessons, then that module's projects). */
export function getNeighbours(id: string): { prev?: LessonMeta | ProjectMeta; next?: LessonMeta | ProjectMeta } {
  const order = getCourse().modules.flatMap((m) => [...m.lessons, ...m.projects]);
  const i = order.findIndex((item) => item.id === id);
  return { prev: order[i - 1], next: order[i + 1] };
}

/** The repo's pyrefresh_testing helper, shipped to the browser so tests run unchanged. */
export function getTestingHelperSource(): string {
  return read(path.join(REPO_ROOT, "pyrefresh_testing", "__init__.py"));
}

// ---------- pitfalls (stuck-log.md) ----------

export function getPitfalls(): Pitfall[] {
  const file = path.join(REPO_ROOT, "stuck-log.md");
  if (!fs.existsSync(file)) return [];
  const text = read(file);
  // Entries start after the first horizontal rule; the intro contains a format template.
  const start = text.search(/^---\s*$/m);
  const entries = (start >= 0 ? text.slice(start) : text).split(/^### /m).slice(1);
  const slugger = new GithubSlugger();

  return entries.map((chunk) => {
    const [titleLine, ...rest] = chunk.split("\n");
    const fields: Record<string, string> = {};
    const notes: string[] = [];
    for (const line of rest) {
      const m = line.match(/^- \*\*(\w+):\*\*\s*(.*)$/);
      if (m) fields[m[1].toLowerCase()] = m[2].trim();
      else notes.push(line);
    }
    const title = titleLine.trim();
    return {
      id: slugger.slug(title),
      title,
      module: stripPrefix(fields.module ?? ""),
      tags: (fields.tags ?? "").split(",").map((t) => t.trim()).filter(Boolean),
      source: fields.source ?? "",
      problem: fields.problem ?? "",
      cause: fields.cause ?? "",
      fix: fields.fix ?? "",
      notes: notes.join("\n").replace(/^\s*---\s*$/m, "").trim(),
    };
  });
}

// ---------- search ----------

function plainText(markdown: string): string {
  return markdown
    .replace(/```[\s\S]*?```/g, " ")
    .replace(/`([^`]+)`/g, "$1")
    .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/[#*_>|-]+/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

export function getSearchDocs(): SearchDoc[] {
  const { lessons, projects } = getCourse();
  const moduleName = moduleLabel;
  return [
    ...lessons.map((l) => ({
      id: l.id,
      kind: "lesson" as const,
      title: l.title,
      summary: l.summary,
      module: moduleName(l.moduleSlug),
      text: [plainText(l.body), ...l.exercises.map((e) => `${e.title} ${e.prompt}`)].join(" "),
      href: l.href,
    })),
    ...projects.map((p) => ({
      id: p.id,
      kind: "project" as const,
      title: p.title,
      summary: p.summary,
      module: moduleName(p.moduleSlug),
      text: plainText(p.spec),
      href: p.href,
    })),
    ...getPitfalls().map((p) => ({
      id: `pitfall/${p.id}`,
      kind: "pitfall" as const,
      title: p.title,
      summary: p.problem,
      module: moduleName(p.module),
      text: `${p.tags.join(" ")} ${p.cause} ${p.fix}`,
      href: `/pitfalls#${p.id}`,
    })),
  ];
}
