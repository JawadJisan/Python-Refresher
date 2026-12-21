// The concept map's data model (content/concepts.json) and the graph maths every view shares.
// Pure and client-safe: no fs, no React.
import type { ItemProgress } from "./progress";

export type DemoName = "slice" | "for" | "recursion" | "decorator" | "generator";

export interface MapModule {
  id: string;
  /** "M5" */
  code: string;
  title: string;
  color: string;
}

export interface Concept {
  /** Same id as the lesson ("strings/indexing-and-slicing"), so progress is shared */
  id: string;
  title: string;
  module: string;
  summary: string;
  prerequisites: string[];
  /** Runnable example (entry file) */
  code: string;
  /** Other files of a multi-file example, by relative path */
  files?: Record<string, string>;
  /** false when the lesson needs a real Python (threads, servers) */
  runnable: boolean;
  packages: string[];
  lesson: string;
  quiz: string | null;
  demo: DemoName | null;
}

export interface ConceptMapData {
  modules: MapModule[];
  concepts: Concept[];
}

/** 0 = not started, 1 = learning, 2 = done */
export type Status = 0 | 1 | 2;
export const STATUS_LABELS = ["Not started", "Learning", "Done"] as const;

/** A lesson's map status, derived from the same progress record the lesson page writes. */
export function conceptStatus(item: ItemProgress | undefined): Status {
  if (!item) return 0;
  if (item.done) return 2;
  if (item.status === "not-started") return 0;
  if (item.status === "learning") return 1;
  const started = Object.values(item.exercises ?? {}).some(Boolean) || Boolean(item.quiz);
  return started ? 1 : 0;
}

export class ConceptGraph {
  readonly modules: MapModule[];
  readonly concepts: Concept[];
  readonly byId = new Map<string, Concept>();
  readonly moduleById = new Map<string, MapModule & { index: number; concepts: Concept[] }>();
  private readonly unlocksOf = new Map<string, Concept[]>();

  constructor(data: ConceptMapData) {
    this.modules = data.modules;
    this.concepts = data.concepts;
    data.modules.forEach((m, index) => this.moduleById.set(m.id, { ...m, index, concepts: [] }));
    for (const c of data.concepts) {
      this.byId.set(c.id, c);
      this.moduleById.get(c.module)?.concepts.push(c);
      this.unlocksOf.set(c.id, []);
    }
    for (const c of data.concepts) {
      for (const p of c.prerequisites) this.unlocksOf.get(p)?.push(c);
    }
  }

  get(id: string): Concept {
    const c = this.byId.get(id);
    if (!c) throw new Error(`Unknown concept ${id}`);
    return c;
  }

  moduleOf(id: string) {
    return this.moduleById.get(this.get(id).module)!;
  }

  colorOf(id: string): string {
    return this.moduleOf(id).color;
  }

  /** Every concept you need before `id` (transitively), excluding `id`. */
  ancestors(id: string): Set<string> {
    const out = new Set<string>();
    const visit = (i: string) => {
      for (const p of this.byId.get(i)?.prerequisites ?? []) {
        if (!out.has(p)) {
          out.add(p);
          visit(p);
        }
      }
    };
    visit(id);
    return out;
  }

  /** Concepts that list `id` as a prerequisite. */
  unlocks(id: string): Concept[] {
    return this.unlocksOf.get(id) ?? [];
  }

  /** Everything `id` powers, transitively, with how many "unlocks" steps away it is (`id` itself is 0). */
  descendants(id: string): Map<string, number> {
    const depth = new Map([[id, 0]]);
    const queue = [id];
    while (queue.length) {
      const x = queue.shift()!;
      for (const u of this.unlocks(x)) {
        if (!depth.has(u.id)) {
          depth.set(u.id, depth.get(x)! + 1);
          queue.push(u.id);
        }
      }
    }
    return depth;
  }

  /** Every concept on some prerequisite path from `from` to `to`, in learning order. */
  pathBetween(from: string, to: string): string[] {
    const after = this.descendants(from);
    const before = new Set([...this.ancestors(to), to]);
    return this.topoSort([...before].filter((id) => after.has(id)));
  }

  /** `ids` in learning order: prerequisites first, ties broken by course order. */
  topoSort(ids: Iterable<string>): string[] {
    const set = new Set(ids);
    const order = new Map(this.concepts.map((c, i) => [c.id, i]));
    const seen = new Set<string>();
    const out: string[] = [];
    const visit = (i: string) => {
      if (seen.has(i)) return;
      seen.add(i);
      this.get(i)
        .prerequisites.filter((p) => set.has(p))
        .sort((a, b) => order.get(a)! - order.get(b)!)
        .forEach(visit);
      out.push(i);
    };
    [...set].sort((a, b) => order.get(a)! - order.get(b)!).forEach(visit);
    return out;
  }

  /** Not started yet and at least one prerequisite isn't started either: shown dimmed. */
  isLocked(id: string, statusOf: (id: string) => Status): boolean {
    return statusOf(id) === 0 && this.get(id).prerequisites.some((p) => statusOf(p) === 0);
  }

  /** Share of a module's concepts that are done (0..1). */
  moduleFraction(moduleId: string, statusOf: (id: string) => Status): number {
    const list = this.moduleById.get(moduleId)?.concepts ?? [];
    return list.length ? list.filter((c) => statusOf(c.id) === 2).length / list.length : 0;
  }

  /** Case-insensitive lookup by exact title, then id, then partial title. */
  find(query: string): Concept | undefined {
    const q = query.trim().toLowerCase();
    if (!q) return undefined;
    return (
      this.concepts.find((c) => c.title.toLowerCase() === q) ??
      this.concepts.find((c) => c.id === q) ??
      this.concepts.find((c) => c.title.toLowerCase().includes(q) || c.id.includes(q))
    );
  }
}
