"use client";

// Small animated widgets for ideas that are easier to see than to read.
// Each one is self-contained; timers are cleared on unmount.
import { useEffect, useRef, useState } from "react";
import type { DemoName } from "@/lib/concept-graph";
import { useReducedMotion } from "@/lib/useReducedMotion";

/** setInterval that stops itself on unmount or when `stop()` is called. */
function useTicker() {
  const timer = useRef<number | null>(null);
  const stop = () => {
    if (timer.current !== null) window.clearInterval(timer.current);
    timer.current = null;
  };
  const start = (fn: () => boolean, ms: number) => {
    stop();
    if (fn()) timer.current = window.setInterval(() => !fn() && stop(), ms);
  };
  useEffect(() => stop, []);
  return { start, stop };
}

// ---------- slicing ----------

/** Indexes a Python slice s[start:stop:step] picks, in order. null means "left out". */
export function sliceIndexes(len: number, start: number | null, stop: number | null, step: number): number[] {
  const out: number[] = [];
  if (step > 0) {
    const a = start === null ? 0 : start < 0 ? Math.max(0, len + start) : Math.min(start, len);
    const b = stop === null ? len : stop < 0 ? Math.max(0, len + stop) : Math.min(stop, len);
    for (let i = a; i < b; i += step) out.push(i);
  } else {
    const a = start === null ? len - 1 : start < 0 ? len + start : Math.min(start, len - 1);
    const b = stop === null ? -1 : stop < 0 ? Math.max(-1, len + stop) : stop;
    for (let i = a; i > b; i += step) out.push(i);
  }
  return out;
}

const BLANK = -8; // slider position meaning "left out"

function SliceDemo() {
  const s = "PYTHON!";
  const [start, setStart] = useState(1);
  const [stop, setStop] = useState(5);
  const [step, setStep] = useState(1);
  const a = start === BLANK ? null : start;
  const b = stop === BLANK ? null : stop;
  const picked = sliceIndexes(s.length, a, b, step);
  const show = (v: number | null) => (v === null ? "" : String(v));
  const sliders = [
    { name: "start", value: start, set: setStart, min: BLANK, max: 7 },
    { name: "stop", value: stop, set: setStop, min: BLANK, max: 7 },
    { name: "step", value: step, set: (v: number) => setStep(v === 0 ? (step > 0 ? -1 : 1) : v), min: -3, max: 3 },
  ];
  return (
    <div>
      <div className="cm-cells">
        {[...s].map((ch, i) => (
          <div key={i} className={`cm-cell ${picked.includes(i) ? "cm-sel" : ""}`}>
            <small>{i}</small>
            <b>{ch}</b>
            <small>{i - s.length}</small>
          </div>
        ))}
      </div>
      {sliders.map((sl) => (
        <label key={sl.name} className="cm-slider">
          <span>{sl.name}</span>
          <input
            type="range"
            min={sl.min}
            max={sl.max}
            value={sl.value}
            onChange={(e) => sl.set(Number(e.target.value))}
            aria-valuetext={sl.value === BLANK ? "left out" : String(sl.value)}
          />
          <output>{sl.value === BLANK ? "–" : sl.value}</output>
        </label>
      ))}
      <p className="cm-res">
        s[{show(a)}:{show(b)}
        {step !== 1 ? `:${step}` : ""}] → &quot;{picked.map((i) => s[i]).join("")}&quot;
      </p>
      <p className="cm-demo-note">Drag a slider all the way left to leave that part out.</p>
    </div>
  );
}

// ---------- for loop ----------

function ForDemo() {
  const xs = [3, 1, 4, 1, 5];
  const reduced = useReducedMotion();
  const ticker = useTicker();
  const [i, setI] = useState(-1);
  const total = xs.slice(0, i + 1).reduce((a, b) => a + b, 0);
  const finished = i >= xs.length;
  const run = () => {
    let k = -1;
    ticker.start(() => {
      k += 1;
      setI(k);
      return k < xs.length;
    }, reduced ? 300 : 900);
  };
  return (
    <div>
      <pre className="cm-demo-code">{"total = 0\nfor x in [3, 1, 4, 1, 5]:\n    total += x"}</pre>
      <div className="cm-cells-wrap">
        <div className="cm-ptr" aria-hidden style={{ transform: `translateX(${Math.max(0, Math.min(i, xs.length - 1)) * 40}px)`, opacity: i >= 0 && !finished ? 1 : 0 }}>
          x
        </div>
        <div className="cm-cells">
          {xs.map((x, k) => (
            <div key={k} className={`cm-cell ${k === i ? "cm-sel" : ""}`}>
              <b>{x}</b>
            </div>
          ))}
        </div>
      </div>
      <p className="cm-res" aria-live="polite">
        {i < 0 ? "total = 0" : finished ? `loop finished · total = ${xs.reduce((a, b) => a + b, 0)}` : `x = ${xs[i]}  →  total = ${total}`}
      </p>
      <div className="cm-demo-actions">
        <button type="button" className="cm-btn-yellow" onClick={run}>
          {i < 0 ? "Run loop" : "Run again"}
        </button>
      </div>
    </div>
  );
}

// ---------- recursion ----------

interface Frame {
  n: number;
  text: string;
  returned?: boolean;
}

function RecursionDemo() {
  const reduced = useReducedMotion();
  const ticker = useTicker();
  const [frames, setFrames] = useState<Frame[]>([]);
  const [msg, setMsg] = useState("The call stack is empty.");
  const call = () => {
    const steps: (() => void)[] = [];
    for (let n = 4; n >= 1; n--) {
      steps.push(() => {
        setFrames((f) => [...f, { n, text: n > 1 ? `fact(${n}) waits for ${n} * fact(${n - 1})` : "fact(1) hits the base case" }]);
        setMsg(`Stack depth ${5 - n}`);
      });
    }
    let v = 1;
    for (let n = 1; n <= 4; n++) {
      v *= n;
      const value = v;
      steps.push(() => setFrames((f) => f.map((fr) => (fr.n === n ? { ...fr, text: `fact(${n}) returns ${value}`, returned: true } : fr))));
      steps.push(() => setFrames((f) => f.filter((fr) => fr.n !== n)));
    }
    steps.push(() => setMsg("fact(4) returned 24"));
    setFrames([]);
    let k = 0;
    ticker.start(() => {
      steps[k++]?.();
      return k < steps.length;
    }, reduced ? 300 : 700);
  };
  return (
    <div>
      <pre className="cm-demo-code">{"def fact(n):\n    if n <= 1:\n        return 1\n    return n * fact(n - 1)"}</pre>
      <div className="cm-frames" aria-live="polite">
        {frames.map((f) => (
          <div key={f.n} className={`cm-frame ${f.returned ? "cm-returned" : ""}`}>
            {f.text}
          </div>
        ))}
      </div>
      <p className="cm-res">{msg}</p>
      <div className="cm-demo-actions">
        <button type="button" className="cm-btn-yellow" onClick={call}>
          Call fact(4)
        </button>
      </div>
      <p className="cm-demo-note">Each call waits on the stack until the smaller call below it returns.</p>
    </div>
  );
}

// ---------- decorator ----------

function DecoratorDemo() {
  const [on, setOn] = useState(false);
  return (
    <div>
      <pre className="cm-demo-code">
        {`def shout(fn):\n    def wrapper(*args, **kwargs):\n        return fn(*args, **kwargs).upper()\n    return wrapper\n\n${on ? "@shout\n" : ""}def hello(name):\n    return f"hello {name}"`}
      </pre>
      <div className="cm-wrapstage">
        <div className={`cm-wrapper ${on ? "cm-on" : ""}`}>
          <div className="cm-wrapper-label">wrapper adds .upper()</div>
          <div className="cm-inner">hello(&quot;py&quot;)</div>
        </div>
      </div>
      <p className="cm-res" aria-live="polite">→ &quot;{on ? "HELLO PY" : "hello py"}&quot;</p>
      <div className="cm-demo-actions">
        <button type="button" className="cm-btn-yellow" onClick={() => setOn((v) => !v)} aria-pressed={on}>
          {on ? "Remove @shout" : "Add @shout"}
        </button>
      </div>
      <p className="cm-demo-note">
        <code>@shout</code> is just <code>hello = shout(hello)</code>: the name now points at the wrapper.
      </p>
    </div>
  );
}

// ---------- generator ----------

function GeneratorDemo() {
  const [yielded, setYielded] = useState<number[]>([]);
  const [msg, setMsg] = useState("countdown(4) is paused before its first line.");
  const next = () => {
    const n = 4 - yielded.length;
    if (n < 1) {
      setMsg("StopIteration: the generator is finished.");
      return;
    }
    setYielded((y) => [...y, n]);
    setMsg(`next() → ${n}, then it pauses at yield again.`);
  };
  return (
    <div>
      <pre className="cm-demo-code">{"def countdown(n):\n    while n:\n        yield n\n        n -= 1\n\ngen = countdown(4)"}</pre>
      <div className="cm-cells cm-cells-left" aria-hidden>
        {yielded.map((n) => (
          <div key={n} className="cm-cell cm-sel cm-pop">
            <b>{n}</b>
          </div>
        ))}
      </div>
      <p className="cm-res" aria-live="polite">
        {msg}
      </p>
      <div className="cm-demo-actions">
        <button type="button" className="cm-btn-yellow" onClick={next}>
          next(gen)
        </button>
        {yielded.length > 0 && (
          <button
            type="button"
            className="cm-btn-ghost"
            onClick={() => {
              setYielded([]);
              setMsg("A fresh countdown(4), paused before its first line.");
            }}
          >
            Reset
          </button>
        )}
      </div>
    </div>
  );
}

const DEMOS: Record<DemoName, { title: string; Component: () => React.JSX.Element }> = {
  slice: { title: "Slice a string", Component: SliceDemo },
  for: { title: "Step through a for loop", Component: ForDemo },
  recursion: { title: "Watch the call stack (recursion)", Component: RecursionDemo },
  decorator: { title: "Wrap a function", Component: DecoratorDemo },
  generator: { title: "Pull values from a generator", Component: GeneratorDemo },
};

export default function ConceptDemo({ name }: { name: DemoName }) {
  const demo = DEMOS[name];
  if (!demo) return null;
  const { Component } = demo;
  return (
    <section aria-label={demo.title}>
      <h3 className="cm-lbl">See it move · {demo.title}</h3>
      <div className="cm-demo">
        <Component />
      </div>
    </section>
  );
}
