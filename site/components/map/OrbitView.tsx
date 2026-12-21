"use client";

// Zoomable sunburst: modules on the inner ring, their concepts on the outer ring.
// Click a module to zoom into it, click the centre to zoom back out.
import * as d3 from "d3";
import { useEffect, useImperativeHandle, useLayoutEffect, useRef, type Ref } from "react";
import { STATUS_LABELS, type ConceptGraph, type Status } from "@/lib/concept-graph";
import { dur } from "@/lib/useReducedMotion";

export interface OrbitHandle {
  /** Zoom into the module that holds this concept */
  focus(id: string): void;
}

interface OrbitProps {
  graph: ConceptGraph;
  statusOf: (id: string) => Status;
  highlight: Set<string>;
  panelOpen: boolean;
  reduced: boolean;
  shift: () => [number, number];
  onSelect: (id: string) => void;
  ref?: Ref<OrbitHandle>;
}

interface ONode {
  id: string;
  kind: "root" | "module" | "concept";
  children?: ONode[];
}
interface Box {
  x0: number;
  x1: number;
  y0: number;
  y1: number;
}
type PNode = d3.HierarchyRectangularNode<ONode> & { current: Box; target?: Box };

const INK = "#13202d";

export default function OrbitView({ ref, ...props }: OrbitProps) {
  const svgRef = useRef<SVGSVGElement>(null);
  const latest = useRef(props);
  const api = useRef<(OrbitHandle & { render(ms: number): void; resize(ms: number): void }) | null>(null);

  useLayoutEffect(() => {
    latest.current = props;
  });

  const { graph } = props;

  useEffect(() => {
    const svgEl = svgRef.current!;
    const svg = d3.select(svgEl);
    const P = () => latest.current;
    const D = (ms: number) => dur(ms, P().reduced);
    let R = 200;

    const data: ONode = {
      id: "root",
      kind: "root",
      children: graph.modules.map((m) => ({
        id: m.id,
        kind: "module" as const,
        children: graph.moduleById.get(m.id)!.concepts.map((c) => ({ id: c.id, kind: "concept" as const })),
      })),
    };
    const root = d3.partition<ONode>().size([2 * Math.PI, 3])(d3.hierarchy(data).count()) as PNode;
    root.each((d) => {
      const n = d as PNode;
      n.current = { x0: n.x0, x1: n.x1, y0: n.y0 / 3, y1: n.y1 / 3 };
    });
    let focus: PNode = root;
    const nodes = root.descendants().slice(1) as PNode[];

    const arc = d3
      .arc<Box>()
      .startAngle((d) => d.x0)
      .endAngle((d) => d.x1)
      .padAngle((d) => Math.min((d.x1 - d.x0) / 2, 0.006))
      .padRadius(() => R * 0.6)
      .innerRadius((d) => d.y0 * R + 1)
      .outerRadius((d) => Math.max(d.y0 * R, d.y1 * R - 2));
    const visible = (d: Box) => d.y0 > 0.02 && d.x1 - d.x0 > 0.0001;
    const labelVisible = (d: Box) => visible(d) && (d.x1 - d.x0) * (((d.y0 + d.y1) / 2) * R) > 15;
    const labelTransform = (d: Box) => {
      const x = (((d.x0 + d.x1) / 2) * 180) / Math.PI;
      const y = ((d.y0 + d.y1) / 2) * R;
      return `rotate(${x - 90}) translate(${y},0) rotate(${x < 180 ? 0 : 180})`;
    };
    const titleOf = (d: PNode) =>
      d.data.kind === "module" ? graph.moduleById.get(d.data.id)!.title : graph.get(d.data.id).title;
    const shortTitle = (d: PNode) => {
      const t = titleOf(d);
      const max = Math.max(3, Math.floor((R * (d.current.y1 - d.current.y0)) / 7.4));
      return t.length > max ? `${t.slice(0, max - 1)}…` : t;
    };
    const fillOf = (d: PNode) =>
      d.data.kind === "module" ? graph.moduleById.get(d.data.id)!.color : graph.colorOf(d.data.id);
    const inHighlight = (d: PNode) => {
      const H = P().highlight;
      return d.data.kind === "module" ? [...H].some((i) => graph.get(i).module === d.data.id) : H.has(d.data.id);
    };
    const opacityOf = (d: PNode) => {
      const { highlight: H, statusOf } = P();
      if (H.size && !inHighlight(d)) return 0.12;
      if (d.data.kind === "module") return 0.95;
      const s = statusOf(d.data.id);
      return s === 2 ? 1 : s === 1 ? 0.62 : 0.3;
    };
    const ariaLabel = (d: PNode) => {
      if (d.data.kind === "module") {
        const m = graph.moduleById.get(d.data.id)!;
        return `Module ${m.code} ${m.title}, ${Math.round(graph.moduleFraction(m.id, P().statusOf) * 100)}% done. Enter to zoom.`;
      }
      return `${titleOf(d)}: ${STATUS_LABELS[P().statusOf(d.data.id)]}`;
    };

    svg.selectAll("*").remove();
    const g = svg.append("g");
    const paths = g
      .append("g")
      .selectAll<SVGPathElement, PNode>("path")
      .data(nodes)
      .join("path")
      .attr("class", "cm-arc")
      .attr("tabindex", 0)
      .attr("role", "button")
      .on("click", (_e, d) => click(d))
      .on("keydown", (e: KeyboardEvent, d) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          click(d);
        }
      });
    paths.append("title").text(titleOf);
    const labels = g
      .append("g")
      .attr("pointer-events", "none")
      .selectAll<SVGTextElement, PNode>("text")
      .data(nodes)
      .join("text")
      .attr("class", "cm-arc-label")
      .attr("dy", "0.35em")
      .attr("text-anchor", "middle");
    const centre = g
      .append("circle")
      .attr("class", "cm-centre")
      .attr("fill", "#ffd43b")
      .attr("role", "button")
      .on("click", zoomOut)
      .on("keydown", (e: KeyboardEvent) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          zoomOut();
        }
      });
    const centreText = g.append("g").attr("pointer-events", "none");
    const t1 = centreText.append("text").attr("class", "cm-centre-1").attr("text-anchor", "middle").attr("dy", "-0.2em").attr("fill", INK);
    const t2 = centreText.append("text").attr("class", "cm-centre-2").attr("text-anchor", "middle").attr("dy", "1.3em").attr("fill", INK);

    function zoomOut() {
      if (focus.parent) zoomTo(focus.parent as PNode);
    }

    function render(ms: number) {
      const box = (d: PNode) => d.target ?? d.current;
      paths
        .attr("aria-label", ariaLabel)
        .attr("tabindex", (d) => (visible(box(d)) ? 0 : -1))
        .classed("cm-dim", (d) => P().highlight.size > 0 && !inHighlight(d))
        .transition()
        .duration(ms)
        .tween("data", (d) => {
          const i = d3.interpolate(d.current, box(d));
          return (t) => {
            d.current = i(t);
          };
        })
        .attr("fill", fillOf)
        .attr("fill-opacity", (d) => (visible(box(d)) ? opacityOf(d) : 0))
        .attr("pointer-events", (d) => (visible(box(d)) ? "auto" : "none"))
        .attrTween("d", (d) => () => arc(d.current) ?? "");
      labels
        .transition()
        .duration(ms)
        .attr("fill-opacity", (d) => +labelVisible(box(d)) * (opacityOf(d) < 0.2 ? 0.3 : 1))
        .attrTween("transform", (d) => () => labelTransform(d.current))
        .attr("fill", (d) => (d.data.kind === "module" || P().statusOf(d.data.id) === 2 ? INK : "#fff"))
        .style("font-weight", (d) => (d.data.kind === "module" ? 700 : 400))
        .on("end", function (d) {
          d3.select(this).text(shortTitle(d));
        })
        .text(shortTitle);
      const isRoot = focus === root;
      centre
        .attr("tabindex", isRoot ? -1 : 0)
        .attr("aria-label", isRoot ? null : "Zoom out to every module")
        .transition()
        .duration(ms)
        .attr("r", Math.max(20, (isRoot ? R / 3 : R / 2) - 4));
      const list = isRoot ? graph.concepts : graph.moduleById.get(focus.data.id)!.concepts;
      const done = list.filter((c) => P().statusOf(c.id) === 2).length;
      t1.text(isRoot ? "Python" : graph.moduleById.get(focus.data.id)!.title);
      t2.text(`${done} of ${list.length} done${isRoot ? "" : "  ·  back"}`);
    }

    function resize(ms: number) {
      const b = svgEl.getBoundingClientRect();
      if (!b.width || !b.height) return;
      const [dx, dy] = P().shift();
      R = Math.max(110, Math.min(b.width - 2 * Math.abs(dx), b.height - 2 * Math.abs(dy)) / 2 - 24);
      g.transition()
        .duration(ms)
        .attr("transform", `translate(${b.width / 2 - dx},${b.height / 2 - dy + 10})`);
    }

    function zoomTo(p: PNode) {
      focus = p;
      const depth = 3 - p.depth;
      root.each((d) => {
        const n = d as PNode;
        n.target = {
          x0: Math.max(0, Math.min(1, (n.x0 - p.x0) / (p.x1 - p.x0))) * 2 * Math.PI,
          x1: Math.max(0, Math.min(1, (n.x1 - p.x0) / (p.x1 - p.x0))) * 2 * Math.PI,
          y0: Math.max(0, (n.y0 - p.depth) / depth),
          y1: Math.max(0, (n.y1 - p.depth) / depth),
        };
      });
      render(D(750));
    }

    function click(d: PNode) {
      if (d.data.kind === "module") zoomTo(focus === d ? root : d);
      else P().onSelect(d.data.id);
    }

    api.current = {
      focus: (id) => {
        const c = graph.byId.get(id);
        const m = root.children?.find((x) => x.data.id === c?.module) as PNode | undefined;
        if (m && focus !== m) zoomTo(m);
      },
      render,
      resize,
    };

    resize(0);
    render(0);
    const ro = new ResizeObserver(() => {
      resize(0);
      render(0);
    });
    ro.observe(svgEl);

    return () => {
      ro.disconnect();
      svg.selectAll("*").interrupt();
      svg.selectAll("*").remove();
      api.current = null;
    };
  }, [graph]);

  const { statusOf, highlight, panelOpen } = props;
  useEffect(() => {
    api.current?.render(0);
  }, [statusOf, highlight]);
  useEffect(() => {
    const ms = dur(450, latest.current.reduced);
    api.current?.resize(ms);
    api.current?.render(ms);
  }, [panelOpen]);

  useImperativeHandle(ref, () => ({ focus: (id) => api.current?.focus(id) }), []);

  return (
    <svg
      ref={svgRef}
      className="cm-svg"
      role="group"
      aria-label="Ring chart of modules and concepts. Tab to a ring segment and press Enter."
    />
  );
}
