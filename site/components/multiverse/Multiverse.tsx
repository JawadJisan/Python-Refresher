"use client";

// The Python multiverse, shared by the concept map (mode="full") and the home page hero (mode="hero").
// This wrapper is light: it decides whether to draw in 3D at all (useCan3D), lazy-loads the three.js scene,
// pauses it when nobody can see it, and shows the flat SVG picture until then (or instead).
import dynamic from "next/dynamic";
import { useRouter } from "next/navigation";
import { useEffect, useImperativeHandle, useMemo, useRef, useState } from "react";
import type { ConceptGraph, Status } from "@/lib/concept-graph";
import { buildLayout, defaultRippleSource, resolveJourneys, type Journey } from "@/lib/multiverse-layout";
import { useCan3D } from "@/lib/useCan3D";
import { useReducedMotion } from "@/lib/useReducedMotion";
import type { SceneApi } from "./MultiverseScene";
import { JourneyCard, MultiverseBar, RippleCard, type JourneyState, type RippleState } from "./MultiverseOverlay";
import MultiverseStill from "./MultiverseStill";

const Scene = dynamic(() => import("./MultiverseScene"), { ssr: false });

const JOURNEY_STEP_MS = 3200;

export interface MultiverseHandle {
  /** Fly to a concept's moon (the panel is opened by the caller) */
  focus(id: string): void;
  /** Light up everything `id` powers, one wave at a time */
  ripple(id: string): void;
  /** Fly every concept on the prerequisite path from `from` to `to` */
  journey(from: string, to: string, label?: string): void;
  home(): void;
}

interface MultiverseProps {
  mode: "full" | "hero";
  graph: ConceptGraph;
  statusOf: (id: string) => Status;
  /** Full mode: the concept open in the side panel */
  panelId?: string | null;
  /** Full mode: concepts lit by "Show path" in the panel */
  highlight?: Set<string>;
  /** Full mode: false while another map view is showing (rendering pauses) */
  active?: boolean;
  shift?: () => [number, number];
  /** Full mode: a moon was clicked */
  onSelect?: (id: string) => void;
  /** Full mode: a journey or ripple started (the map closes its panel) */
  onStory?: () => void;
  ref?: React.Ref<MultiverseHandle>;
}

export default function Multiverse({
  mode,
  graph,
  statusOf,
  panelId = null,
  highlight,
  active = true,
  shift,
  onSelect,
  onStory,
  ref,
}: MultiverseProps) {
  const full = mode === "full";
  const router = useRouter();
  const reduced = useReducedMotion();
  const can = useCan3D();
  const layout = useMemo(() => buildLayout(graph), [graph]);
  const journeys = useMemo(() => (full ? resolveJourneys(graph) : []), [graph, full]);
  const rippleSource = useMemo(() => defaultRippleSource(graph), [graph]);

  const [forced, setForced] = useState(false);
  const want3D = can === "3d" || (forced && can === "still");
  // Only download three.js once the view is first shown
  const [opened, setOpened] = useState(active);
  if (active && !opened) setOpened(true);
  const draw = want3D && opened;

  const [ready, setReady] = useState(false);
  const api = useRef<SceneApi | null>(null);
  const box = useRef<HTMLDivElement>(null);

  // Pause rendering when scrolled away or the browser tab is hidden
  const [onScreen, setOnScreen] = useState(true);
  const [pageVisible, setPageVisible] = useState(true);
  useEffect(() => {
    const el = box.current;
    if (!el || !draw) return;
    const io = new IntersectionObserver(([e]) => setOnScreen(e.isIntersecting), { rootMargin: "80px" });
    io.observe(el);
    const vis = () => setPageVisible(document.visibilityState === "visible");
    document.addEventListener("visibilitychange", vis);
    return () => {
      io.disconnect();
      document.removeEventListener("visibilitychange", vis);
    };
  }, [draw]);
  const running = active && onScreen && pageVisible;

  // ---------- stories: planet focus, journeys and ripples ----------
  const [planet, setPlanet] = useState<string | null>(null);
  const [journey, setJourney] = useState<JourneyState | null>(null);
  const [ripple, setRipple] = useState<RippleState | null>(null);

  const startJourney = (from: string, to: string, key: string, label: string) => {
    const steps = graph.pathBetween(from, to);
    if (steps.length === 0) return;
    onStory?.();
    setRipple(null);
    setPlanet(null);
    setJourney({ key, label, steps, index: 0, playing: !reduced });
  };
  const startRipple = (id: string) => {
    if (!graph.byId.has(id)) return;
    onStory?.();
    setJourney(null);
    setPlanet(null);
    setRipple({ source: id, depth: graph.descendants(id), t0: performance.now() });
    api.current?.home();
  };
  const clearAll = () => {
    setJourney(null);
    setRipple(null);
    setPlanet(null);
  };

  useImperativeHandle(ref, () => ({
    focus(id) {
      setPlanet(null);
      setRipple(null);
      setJourney((j) => (j ? { ...j, playing: false } : j));
      api.current?.flyToMoon(id);
    },
    ripple: startRipple,
    journey(from, to, label) {
      startJourney(from, to, "custom", label ?? `${graph.get(from).title} to ${graph.get(to).title}`);
    },
    home() {
      clearAll();
      api.current?.home();
    },
  }));

  // Journeys: fly to each step, and advance on a timer while playing
  const step = journey ? journey.steps[journey.index] : null;
  useEffect(() => {
    if (step && ready) api.current?.flyToMoon(step);
  }, [step, ready]);
  const playing = !!journey?.playing;
  const steps = journey?.steps.length ?? 0;
  useEffect(() => {
    if (!playing || !running) return;
    const timer = window.setInterval(() => {
      setJourney((j) => (!j ? j : j.index >= j.steps.length - 1 ? { ...j, playing: false } : { ...j, index: j.index + 1 }));
    }, JOURNEY_STEP_MS);
    return () => window.clearInterval(timer);
  }, [playing, running, steps]);

  // What the scene lights up
  const lit = useMemo(() => {
    if (journey) return new Set(journey.steps);
    if (ripple) return null; // the ripple lights by depth itself
    if (planet) return new Set(graph.moduleById.get(planet)!.concepts.map((c) => c.id));
    if (highlight && highlight.size) return highlight;
    return null;
  }, [journey, ripple, planet, highlight, graph]);
  const strong = journey ? lit : highlight && highlight.size ? highlight : null;

  // Hover tooltip, positioned inside the box
  const [tip, setTip] = useState<{ text: string; x: number; y: number } | null>(null);

  const onPlanet = (id: string) => {
    if (!full) {
      router.push(`/learn/${id}`);
      return;
    }
    setJourney(null);
    setRipple(null);
    setPlanet(id);
    api.current?.flyToPlanet(id);
  };
  const onMoon = (id: string) => {
    if (full) onSelect?.(id);
    else router.push(graph.get(id).lesson);
  };

  const showStill = !draw || !ready;
  return (
    <div ref={box} className={`mv mv-${mode}`}>
      {showStill && (
        <div className={`mv-still-wrap ${draw ? "mv-fading" : ""}`}>
          <MultiverseStill mode={mode} graph={graph} layout={layout} statusOf={statusOf} onMoon={full ? onSelect : undefined} />
          {full && !draw && (
            <div className="mv-gate">
              {can === "nowebgl" ? (
                <p>This browser can&apos;t draw 3D (WebGL is off), so here is a still picture. Tree and Orbit work everywhere.</p>
              ) : can === "still" ? (
                <>
                  <p>Showing a still picture to save motion and battery.</p>
                  <button type="button" className="cm-btn-yellow h-10" onClick={() => setForced(true)}>
                    Start the 3D view anyway
                  </button>
                </>
              ) : null}
            </div>
          )}
        </div>
      )}
      {draw && (
        <Scene
          mode={mode}
          graph={graph}
          layout={layout}
          statusOf={statusOf}
          lit={lit}
          strong={strong}
          ripple={ripple ? { depth: ripple.depth, t0: ripple.t0 } : null}
          current={step ?? (full ? panelId : null)}
          running={running}
          reduced={reduced}
          shift={shift}
          panelOpen={full && !!panelId}
          captionOpen={full && !!(journey || ripple)}
          onPlanet={onPlanet}
          onMoon={onMoon}
          onHover={(text, x, y) => {
            const r = box.current?.getBoundingClientRect();
            setTip(text && r ? { text, x: x - r.left, y: y - r.top } : null);
          }}
          onReady={(a) => {
            api.current = a;
            setReady(true);
          }}
        />
      )}
      {tip && (
        <div className="mv-tip" style={{ left: tip.x + 14, top: tip.y + 14 }}>
          {tip.text}
        </div>
      )}
      {full && draw && (
        <>
          <MultiverseBar
            journeys={journeys}
            rippleSource={rippleSource}
            graph={graph}
            activeKey={journey?.key ?? (ripple ? "ripple" : null)}
            onJourney={(j: Journey) => startJourney(j.from, j.to, j.key, j.label)}
            onRipple={startRipple}
            onHome={() => {
              clearAll();
              api.current?.home();
            }}
          />
          {journey && (
            <JourneyCard
              graph={graph}
              journey={journey}
              onStep={(i) => setJourney((j) => (j ? { ...j, index: Math.max(0, Math.min(j.steps.length - 1, i)) } : j))}
              onPlay={(p) => setJourney((j) => (j ? { ...j, playing: p } : j))}
              onEnd={() => {
                setJourney(null);
                api.current?.home();
              }}
            />
          )}
          {ripple && !journey && <RippleCard graph={graph} ripple={ripple} onEnd={() => setRipple(null)} />}
        </>
      )}
    </div>
  );
}
