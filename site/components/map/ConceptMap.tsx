"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { ConceptGraph, conceptStatus, type ConceptMapData } from "@/lib/concept-graph";
import { useProgress } from "@/lib/progress";
import { useReducedMotion } from "@/lib/useReducedMotion";
import Multiverse, { type MultiverseHandle } from "@/components/multiverse/Multiverse";
import ConceptPanel from "./ConceptPanel";
import OrbitView, { type OrbitHandle } from "./OrbitView";
import TourCard, { SUGGESTED_TARGETS } from "./TourCard";
import TreeView, { type TreeHandle } from "./TreeView";

export type View = "tree" | "orbit" | "multiverse" | "tour";
const VIEWS: { id: View; label: string; hint: string }[] = [
  {
    id: "tree",
    label: "Tree",
    hint: "Click a module to open it, a concept to see it. Drag to pan, scroll or pinch to zoom.",
  },
  { id: "orbit", label: "Orbit", hint: "Click a module ring to zoom in, the centre to zoom out. Brighter means further along." },
  {
    id: "multiverse",
    label: "Multiverse 3D",
    hint: "Planets are modules, moons are concepts, light bridges mean “learn this first”. Click a planet to fly there, a moon to open it. Drag to orbit, scroll to zoom.",
  },
  { id: "tour", label: "Guided tour", hint: "" },
];
const TOUR_STEP_MS = 3600;
const EMPTY = new Set<string>();

/**
 * "#tree/strings/indexing-and-slicing" → { view: "tree", id: "strings/indexing-and-slicing" }.
 * For "#tour/<id>" the id is the tour's target.
 */
function parseHash(hash: string): { view: View; id: string | null } {
  const [raw, ...rest] = hash.replace(/^#/, "").split("/");
  const head = raw === "galaxy" ? "multiverse" : raw; // old links to the Galaxy 3D view
  const view = (VIEWS.some((v) => v.id === head) ? head : "tree") as View;
  return { view, id: rest.length ? decodeURIComponent(rest.join("/")) : null };
}

export default function ConceptMap({ data, codeHtml }: { data: ConceptMapData; codeHtml: Record<string, string> }) {
  const graph = useMemo(() => new ConceptGraph(data), [data]);
  const reduced = useReducedMotion();
  const state = useProgress();
  const statusOf = useCallback((id: string) => conceptStatus(state.items[id]), [state]);

  const [view, setView] = useState<View>("tree");
  const [panelId, setPanelId] = useState<string | null>(null);
  const [highlight, setHighlight] = useState<Set<string>>(EMPTY);
  const [expanded, setExpanded] = useState(false);
  const [query, setQuery] = useState("");
  const [notFound, setNotFound] = useState(false);
  const [tour, setTour] = useState({
    target: SUGGESTED_TARGETS.find((id) => graph.byId.has(id)) ?? graph.concepts.at(-1)?.id ?? "",
    index: 0,
    playing: false,
  });
  const tourSteps = useMemo(
    () => (tour.target ? graph.topoSort([...graph.ancestors(tour.target), tour.target]) : []),
    [graph, tour.target],
  );
  const tourSet = useMemo(() => new Set(tourSteps), [tourSteps]);
  const tourStep = tourSteps[Math.min(tour.index, tourSteps.length - 1)] ?? null;
  const inTour = view === "tour" && tourStep !== null;

  const tree = useRef<TreeHandle>(null);
  const orbit = useRef<OrbitHandle>(null);
  const multiverse = useRef<MultiverseHandle>(null);
  const stage = useRef<HTMLDivElement>(null);
  const tourCard = useRef<HTMLDivElement>(null);
  const returnFocus = useRef<HTMLElement | SVGElement | null>(null);
  const live = useRef({ view, panelId, tourTarget: tour.target });
  useEffect(() => {
    live.current = { view, panelId, tourTarget: tour.target };
  });

  const counts = useMemo(() => {
    const s = graph.concepts.map((c) => statusOf(c.id));
    return { done: s.filter((x) => x === 2).length, learning: s.filter((x) => x === 1).length };
  }, [graph, statusOf]);

  /** Where to aim so the open panel (right / bottom) and tour card (left / bottom) don't cover the focused node. */
  const shift = useCallback((): [number, number] => {
    const el = stage.current;
    if (!el) return [0, 0];
    const { width, height } = el.getBoundingClientRect();
    let dx = 0;
    let dy = 0;
    if (live.current.panelId) {
      if (width > 720) dx += 200;
      else dy += height * 0.36;
    }
    const card = live.current.view === "tour" ? tourCard.current : null;
    if (card) {
      if (width > 860) dx -= card.offsetWidth / 2 + 10;
      else dy += card.offsetHeight / 2;
    }
    return [dx, dy];
  }, []);

  /** Open a concept's panel and bring it into view in whichever view is showing. */
  const focusConcept = useCallback(
    (id: string) => {
      if (!graph.byId.has(id)) return;
      const active = document.activeElement;
      if (!live.current.panelId && (active instanceof HTMLElement || active instanceof SVGElement) && active !== document.body) {
        returnFocus.current = active;
      }
      live.current.panelId = id;
      setPanelId(id);
      if (live.current.view === "orbit") orbit.current?.focus(id);
      else if (live.current.view === "multiverse") multiverse.current?.focus(id);
      else tree.current?.focus(id);
      history.replaceState(null, "", `#${live.current.view}/${id}`);
    },
    [graph],
  );

  const closePanel = useCallback(() => {
    live.current.panelId = null;
    setPanelId(null);
    history.replaceState(null, "", `#${live.current.view}`);
    returnFocus.current?.focus({ preventScroll: true });
    returnFocus.current = null;
  }, []);

  // Hash routing: #tree, #tree/<concept-id>, #tour/<target-id>
  const applyHash = useCallback(() => {
    const { view: v, id } = parseHash(location.hash);
    live.current.view = v;
    setView(v);
    if (v === "tour") {
      if (id && id !== live.current.tourTarget && graph.byId.has(id)) {
        live.current.tourTarget = id;
        setTour({ target: id, index: 0, playing: false });
      }
    } else if (id) focusConcept(id);
  }, [focusConcept, graph]);

  useEffect(() => {
    // Read the starting hash once the views have mounted, then follow back/forward and link clicks
    const frame = requestAnimationFrame(applyHash);
    window.addEventListener("hashchange", applyHash);
    window.addEventListener("popstate", applyHash);
    return () => {
      cancelAnimationFrame(frame);
      window.removeEventListener("hashchange", applyHash);
      window.removeEventListener("popstate", applyHash);
    };
  }, [applyHash]);

  /**
   * Change the hash through the History API. Next's router patches pushState/replaceState and later
   * re-writes the URL it last saw, so a plain `location.hash = …` after a replaceState would be undone.
   */
  const go = useCallback(
    (hash: string) => {
      history.pushState(null, "", `#${hash}`);
      applyHash();
    },
    [applyHash],
  );

  // Tour: open every module on the path (so all its arrows can be drawn), then centre the current step
  useEffect(() => {
    if (inTour && tourStep) tree.current?.expandFor(tourSteps, () => tree.current?.focus(tourStep, 1.15));
  }, [inTour, tourStep, tourSteps]);

  // Tour: auto-play advances one step every few seconds and stops at the end
  const tourPlaying = inTour && tour.playing;
  useEffect(() => {
    if (!tourPlaying) return;
    const timer = window.setInterval(() => {
      setTour((t) =>
        t.index >= tourSteps.length - 1 ? { ...t, playing: false } : { ...t, index: t.index + 1 },
      );
    }, TOUR_STEP_MS);
    return () => window.clearInterval(timer);
  }, [tourPlaying, tourSteps.length]);

  const playTour = (id: string) => {
    live.current.panelId = null;
    setPanelId(null);
    returnFocus.current = null;
    live.current.tourTarget = id;
    setTour({ target: id, index: 0, playing: !reduced });
    go(`tour/${id}`);
  };

  // Esc closes the panel
  useEffect(() => {
    if (!panelId) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape" && !(e.target instanceof HTMLElement && e.target.closest("input, textarea, select"))) closePanel();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [panelId, closePanel]);

  const showPath = (id: string) => {
    const ids = new Set([...graph.ancestors(id), id]);
    setHighlight(ids);
    tree.current?.expandFor(ids, () => tree.current?.fit());
  };

  const search = (value: string) => {
    const c = graph.find(value);
    setNotFound(!c);
    if (c) {
      focusConcept(c.id);
      setQuery("");
      stage.current?.scrollIntoView({ block: "nearest", behavior: reduced ? "auto" : "smooth" });
    }
  };

  const hint = VIEWS.find((v) => v.id === view)?.hint;

  return (
    <div className="cmap">
      <div className="mx-auto max-w-[90rem] px-4 pt-10 sm:px-6">
        <div className="flex flex-wrap items-end justify-between gap-x-10 gap-y-5">
          <div className="max-w-2xl">
            <p className="eyebrow">See the whole course</p>
            <h1 className="mt-2 font-display text-4xl font-bold tracking-tight sm:text-5xl">Concept map</h1>
            <p className="mt-3 text-muted">
              Every lesson is a concept, and arrows mean &ldquo;learn this first&rdquo;. Open a concept to run its example, mark your status, or
              light up the path that leads to it.
            </p>
          </div>
          <dl className="cm-stats" aria-label="Your progress">
            <div>
              <dt>done</dt>
              <dd>{counts.done}</dd>
            </div>
            <div>
              <dt>learning</dt>
              <dd>{counts.learning}</dd>
            </div>
            <div>
              <dt>concepts</dt>
              <dd>{graph.concepts.length}</dd>
            </div>
          </dl>
        </div>

        <div className="mt-6 flex flex-wrap items-center gap-2.5">
          <nav className="cm-tabs" aria-label="Map views">
            {VIEWS.map((v) => (
              <a
                key={v.id}
                href={`#${v.id}`}
                aria-current={view === v.id ? "page" : undefined}
                onClick={(e) => {
                  if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
                  e.preventDefault();
                  go(live.current.panelId && v.id !== "tour" ? `${v.id}/${live.current.panelId}` : v.id);
                }}
              >
                {v.label}
              </a>
            ))}
          </nav>
          <form
            role="search"
            className="cm-search"
            onSubmit={(e) => {
              e.preventDefault();
              search(query);
            }}
          >
            <input
              value={query}
              list="cm-concepts"
              onChange={(e) => {
                setQuery(e.target.value);
                setNotFound(false);
                // Picking from the datalist fills in a full title: go straight there
                if (graph.concepts.some((c) => c.title === e.target.value)) search(e.target.value);
              }}
              placeholder="Find a concept, e.g. decorators"
              aria-label="Find a concept"
              aria-invalid={notFound}
            />
            <datalist id="cm-concepts">
              {graph.concepts.map((c) => (
                <option key={c.id} value={c.title} />
              ))}
            </datalist>
          </form>
          <button
            type="button"
            className="btn h-11"
            onClick={() => {
              if (view !== "tree") go("tree");
              setExpanded(tree.current?.toggleAll() ?? false);
            }}
          >
            {expanded ? "Collapse all" : "Expand all"}
          </button>
          {highlight.size > 0 && (
            <button type="button" className="btn h-11" onClick={() => setHighlight(EMPTY)}>
              Clear highlight
            </button>
          )}
        </div>
        {notFound && <p className="mt-2 text-sm text-bad">No concept matches &ldquo;{query}&rdquo;.</p>}
        <p className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1 text-sm text-muted">
          <span className="cm-legend">
            <i style={{ background: "var(--accent)" }} /> done
          </span>
          <span className="cm-legend">
            <i style={{ background: "linear-gradient(0deg, var(--accent) 50%, transparent 50%)" }} /> learning
          </span>
          <span className="cm-legend">
            <i /> not started
          </span>
          <span>Faded concepts have prerequisites you haven&apos;t started. Progress is saved in this browser and shared with the lessons.</span>
        </p>
      </div>

      <section ref={stage} className="cm-stage" aria-label="Concept map">
        <div className={`cm-view ${view === "tree" || view === "tour" ? "cm-on" : ""}`}>
          <TreeView
            ref={tree}
            graph={graph}
            statusOf={statusOf}
            highlight={inTour ? tourSet : highlight}
            current={inTour ? tourStep : panelId}
            arrowsTo={inTour ? tourStep : null}
            reduced={reduced}
            shift={shift}
            onSelect={focusConcept}
          />
        </div>
        <div className={`cm-view ${view === "orbit" ? "cm-on" : ""}`}>
          <OrbitView
            ref={orbit}
            graph={graph}
            statusOf={statusOf}
            highlight={highlight}
            panelOpen={panelId !== null}
            reduced={reduced}
            shift={shift}
            onSelect={focusConcept}
          />
        </div>
        <div className={`cm-view ${view === "multiverse" ? "cm-on" : ""}`}>
          <Multiverse
            ref={multiverse}
            mode="full"
            graph={graph}
            statusOf={statusOf}
            panelId={panelId}
            highlight={highlight}
            active={view === "multiverse"}
            shift={shift}
            onSelect={focusConcept}
            onStory={() => {
              if (live.current.panelId) closePanel();
            }}
          />
        </div>
        {hint && <p className="cm-hint">{hint}</p>}
        {inTour && (
          <TourCard
            ref={tourCard}
            graph={graph}
            target={tour.target}
            steps={tourSteps}
            index={Math.min(tour.index, tourSteps.length - 1)}
            playing={tour.playing}
            onTarget={(id) => {
              live.current.tourTarget = id;
              setTour({ target: id, index: 0, playing: false });
              history.replaceState(null, "", `#tour/${id}`);
            }}
            onStep={(i) => setTour((t) => ({ ...t, index: Math.max(0, Math.min(tourSteps.length - 1, i)) }))}
            onPlay={(playing) => setTour((t) => ({ ...t, playing }))}
          />
        )}
        <ConceptPanel
          graph={graph}
          id={panelId}
          statusOf={statusOf}
          codeHtml={codeHtml}
          onClose={closePanel}
          onGo={focusConcept}
          onShowPath={showPath}
          onPlayTour={playTour}
          onRipple={view === "multiverse" ? (id) => multiverse.current?.ripple(id) : undefined}
          onJourney={view === "multiverse" ? (from, to) => multiverse.current?.journey(from, to) : undefined}
        />
      </section>
    </div>
  );
}
