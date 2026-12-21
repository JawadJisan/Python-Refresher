/* Python runtime for the playground (module Web Worker).
 *
 * Protocol (main -> worker):
 *   { id, type: "run",  files: {path: code}, entry: "main.py", stdin: "line1\nline2", packages: [] }
 *   { id, type: "test", files: {path: code}, testPath: "lesson/tests/test_x.py", packages: [] }
 *   { id, type: "preload" }
 * Worker -> main:
 *   { id, type: "status", text }            loading / installing messages
 *   { id, type: "stdout" | "stderr", text } streamed output
 *   { id, type: "done", ok, results? }      run finished (results for "test")
 *
 * The main thread stops runaway code by terminating this worker and starting a new one.
 */
const PYODIDE_VERSION = "314.0.8";
const INDEX_URL = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

const decoder = { out: new TextDecoder(), err: new TextDecoder() };
let currentId = null;
let muteStdout = false;
let pyodideReady = null;

const post = (msg) => self.postMessage({ id: currentId, ...msg });

const BOOTSTRAP = String.raw`
import builtins, json, os, shutil, sys, traceback

WORK = "/home/pyodide/work"
_stdin_lines = []

def _input(prompt=""):
    sys.stdout.write(str(prompt))
    sys.stdout.flush()
    if not _stdin_lines:
        raise EOFError("input() ran out of lines: type your answers in the stdin box, one per line")
    line = _stdin_lines.pop(0)
    sys.stdout.write(line + "\n")   # echo, so the transcript reads like a terminal
    return line

builtins.input = _input

def _prepare(files, stdin=""):
    for name, mod in list(sys.modules.items()):
        f = getattr(mod, "__file__", None) or ""
        if f.startswith(WORK) or name.startswith("_pyrefresh_") or name.startswith("pyrefresh_testing"):
            del sys.modules[name]
    shutil.rmtree(WORK, ignore_errors=True)
    os.makedirs(WORK, exist_ok=True)
    for rel, content in files.items():
        path = os.path.join(WORK, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)
    os.chdir(WORK)
    for p in (WORK,):
        if p in sys.path:
            sys.path.remove(p)
    sys.path.insert(0, WORK)
    builtins.input = _input
    _stdin_lines[:] = stdin.splitlines()

def _print_user_traceback(exc):
    """Print a traceback without the playground's own frames."""
    te = traceback.TracebackException.from_exception(exc)
    te.stack = traceback.StackSummary.from_list(
        [f for f in te.stack if not f.filename.startswith(("/lib/", "<exec>")) and "_pyodide" not in f.filename]
    )
    sys.stderr.write("".join(te.format()))

async def _run(files, entry, stdin):
    from pyodide.code import eval_code_async
    _prepare(files, stdin)
    entry_dir = os.path.dirname(os.path.join(WORK, entry))
    if entry_dir not in sys.path:
        sys.path.insert(0, entry_dir)
    source = files[entry]
    ns = {"__name__": "__main__", "__file__": os.path.join(WORK, entry)}
    try:
        await eval_code_async(source, globals=ns, filename=entry)
        return True
    except SystemExit as exc:
        return exc.code in (None, 0)
    except BaseException as exc:
        sys.stdout.flush()
        _print_user_traceback(exc)
        return False
    finally:
        sys.stdout.flush()
        sys.stderr.flush()

def _test(files, test_path):
    import pytest
    _prepare(files)
    with open(os.path.join(WORK, "pytest.ini"), "w") as fh:
        fh.write("[pytest]\n")

    results = []

    class Collector:
        def pytest_collectreport(self, report):
            if report.failed:
                results.append({"name": "collecting tests", "outcome": "error",
                                "message": _trim(report.longreprtext)})

        def pytest_runtest_logreport(self, report):
            if report.when == "call" or report.failed:
                name = report.nodeid.split("::", 1)[-1]
                results.append({
                    "name": name,
                    "outcome": "error" if report.when != "call" else report.outcome,
                    "message": _trim(report.longreprtext) if report.failed else "",
                })

    code = pytest.main(
        [test_path, "-q", "--no-header", "-p", "no:cacheprovider", "--import-mode=importlib",
         "--tb=short", "-W", "ignore::pytest.PytestAssertRewriteWarning", "--rootdir", WORK],
        plugins=[Collector()],
    )
    return json.dumps({"exitCode": int(code), "results": results})

def _trim(text, limit=1800):
    text = text.replace(WORK + "/", "")
    return text if len(text) <= limit else text[:limit] + "\n…"
`;

async function getPyodide() {
  if (!pyodideReady) {
    pyodideReady = (async () => {
      post({ type: "status", text: "Loading Python (first run downloads ~10 MB)…" });
      // ES module build: works everywhere importScripts of the classic build may be blocked.
      const { loadPyodide } = await import(`${INDEX_URL}pyodide.mjs`);
      const py = await loadPyodide({ indexURL: INDEX_URL });
      py.setStdout({
        write: (buf) => {
          if (!muteStdout) post({ type: "stdout", text: decoder.out.decode(buf, { stream: true }) });
          return buf.length;
        },
      });
      py.setStderr({
        write: (buf) => {
          post({ type: "stderr", text: decoder.err.decode(buf, { stream: true }) });
          return buf.length;
        },
      });
      py.runPython(BOOTSTRAP);
      return py;
    })();
    pyodideReady.catch(() => {
      pyodideReady = null; // let the next run retry (e.g. after a network blip)
    });
  }
  return pyodideReady;
}

/* Call into Python with stack switching (JSPI) when the browser supports it. That lets
 * synchronous Python, such as asyncio.run() in a script or a test, wait on JS promises.
 * Without JSPI, callPromising fails with a stack-switching error, and the plain call is used. */
async function callPython(fn, ...args) {
  if (fn.callPromising) {
    try {
      return await fn.callPromising(...args);
    } catch (error) {
      if (!/stack switch|JSPI|WebAssembly\.(Suspending|promising)/i.test(String(error))) throw error;
    }
  }
  return await fn(...args);
}

async function loadPackages(py, files, extra) {
  const code = Object.values(files).join("\n");
  await py.loadPackagesFromImports(code, {
    messageCallback: (m) => m && post({ type: "status", text: m }),
    errorCallback: () => {},
  });
  if (extra && extra.length) {
    await py.loadPackage("micropip", { messageCallback: () => {}, errorCallback: () => {} });
    const micropip = py.pyimport("micropip");
    post({ type: "status", text: `Installing ${extra.join(", ")}…` });
    muteStdout = true; // micropip prints "Loading ..." lines that aren't the student's output
    try {
      await micropip.install(extra);
    } finally {
      muteStdout = false;
    }
  }
}

self.onmessage = async (event) => {
  const msg = event.data;
  currentId = msg.id;
  try {
    const py = await getPyodide();
    if (msg.type === "preload") {
      post({ type: "done", ok: true });
      return;
    }
    await loadPackages(py, msg.files, msg.packages);
    const files = py.toPy(msg.files);

    if (msg.type === "run") {
      post({ type: "status", text: "" });
      const ok = await callPython(py.globals.get("_run"), files, msg.entry, msg.stdin || "");
      post({ type: "done", ok });
    } else if (msg.type === "test") {
      post({ type: "status", text: "Loading pytest…" });
      await py.loadPackage("pytest", { messageCallback: () => {}, errorCallback: () => {} });
      post({ type: "status", text: "Running tests…" });
      muteStdout = true;
      const raw = await callPython(py.globals.get("_test"), files, msg.testPath);
      muteStdout = false;
      const parsed = JSON.parse(raw);
      post({ type: "done", ok: parsed.exitCode === 0, results: parsed.results });
    }
    files.destroy();
  } catch (error) {
    muteStdout = false;
    post({ type: "stderr", text: String(error && error.message ? error.message : error) });
    post({ type: "done", ok: false });
  }
};
