"use client";

// Collapsible tidy tree: Python → modules → concepts. D3 owns the <svg> (keyed joins + transitions);
// React only passes in data, progress and highlight, and calls the imperative handle.
import * as d3 from "d3";
import { useEffect, useImperativeHandle, useLayoutEffect, useRef, type Ref } from "react";
import { STATUS_LABELS, type ConceptGraph, type Status } from "@/lib/concept-graph";
import { dur } from "@/lib/useReducedMotion";

export interface TreeHandle {
  /** Expand the concept's module and centre the concept */
  focus(id: string, scale?: number): void;
  fit(): void;
  /** Expand every module (or collapse all if all are open). Returns true when now expanded. */
  toggleAll(): boolean;
  /** Make sure the modules holding these concepts are open, then run `then` */
  expandFor(ids: Iterable<string>, then?: () => void): void;
}

interface TreeProps {
  graph: ConceptGraph;
  statusOf: (id: string) => Status;
  highlight: Set<string>;
  current: string | null;
  /** In the tour, draw only the arrows that lead into this concept */
  arrowsTo?: string | null;
  reduced: boolean;
  /** How far to shift the centre point left/up so a panel or card doesn't cover the focused node */
  shift: () => [number, number];
  onSelect: (id: string) => void;
  ref?: Ref<TreeHandle>;
}

interface TNode {
  id: string;
  kind: "root" | "module" | "concept";
  children?: TNode[];
}
type HNode = d3.HierarchyNode<TNode> & {
  x: number;
  y: number;
  x0: number;
  y0: number;
  _children?: HNode[];
  children?: HNode[];
  parent: HNode | null;
};
type Pt = { x: number; y: number };

const YELLOW = "#ffd43b";
const STAGE = "var(--stage)";
const key = (d: HNode) => `${d.data.kind}:${d.data.id}`;
const diag = (s: Pt, t: Pt) => `M${s.y},${s.x}C${(s.y + t.y) / 2},${s.x} ${(s.y + t.y) / 2},${t.x} ${t.y},${t.x}`;

export default function TreeView({ ref, ...props }: TreeProps) {
  const svgRef = useRef<SVGSVGElement>(null);
  const latest = useRef(props);
  const api = useRef<(TreeHandle & { restyle(): void }) | null>(null);

  useLayoutEffect(() => {
    latest.current = props;
  });

  const { graph } = props;

  useEffect(() => {
    const svgEl = svgRef.current!;
    const svg = d3.select(svgEl);
    const P = () => latest.current;
    const D = (ms: number) => dur(ms, P().reduced);
    const timers = new Set<number>();
    const later = (fn: () => void, ms: number) => {
      const t = window.setTimeout(() => {
        timers.delete(t);
        fn();
      }, ms);
      timers.add(t);
    };

    svg.selectAll("*").remove();
    const defs = svg.append("defs");
    defs
      .append("marker")
      .attr("id", "cm-arrow")
      .attr("viewBox", "0 0 10 10")
      .attr("refX", 9)
      .attr("refY", 5)
      .attr("markerWidth", 7)
      .attr("markerHeight", 7)
      .attr("orient", "auto")
      .append("path")
      .attr("d", "M0 0L10 5L0 10z")
      .attr("fill", YELLOW);
    // Half-filled circles mean "learning"
    for (const m of graph.modules) {
      const grad = defs
        .append("linearGradient")
        .attr("id", `cm-half-${m.id}`)
        .attr("x1", 0)
        .attr("x2", 0)
        .attr("y1", 1)
        .attr("y2", 0);
      grad.append("stop").attr("offset", "50%").attr("stop-color", m.color);
      grad.append("stop").attr("offset", "50%").attr("stop-color", "transparent");
    }
    const g = svg.append("g");
    const gL = g.append("g");
    const gP = g.append("g");
    const gN = g.append("g");

    const data: TNode = {
      id: "root",
      kind: "root",
      children: graph.modules.map((m) => ({
        id: m.id,
        kind: "module" as const,
        children: graph.moduleById.get(m.id)!.concepts.map((c) => ({ id: c.id, kind: "concept" as const })),
      })),
    };
    const root = d3.hierarchy(data) as HNode;
    root.x0 = 0;
    root.y0 = 0;
    root.descendants().forEach((d) => {
      const n = d as HNode;
      n._children = n.children;
      if (n.depth >= 1) n.children = undefined;
    });
    const modules = () => root._children ?? [];

    const layout = d3
      .tree<TNode>()
      .nodeSize([30, 230])
      .separation((a, b) => (a.parent === b.parent ? 1 : 1.4));
    const zoom = d3
      .zoom<SVGSVGElement, unknown>()
      .scaleExtent([0.25, 2.5])
      // Explicit extent: d3's default reads svg.width.baseVal, which throws for a CSS "100%" size
      .extent(() => {
        const b = svgEl.getBoundingClientRect();
        return [
          [0, 0],
          [b.width || 1, b.height || 1],
        ];
      })
      .on("zoom", (e: d3.D3ZoomEvent<SVGSVGElement, unknown>) => g.attr("transform", e.transform.toString()));
    svg.call(zoom).on("dblclick.zoom", null);
    const ringArc = d3
      .arc<{ end: number }>()
      .innerRadius(14)
      .outerRadius(18)
      .startAngle(0)
      .endAngle((d) => d.end);

    const colorOf = (d: HNode) =>
      d.data.kind === "root"
        ? YELLOW
        : d.data.kind === "module"
          ? graph.moduleById.get(d.data.id)!.color
          : graph.colorOf(d.data.id);
    const fillOf = (d: HNode) => {
      if (d.data.kind === "root") return YELLOW;
      if (d.data.kind === "module") return d.children ? STAGE : colorOf(d);
      const s = P().statusOf(d.data.id);
      return s === 2 ? colorOf(d) : s === 1 ? `url(#cm-half-${graph.get(d.data.id).module})` : STAGE;
    };
    const pct = (d: HNode) => Math.round(graph.moduleFraction(d.data.id, P().statusOf) * 100);
    const label = (d: HNode) => {
      if (d.data.kind === "root") return "Python";
      if (d.data.kind === "module") {
        const m = graph.moduleById.get(d.data.id)!;
        return `${m.code} ${m.title}  ${pct(d)}%`;
      }
      return graph.get(d.data.id).title;
    };
    const ariaLabel = (d: HNode) => {
      if (d.data.kind === "root") return "Python: expand or collapse every module";
      if (d.data.kind === "module") {
        const m = graph.moduleById.get(d.data.id)!;
        return `Module ${m.code} ${m.title}, ${pct(d)}% done, ${d.children ? "expanded" : "collapsed"}`;
      }
      const { statusOf } = P();
      const locked = graph.isLocked(d.data.id, statusOf);
      return `${graph.get(d.data.id).title}: ${STATUS_LABELS[statusOf(d.data.id)]}${locked ? ", prerequisites not started" : ""}`;
    };
    const inHighlight = (d: HNode) => {
      const H = P().highlight;
      if (d.data.kind === "root") return true;
      if (d.data.kind === "module") return [...H].some((i) => graph.get(i).module === d.data.id);
      return H.has(d.data.id);
    };

    function drawPre() {
      const { highlight: H, arrowsTo } = P();
      gP.selectAll("*").remove();
      if (!H.size) return;
      const pos = new Map<string, HNode>();
      root.descendants().forEach((d) => {
        if (d.depth === 2) pos.set(d.data.id, d as HNode);
      });
      const pairs: [HNode, HNode][] = [];
      H.forEach((c) => {
        if (arrowsTo && c !== arrowsTo) return;
        for (const p of graph.get(c).prerequisites) {
          if (H.has(p) && pos.has(p) && pos.has(c)) pairs.push([pos.get(p)!, pos.get(c)!]);
        }
      });
      gP.selectAll("path")
        .data(pairs)
        .enter()
        .append("path")
        .attr("class", "cm-pre")
        .attr("d", ([a, b]) => {
          const mx = Math.min(a.y, b.y) - 70 - Math.min(160, Math.abs(a.x - b.x) * 0.25);
          const my = (a.x + b.x) / 2;
          return `M${a.y - 9},${a.x}Q${mx},${my} ${b.y - 9},${b.x}`;
        })
        .attr("opacity", 0)
        .transition()
        .duration(D(400))
        .attr("opacity", 1);
    }

    function update(src: HNode, then?: () => void) {
      const { current, highlight: H, statusOf } = P();
      layout(root);
      const nodes = root.descendants() as HNode[];
      const links = root.links() as unknown as { source: HNode; target: HNode }[];
      const t = D(650);

      const node = gN.selectAll<SVGGElement, HNode>("g.cm-n").data(nodes, key);
      const enter = node
        .enter()
        .append("g")
        .attr("class", (d) => `cm-n cm-${d.data.kind}`)
        .attr("tabindex", 0)
        .attr("role", "button")
        .attr("transform", `translate(${src.y0},${src.x0}) scale(.2)`)
        .attr("opacity", 0)
        .on("click", (_e, d) => click(d))
        .on("keydown", (e: KeyboardEvent, d) => {
          if (e.key === "Enter" || e.key === " ") {
            e.preventDefault();
            click(d);
          }
        });
      enter.append("path").attr("class", "cm-ring").attr("fill", YELLOW);
      enter.append("circle").attr("class", "cm-c").attr("stroke-width", 2.5);
      enter.append("text");

      const all = enter.merge(node);
      all
        .attr("aria-label", ariaLabel)
        .attr("aria-expanded", (d) => (d.data.kind === "module" ? String(Boolean(d.children)) : null));
      all
        .select("circle")
        .attr("r", (d) => [18, 11, 7.5][d.depth])
        .attr("stroke", colorOf)
        .style("fill", fillOf);
      all
        .select<SVGPathElement>("path.cm-ring")
        .attr("d", (d) =>
          d.data.kind === "module"
            ? ringArc({ end: Math.max(0.001, graph.moduleFraction(d.data.id, statusOf)) * Math.PI * 2 })
            : null,
        );
      all
        .select("text")
        .text(label)
        .attr("x", (d) => (d.depth === 2 ? 14 : d.depth === 0 ? -28 : d.children ? 0 : 26))
        .attr("y", (d) => (d.depth === 1 && d.children ? -26 : 0))
        .attr("dy", "0.32em")
        .attr("text-anchor", (d) =>
          d.depth === 2 || (d.depth === 1 && !d.children) ? "start" : d.depth === 0 ? "end" : "middle",
        );
      all
        .classed("cm-cur", (d) => d.data.id === current)
        .classed("cm-dim", (d) => H.size > 0 && !inHighlight(d));
      all
        .transition()
        .duration(t)
        .attr("transform", (d) => `translate(${d.y},${d.x})`)
        .attr("opacity", (d) => (d.depth === 2 && graph.isLocked(d.data.id, statusOf) ? 0.5 : 1));
      node
        .exit<HNode>()
        .transition()
        .duration(t)
        .attr("transform", `translate(${src.y},${src.x}) scale(.2)`)
        .attr("opacity", 0)
        .remove();

      const link = gL
        .selectAll<SVGPathElement, { source: HNode; target: HNode }>("path.cm-lk")
        .data(links, (d) => key(d.target));
      link
        .enter()
        .insert("path")
        .attr("class", "cm-lk")
        .attr("d", () => diag({ x: src.x0, y: src.y0 }, { x: src.x0, y: src.y0 }))
        .merge(link)
        .classed("cm-dim", (d) => H.size > 0 && !inHighlight(d.target))
        .transition()
        .duration(t)
        .attr("d", (d) => diag(d.source, d.target));
      link
        .exit()
        .transition()
        .duration(t)
        .attr("d", () => diag({ x: src.x, y: src.y }, { x: src.x, y: src.y }))
        .remove();

      nodes.forEach((d) => {
        d.x0 = d.x;
        d.y0 = d.y;
      });
      gP.selectAll("*").remove();
      later(() => {
        drawPre();
        then?.();
      }, t + 20);
    }

    function center(x: number, y: number, k?: number) {
      const box = svgEl.getBoundingClientRect();
      const [dx, dy] = P().shift();
      const kk = k ?? Math.max(d3.zoomTransform(svgEl).k, 0.8);
      svg
        .transition()
        .duration(D(800))
        .call(zoom.transform, d3.zoomIdentity.translate(box.width / 2 - dx - y * kk, box.height / 2 - dy - x * kk).scale(kk));
    }

    function fit() {
      const box = svgEl.getBoundingClientRect();
      if (!box.width || !box.height) return;
      const ns = root.descendants() as HNode[];
      const x0 = d3.min(ns, (d) => d.x)! - 40;
      const x1 = d3.max(ns, (d) => d.x)! + 40;
      const y0 = -90;
      const y1 = d3.max(ns, (d) => d.y)! + 200;
      // Fit into the part of the stage the panel / tour card leaves free
      const [dx, dy] = P().shift();
      const w = Math.max(160, box.width - 2 * Math.abs(dx));
      const h = Math.max(160, box.height - 2 * Math.abs(dy));
      const k = Math.min(1.1, w / (y1 - y0), h / (x1 - x0));
      const left = box.width / 2 - dx - w / 2;
      const top = box.height / 2 - dy - h / 2;
      svg
        .transition()
        .duration(D(800))
        .call(
          zoom.transform,
          d3.zoomIdentity
            .translate(left + (w - (y1 - y0) * k) / 2 - y0 * k, top + (h - (x1 - x0) * k) / 2 - x0 * k)
            .scale(k),
        );
    }

    const moduleNode = (id: string) => modules().find((m) => m.data.id === id);

    function expandModules(ids: Iterable<string>, then?: () => void) {
      let changed: HNode | null = null;
      for (const id of ids) {
        const m = moduleNode(id);
        if (m && !m.children) {
          m.children = m._children;
          changed = m;
        }
      }
      update(changed ?? root, then);
    }

    function focus(id: string, scale = 1.1) {
      const c = graph.byId.get(id);
      if (!c) return;
      expandModules([c.module], () => {
        const n = root.descendants().find((d) => d.data.id === id) as HNode | undefined;
        if (n) center(n.x, n.y + 60, scale);
      });
    }

    function toggleAll() {
      const allOpen = modules().every((m) => m.children);
      modules().forEach((m) => (m.children = allOpen ? undefined : m._children));
      update(root, fit);
      return !allOpen;
    }

    function click(d: HNode) {
      if (d.data.kind === "root") {
        const anyOpen = modules().some((m) => m.children);
        modules().forEach((m) => (m.children = anyOpen ? undefined : m._children));
        update(root, fit);
      } else if (d.data.kind === "module") {
        d.children = d.children ? undefined : d._children;
        update(d, () => center(d.x, d.y + 120));
      } else {
        P().onSelect(d.data.id);
      }
    }

    api.current = {
      focus,
      fit,
      toggleAll,
      expandFor: (ids, then) => expandModules(new Set([...ids].map((i) => graph.get(i).module)), then),
      restyle: () => update(root),
    };

    // Start with the first two modules open
    modules()
      .slice(0, 2)
      .forEach((m) => (m.children = m._children));
    update(root, fit);

    return () => {
      timers.forEach((t) => window.clearTimeout(t));
      svg.interrupt();
      svg.selectAll("*").interrupt();
      svg.on(".zoom", null);
      svg.selectAll("*").remove();
      api.current = null;
    };
  }, [graph]);

  // Progress, highlight or the focused concept changed: restyle in place
  const { statusOf, highlight, current, arrowsTo } = props;
  useEffect(() => {
    api.current?.restyle();
  }, [statusOf, highlight, current, arrowsTo]);

  useImperativeHandle(
    ref,
    () => ({
      focus: (id, scale) => api.current?.focus(id, scale),
      fit: () => api.current?.fit(),
      toggleAll: () => api.current?.toggleAll() ?? false,
      expandFor: (ids, then) => api.current?.expandFor(ids, then),
    }),
    [],
  );

  return (
    <svg
      ref={svgRef}
      className="cm-svg"
      role="group"
      aria-label="Collapsible tree of Python concepts. Tab to a node and press Enter."
    />
  );
}
