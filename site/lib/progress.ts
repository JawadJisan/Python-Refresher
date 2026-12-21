// Progress lives in localStorage so it works without accounts.
// Shape is versioned ("pyrefresh:v1") so it can be migrated later.
import { useMemo, useSyncExternalStore } from "react";

const KEY = "pyrefresh:v1";
const DRAFT_PREFIX = "pyrefresh:draft:";

export interface ItemProgress {
  /** exercise name -> passed */
  exercises?: Record<string, boolean>;
  quiz?: { score: number; total: number };
  /** project tests passed */
  passed?: boolean;
  done?: boolean;
  /** Status picked on the concept map (done is stored in `done`) */
  status?: "learning" | "not-started";
  updatedAt?: number;
}

export interface ProgressState {
  version: 1;
  items: Record<string, ItemProgress>;
}

const EMPTY: ProgressState = { version: 1, items: {} };
let cached: ProgressState | null = null;
const listeners = new Set<() => void>();

function readStorage(): ProgressState {
  if (typeof window === "undefined") return EMPTY;
  try {
    const parsed = JSON.parse(localStorage.getItem(KEY) ?? "null");
    if (parsed && parsed.version === 1 && parsed.items) return parsed as ProgressState;
  } catch {
    /* corrupted: start fresh */
  }
  return EMPTY;
}

function getSnapshot(): ProgressState {
  if (!cached) cached = readStorage();
  return cached;
}

function write(next: ProgressState) {
  cached = next;
  localStorage.setItem(KEY, JSON.stringify(next));
  listeners.forEach((l) => l());
}

function subscribe(listener: () => void) {
  listeners.add(listener);
  const onStorage = (e: StorageEvent) => {
    if (e.key === KEY) {
      cached = readStorage();
      listener();
    }
  };
  window.addEventListener("storage", onStorage);
  return () => {
    listeners.delete(listener);
    window.removeEventListener("storage", onStorage);
  };
}

export function useProgress(): ProgressState {
  return useSyncExternalStore(subscribe, getSnapshot, () => EMPTY);
}

function update(id: string, fn: (item: ItemProgress) => ItemProgress) {
  const state = getSnapshot();
  const item = fn({ ...(state.items[id] ?? {}) });
  write({ ...state, items: { ...state.items, [id]: { ...item, updatedAt: Date.now() } } });
}

export const progress = {
  markExercise(lessonId: string, exercise: string, passed: boolean, totalExercises: number, hasQuiz: boolean) {
    update(lessonId, (item) => {
      if (item.status === "not-started") delete item.status;
      const exercises = { ...(item.exercises ?? {}), [exercise]: passed || Boolean(item.exercises?.[exercise]) };
      return { ...item, exercises, done: item.done || isComplete({ ...item, exercises }, totalExercises, hasQuiz) };
    });
  },
  saveQuiz(lessonId: string, score: number, total: number, totalExercises: number) {
    update(lessonId, (item) => {
      if (item.status === "not-started") delete item.status;
      const best = item.quiz && item.quiz.score > score ? item.quiz : { score, total };
      const next = { ...item, quiz: best };
      return { ...next, done: item.done || isComplete(next, totalExercises, true) };
    });
  },
  markProjectPassed(projectId: string) {
    update(projectId, (item) => ({ ...item, passed: true, done: true }));
  },
  setDone(id: string, done: boolean) {
    update(id, (item) => ({ ...item, done }));
  },
  /** Concept-map status: 0 not started, 1 learning, 2 done. "Done" is the same flag the lesson page sets. */
  setStatus(id: string, status: 0 | 1 | 2) {
    update(id, (item) => {
      if (status === 2) return { ...item, done: true, status: undefined };
      return { ...item, done: false, status: status === 1 ? "learning" : "not-started" };
    });
  },
  export(): string {
    return JSON.stringify(getSnapshot(), null, 2);
  },
  import(json: string) {
    const parsed = JSON.parse(json);
    if (!parsed || parsed.version !== 1 || typeof parsed.items !== "object") {
      throw new Error("That file doesn't look like a progress export.");
    }
    write(parsed as ProgressState);
  },
  reset() {
    write(EMPTY);
    Object.keys(localStorage)
      .filter((k) => k.startsWith(DRAFT_PREFIX))
      .forEach((k) => localStorage.removeItem(k));
    notifyDrafts();
  },
};

function isComplete(item: ItemProgress, totalExercises: number, hasQuiz: boolean) {
  const passed = Object.values(item.exercises ?? {}).filter(Boolean).length;
  return passed >= totalExercises && (!hasQuiz || Boolean(item.quiz));
}

export function exercisesPassed(item: ItemProgress | undefined) {
  return Object.values(item?.exercises ?? {}).filter(Boolean).length;
}

// ----- editor drafts (your code survives a reload) -----

const draftListeners = new Set<() => void>();
const notifyDrafts = () => draftListeners.forEach((l) => l());

export const drafts = {
  get(key: string): string | null {
    if (typeof window === "undefined") return null;
    return localStorage.getItem(DRAFT_PREFIX + key);
  },
  set(key: string, code: string) {
    localStorage.setItem(DRAFT_PREFIX + key, code);
    notifyDrafts();
  },
  clear(key: string) {
    localStorage.removeItem(DRAFT_PREFIX + key);
    notifyDrafts();
  },
};

function subscribeDrafts(listener: () => void) {
  draftListeners.add(listener);
  const onStorage = (e: StorageEvent) => {
    if (e.key?.startsWith(DRAFT_PREFIX)) listener();
  };
  window.addEventListener("storage", onStorage);
  return () => {
    draftListeners.delete(listener);
    window.removeEventListener("storage", onStorage);
  };
}

/** Saved draft for `key` (null on the server, before hydration, or when there is none). */
export function useDraft(key: string | undefined): string | null {
  return useSyncExternalStore(
    subscribeDrafts,
    () => (key ? drafts.get(key) : null),
    () => null,
  );
}

/** Saved drafts for several keys at once (same order as `keys`). */
export function useDrafts(keys: string[]): (string | null)[] {
  const snapshot = useSyncExternalStore(
    subscribeDrafts,
    () => JSON.stringify(keys.map((k) => drafts.get(k))),
    () => JSON.stringify(keys.map(() => null)),
  );
  return useMemo(() => JSON.parse(snapshot) as (string | null)[], [snapshot]);
}
