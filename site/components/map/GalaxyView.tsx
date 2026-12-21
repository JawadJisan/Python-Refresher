"use client";

// 3D force graph: modules are big hub spheres, concepts orbit them, and particles flow along
// "learn this first" links. three.js + 3d-force-graph (~1 MB) load only when this tab first opens.
import { useEffect, useImperativeHandle, useLayoutEffect, useRef, useState, type Ref } from "react";
import type { ForceGraph3DInstance } from "3d-force-graph";
import { STATUS_LABELS, type ConceptGraph, type Status } from "@/lib/concept-graph";
import { dur } from "@/lib/useReducedMotion";

export interface GalaxyHandle {
  /** Fly the camera to a concept */
  focus(id: string): void;
}

interface GalaxyProps {
  graph: ConceptGraph;
  statusOf: (id: string) => Status;
  highlight: Set<string>;
  active: boolean;
  reduced: boolean;
  onSelect: (id: string) => void;
  ref?: Ref<GalaxyHandle>;
}

interface GNode {
  id: string;
  hub: boolean;
  module: string;
  x?: number;
  y?: number;
  z?: number;
}
interface GLink {
  source: string | GNode;
  target: string | GNode;
  kind: "module" | "prereq";
}
type Graph3D = ForceGraph3DInstance<GNode, GLink>;
type Load = "idle" | "ready" | "error" | "nowebgl";

const idOf = (x: string | GNode) => (typeof x === "object" ? x.id : x);
const esc = (s: string) => s.replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

function withAlpha(hex: string, alpha: number) {
  const n = parseInt(hex.slice(1), 16);
  return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${alpha})`;
}

function hasWebGL() {
  try {
    const canvas = document.createElement("canvas");
    return Boolean(canvas.getContext("webgl2") ?? canvas.getContext("webgl"));
  } catch {
    return false;
  }
}

export default function GalaxyView({ ref, ...props }: GalaxyProps) {
  const host = useRef<HTMLDivElement>(null);
  const latest = useRef(props);
  const fg = useRef<Graph3D | null>(null);
  const pending = useRef<string | null>(null);
  const started = useRef(false);
  const mounted = useRef(false);
  const [load, setLoad] = useState<Load>("idle");

  useLayoutEffect(() => {
    latest.current = props;
  });

  const { graph, active } = props;

  /** (Re)apply every accessor so colours follow progress, highlight and theme. */
  const restyle = () => {
    const G = fg.current;
    if (!G) return;
    const { highlight: H, statusOf, reduced } = latest.current;
    const inH = (n: GNode) => (n.hub ? [...H].some((i) => graph.get(i).module === n.id) : H.has(n.id));
    const pathLink = (l: GLink) => l.kind === "prereq" && H.size > 0 && H.has(idOf(l.source)) && H.has(idOf(l.target));
    const stage = host.current?.closest(".cm-stage");
    if (stage) G.backgroundColor(getComputedStyle(stage).backgroundColor);
    G.nodeColor((n) => {
      const base = graph.moduleById.get(n.module)!.color;
      if (H.size && !inH(n)) return "rgba(255,255,255,0.12)";
      if (n.hub) return base;
      const s = statusOf(n.id);
      return withAlpha(base, s === 2 ? 1 : s === 1 ? 0.8 : 0.35);
    })
      .nodeVal((n) => (n.hub ? 16 : statusOf(n.id) === 2 ? 5 : statusOf(n.id) === 1 ? 4 : 2.5))
      .linkColor((l) => (l.kind === "prereq" ? (pathLink(l) ? "#ffd43b" : "rgba(255,255,255,0.4)") : "rgba(255,255,255,0.1)"))
      .linkWidth((l) => (pathLink(l) ? 1.4 : 0))
      .linkDirectionalParticles((l) => (l.kind === "prereq" && !reduced ? (H.size && !pathLink(l) ? 0 : 2) : 0));
    const controls = G.controls() as { autoRotate?: boolean };
    if (reduced) controls.autoRotate = false;
  };
  const restyleRef = useRef(restyle);
  useLayoutEffect(() => {
    restyleRef.current = restyle;
  });

  // Load the 3D engine the first time the tab is shown
  useEffect(() => {
    if (!active || started.current) return;
    started.current = true;
    import("3d-force-graph")
      .then(({ default: ForceGraph3D }) => {
        const el = host.current;
        if (!mounted.current || !el) return;
        if (!hasWebGL()) {
          setLoad("nowebgl");
          return;
        }
        const nodes: GNode[] = [
          ...graph.modules.map((m) => ({ id: m.id, hub: true, module: m.id })),
          ...graph.concepts.map((c) => ({ id: c.id, hub: false, module: c.module })),
        ];
        const links: GLink[] = [
          ...graph.concepts.map((c) => ({ source: c.module, target: c.id, kind: "module" as const })),
          ...graph.concepts.flatMap((c) => c.prerequisites.map((p) => ({ source: p, target: c.id, kind: "prereq" as const }))),
        ];
        const G = new ForceGraph3D(el, { controlType: "orbit" }) as unknown as Graph3D;
        fg.current = G;
        G.width(el.clientWidth)
          .height(el.clientHeight)
          .showNavInfo(false)
          .enableNodeDrag(false)
          .nodeOpacity(0.95)
          .nodeResolution(16)
          .graphData({ nodes, links })
          .nodeLabel((n) => {
            const { statusOf } = latest.current;
            const text = n.hub
              ? `Module ${graph.moduleById.get(n.id)!.code} · ${graph.moduleById.get(n.id)!.title}`
              : `${graph.get(n.id).title} · ${STATUS_LABELS[statusOf(n.id)]}`;
            return `<div class="cm-glabel">${esc(text)}</div>`;
          })
          .linkDirectionalParticleWidth(1.6)
          .linkDirectionalParticleSpeed(0.006)
          .linkDirectionalParticleColor(() => "#ffd43b")
          .linkDirectionalArrowLength((l) => (l.kind === "prereq" ? 3 : 0))
          .linkDirectionalArrowRelPos(1)
          .onNodeClick((n) => {
            fly(n);
            if (!n.hub) latest.current.onSelect(n.id);
          });
        const linkForce = G.d3Force("link") as unknown as { distance?: (fn: (l: GLink) => number) => void } | undefined;
        linkForce?.distance?.((l) => (l.kind === "module" ? 28 : 55));
        const charge = G.d3Force("charge") as unknown as { strength?: (v: number) => void } | undefined;
        charge?.strength?.(-60);
        const controls = G.controls() as { autoRotate?: boolean; autoRotateSpeed?: number };
        controls.autoRotate = !latest.current.reduced;
        controls.autoRotateSpeed = 0.7;
        restyleRef.current();
        window.setTimeout(() => {
          if (fg.current !== G) return;
          G.zoomToFit(dur(900, latest.current.reduced), 40);
          if (pending.current) fly(G.graphData().nodes.find((n) => n.id === pending.current));
          pending.current = null;
        }, 1800);
        setLoad("ready");
      })
      .catch(() => mounted.current && setLoad("error"));
  }, [active, graph]);

  function fly(n: GNode | undefined) {
    const G = fg.current;
    if (!G || !n) return;
    const controls = G.controls() as { autoRotate?: boolean };
    controls.autoRotate = false;
    const distance = n.hub ? 120 : 60;
    const r = 1 + distance / Math.hypot(n.x || 1, n.y || 1, n.z || 1);
    G.cameraPosition(
      { x: (n.x ?? 0) * r, y: (n.y ?? 0) * r, z: (n.z ?? 0) * r },
      { x: n.x ?? 0, y: n.y ?? 0, z: n.z ?? 0 },
      dur(1300, latest.current.reduced),
    );
  }

  // Pause rendering while another tab is showing
  useEffect(() => {
    const G = fg.current;
    if (!G) return;
    if (active) G.resumeAnimation();
    else G.pauseAnimation();
  }, [active, load]);

  // Follow progress, highlight, reduced motion and the theme
  const { statusOf, highlight, reduced } = props;
  useEffect(() => {
    restyleRef.current();
  }, [statusOf, highlight, reduced, load]);
  useEffect(() => {
    const mo = new MutationObserver(() => restyleRef.current());
    mo.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
    return () => mo.disconnect();
  }, []);

  // Keep the canvas the size of the stage
  useEffect(() => {
    const el = host.current;
    if (!el) return;
    const ro = new ResizeObserver(() => {
      if (el.clientWidth && el.clientHeight) fg.current?.width(el.clientWidth).height(el.clientHeight);
    });
    ro.observe(el);
    return () => ro.disconnect();
  }, []);

  // Tear down WebGL on unmount
  useEffect(() => {
    mounted.current = true;
    return () => {
      mounted.current = false;
      fg.current?._destructor();
      fg.current = null;
    };
  }, []);

  useImperativeHandle(
    ref,
    () => ({
      focus: (id) => {
        const G = fg.current;
        if (!G) {
          pending.current = id;
          return;
        }
        fly(G.graphData().nodes.find((n) => n.id === id));
      },
    }),
    [],
  );

  const message =
    load === "idle"
      ? "Loading the 3D engine…"
      : load === "nowebgl"
        ? "3D needs WebGL, which this browser has turned off. The Tree and Orbit views still work."
        : load === "error"
          ? "Could not load the 3D engine. Check your connection and reload."
          : null;

  return (
    <>
      {message && <div className="cm-gmsg">{message}</div>}
      <div
        ref={host}
        className="cm-galaxy"
        role="img"
        aria-label="3D galaxy of concepts. Use the search box or the panel's chips to move between concepts with the keyboard."
      />
    </>
  );
}
