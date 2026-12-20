// Shared, serialisable content types (safe to import from client components).

export type Runtime = "browser" | "local";

export interface SourceFile {
  /** Path relative to the lesson/project folder, e.g. "examples/hello.py" */
  path: string;
  code: string;
}

export interface Exercise {
  /** Module name without .py, e.g. "ex01_swap" */
  name: string;
  number: number;
  title: string;
  /** Docstring body (without the title line) */
  prompt: string;
  starter: string;
  solution: string;
  test: string;
}

export type QuizQuestion =
  | { type: "mcq"; q: string; code?: string; choices: string[]; answer: number; explain: string }
  | { type: "output"; q: string; code: string; answer: string; explain: string }
  | { type: "short"; q: string; code?: string; answer: string[]; explain: string };

export interface Heading {
  depth: 2 | 3;
  text: string;
  id: string;
}

export interface LessonMeta {
  /** Stable id used for progress, e.g. "basics/variables-and-types" */
  id: string;
  kind: "lesson";
  moduleSlug: string;
  slug: string;
  title: string;
  summary: string;
  runtime: Runtime;
  /** Global position in the course (1-based) */
  position: number;
  exerciseCount: number;
  href: string;
}

export interface Lesson extends LessonMeta {
  dir: string;
  packages: string[];
  /** "local" when the exercise tests need a real Python (threads, servers, GUI) */
  exerciseRuntime: Runtime;
  body: string;
  headings: Heading[];
  examples: SourceFile[];
  exercises: Exercise[];
  quiz: QuizQuestion[];
  originals: SourceFile[];
}

export interface ProjectMeta {
  id: string;
  kind: "project";
  moduleSlug: string;
  slug: string;
  title: string;
  summary: string;
  runtime: Runtime;
  href: string;
}

export interface Project extends ProjectMeta {
  dir: string;
  packages: string[];
  skills: string[];
  spec: string;
  guide: string;
  starter: SourceFile[];
  solution: SourceFile[];
  tests: SourceFile[];
}

export interface ModuleMeta {
  slug: string;
  /** "M1", "M0", or "PyQt" for optional modules */
  code: string;
  number: number;
  title: string;
  summary: string;
  optional: boolean;
  lessons: LessonMeta[];
  projects: ProjectMeta[];
}

export interface Pitfall {
  id: string;
  title: string;
  module: string;
  tags: string[];
  source: string;
  problem: string;
  cause: string;
  fix: string;
  /** Extra markdown after the bullet fields */
  notes: string;
}

export interface SearchDoc {
  id: string;
  kind: "lesson" | "project" | "pitfall";
  title: string;
  summary: string;
  module: string;
  text: string;
  href: string;
}
