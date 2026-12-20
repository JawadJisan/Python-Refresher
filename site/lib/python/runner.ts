// Main-thread client for public/pyodide-worker.js.
// One job runs at a time; Stop/timeout terminates the worker and the next job starts a fresh one.

export interface TestResult {
  name: string;
  outcome: "passed" | "failed" | "error" | "skipped";
  message: string;
}

export interface JobHandlers {
  onStdout?: (text: string) => void;
  onStderr?: (text: string) => void;
  onStatus?: (text: string) => void;
}

export interface JobResult {
  ok: boolean;
  stopped?: boolean;
  timedOut?: boolean;
  results?: TestResult[];
}

type Job =
  | { type: "run"; files: Record<string, string>; entry: string; stdin?: string; packages?: string[] }
  | { type: "test"; files: Record<string, string>; testPath: string; packages?: string[] };

interface Active {
  id: number;
  handlers: JobHandlers;
  resolve: (r: JobResult) => void;
  timer: ReturnType<typeof setTimeout>;
}

type State = { busy: boolean; ready: boolean; status: string };

let worker: Worker | null = null;
let active: Active | null = null;
let nextId = 1;
let state: State = { busy: false, ready: false, status: "" };
const listeners = new Set<() => void>();

function setState(patch: Partial<State>) {
  state = { ...state, ...patch };
  listeners.forEach((l) => l());
}

export const runnerStore = {
  subscribe(listener: () => void) {
    listeners.add(listener);
    return () => listeners.delete(listener);
  },
  getSnapshot: () => state,
  getServerSnapshot: () => state,
};

function getWorker(): Worker {
  if (worker) return worker;
  worker = new Worker("/pyodide-worker.js", { type: "module" });
  worker.onmessage = (event: MessageEvent) => {
    const msg = event.data as {
      id: number;
      type: string;
      text?: string;
      ok?: boolean;
      results?: TestResult[];
    };
    if (!active || msg.id !== active.id) return;
    const { handlers } = active;
    if (msg.type === "stdout") handlers.onStdout?.(msg.text ?? "");
    else if (msg.type === "stderr") handlers.onStderr?.(msg.text ?? "");
    else if (msg.type === "status") {
      handlers.onStatus?.(msg.text ?? "");
      setState({ status: msg.text ?? "" });
    } else if (msg.type === "done") finish({ ok: Boolean(msg.ok), results: msg.results });
  };
  worker.onerror = (event) => {
    active?.handlers.onStderr?.(`Python worker crashed: ${event.message}\n`);
    killWorker();
    finish({ ok: false });
  };
  return worker;
}

function killWorker() {
  worker?.terminate();
  worker = null;
  setState({ ready: false });
}

function finish(result: JobResult) {
  if (!active) return;
  clearTimeout(active.timer);
  const { resolve } = active;
  active = null;
  setState({ busy: false, status: "", ready: worker !== null });
  resolve(result);
}

function start(job: Job | { type: "preload" }, handlers: JobHandlers, timeoutMs: number): Promise<JobResult> {
  if (active) stop();
  return new Promise((resolve) => {
    const id = nextId++;
    const timer = setTimeout(() => {
      handlers.onStderr?.(`\n⏱ Stopped after ${timeoutMs / 1000}s: is there an infinite loop?\n`);
      killWorker();
      finish({ ok: false, timedOut: true });
    }, timeoutMs);
    active = { id, handlers, resolve, timer };
    setState({ busy: true });
    getWorker().postMessage({ id, ...job });
  });
}

/** Run a script. `files` maps paths to code; `entry` is the file to execute. */
export function runPython(
  job: Omit<Extract<Job, { type: "run" }>, "type">,
  handlers: JobHandlers = {},
  timeoutMs = 60_000,
) {
  return start({ type: "run", ...job }, handlers, timeoutMs);
}

/** Run a pytest file inside the browser. */
export function testPython(
  job: Omit<Extract<Job, { type: "test" }>, "type">,
  handlers: JobHandlers = {},
  timeoutMs = 90_000,
) {
  return start({ type: "test", ...job }, handlers, timeoutMs);
}

/** Start downloading Pyodide in the background (e.g. when an editor scrolls into view). */
export function preloadPython() {
  if (worker || active) return;
  void start({ type: "preload" }, {}, 120_000).then(() => setState({ ready: true }));
}

/** Stop the current job by killing the worker. */
export function stop() {
  if (!active) return;
  active.handlers.onStderr?.("\n■ Stopped.\n");
  killWorker();
  finish({ ok: false, stopped: true });
}
