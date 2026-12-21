"use client";
/* eslint-disable react-hooks/immutability -- three.js is imperative: the frame loop moves the camera and rewrites
   GPU buffers in place every frame, which is how @react-three/fiber is meant to be used (no React re-renders). */

// The 3D Python multiverse, drawn with @react-three/fiber. Loaded with next/dynamic (ssr: false) by
// Multiverse.tsx, so three.js is only downloaded by browsers that will actually draw it.
//
// Per-frame work happens in ONE useFrame: moon positions are computed once into a shared buffer, then
// reused by the instanced moons, their glows, the light bridges, the pulses, the labels and the camera.
import { Billboard, OrbitControls } from "@react-three/drei";
import { Canvas, useFrame, useThree, type ThreeEvent } from "@react-three/fiber";
import { useEffect, useLayoutEffect, useMemo, useRef } from "react";
import * as THREE from "three";
import type { OrbitControls as OrbitControlsImpl } from "three-stdlib";
import type { ConceptGraph, Status } from "@/lib/concept-graph";
import { bezier, bridgeControl, homeCamera, moonPosition, orbitPoint, type Layout, type Vec3 } from "@/lib/multiverse-layout";
import { glowTexture, textLabel, type Label } from "./sprites";

export interface SceneApi {
  /** Fly to a concept's moon and keep following it as it orbits */
  flyToMoon(id: string): void;
  flyToPlanet(moduleId: string): void;
  /** Back out to the whole universe, then auto-rotate again */
  home(): void;
}

export interface SceneProps {
  mode: "full" | "hero";
  graph: ConceptGraph;
  layout: Layout;
  statusOf: (id: string) => Status;
  /** Concepts drawn bright; everything else dims. null = all bright */
  lit: Set<string> | null;
  /** Links between two of these are drawn in yellow */
  strong: Set<string> | null;
  /** A ripple: each concept's depth from the source, and when it started (performance.now()) */
  ripple: { depth: Map<string, number>; t0: number } | null;
  /** The concept to emphasise (open in the panel, or the current journey step) */
  current: string | null;
  /** Render frames at all (false when off-screen, the page is hidden, or another tab is shown) */
  running: boolean;
  reduced: boolean;
  /** Full mode: where to aim so the side panel doesn't cover the focus (same as the 2D views) */
  shift?: () => [number, number];
  panelOpen: boolean;
  /** Full mode: the journey / ripple card is showing at the bottom left */
  captionOpen: boolean;
  onPlanet(moduleId: string): void;
  onMoon(id: string): void;
  onHover(text: string | null, x: number, y: number): void;
  onReady(api: SceneApi): void;
}

const SPACE = "#05080f";
const YELLOW = new THREE.Color("#ffd43b");
const SEG = 20; // segments per light bridge
const RIPPLE_STEP = 650; // ms per ripple wave
const LABEL = 0.06; // planet label height, as a fraction of the screen (labels keep their size at any distance)

/** Small seeded random generator, so the starfield is the same on every render. */
function seeded(seed: number) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

const ease = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

export default function MultiverseScene(props: SceneProps) {
  const { layout, running, mode } = props;
  const home = homeCamera(layout);
  const start: Vec3 = mode === "full" ? [home[0], home[1] * 1.7, home[2] * 1.7] : home;
  return (
    <Canvas
      className="mv-canvas"
      dpr={[1, 2]}
      frameloop={running ? "always" : "never"}
      camera={{ fov: 55, near: 0.5, far: layout.extent * 14, position: start }}
      gl={{ antialias: true, powerPreference: "high-performance" }}
    >
      <color attach="background" args={[SPACE]} />
      <fogExp2 attach="fog" args={[SPACE, 0.45 / layout.extent]} />
      <ambientLight color="#8899bb" intensity={0.65} />
      <pointLight color="#fff1c0" intensity={2.6} decay={0} />
      <Stars count={mode === "hero" ? 1500 : 4000} radius={layout.extent * 2} />
      <Universe {...props} />
    </Canvas>
  );
}

function Stars({ count, radius }: { count: number; radius: number }) {
  const geometry = useMemo(() => {
    const rand = seeded(7);
    const pos = new Float32Array(count * 3);
    const col = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) {
      const r = radius * (1 + rand() * 2.3);
      const th = rand() * Math.PI * 2;
      const ph = Math.acos(2 * rand() - 1);
      pos.set([r * Math.sin(ph) * Math.cos(th), r * Math.cos(ph), r * Math.sin(ph) * Math.sin(th)], i * 3);
      const w = 0.6 + rand() * 0.4;
      col.set([w, w, w * 1.05], i * 3);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    g.setAttribute("color", new THREE.BufferAttribute(col, 3));
    return g;
  }, [count, radius]);
  useEffect(() => () => geometry.dispose(), [geometry]);
  return (
    <points geometry={geometry}>
      <pointsMaterial size={1.6} sizeAttenuation={false} vertexColors fog={false} />
    </points>
  );
}

interface Flight {
  t0: number;
  dur: number;
  from: THREE.Vector3;
  to: THREE.Vector3;
  fromTarget: THREE.Vector3;
  target: THREE.Vector3;
  /** Moon index to follow, or null for a fixed point */
  track: number | null;
  follow: boolean;
  done?: () => void;
}

function Universe(props: SceneProps) {
  const { layout, graph, mode, statusOf } = props;
  const full = mode === "full";
  const latest = useRef(props);
  useLayoutEffect(() => {
    latest.current = props;
  });
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  const gl = useThree((s) => s.gl);
  const size = useThree((s) => s.size);
  const getState = useThree((s) => s.get);
  const controls = useRef<OrbitControlsImpl>(null);

  const n = layout.moons.length;
  const nl = layout.links.length;

  // ---------- static data and buffers (rebuilt only when the course changes) ----------
  const glow = useMemo(() => glowTexture(), []);
  const scene = useMemo(() => {
    const planetColor = layout.planets.map((p) => new THREE.Color(p.color));
    const linkColor = layout.links.map((l) =>
      planetColor[layout.moons[l.from].planet].clone().lerp(planetColor[layout.moons[l.to].planet], 0.5),
    );
    // Hero: a few pulses on cross-module bridges only
    const pulseLinks = full
      ? layout.links.map((_, i) => i)
      : layout.links.flatMap((l, i) => (l.cross ? [i] : [])).filter((_, k) => k % 3 === 0).slice(0, 12);
    return {
      planetColor,
      linkColor,
      pulseLinks,
      pulseT: Float32Array.from(pulseLinks, (_, k) => (k * 0.618) % 1),
      pos: new Float32Array(n * 3),
      dim: new Float32Array(n).fill(1),
      base: new Float32Array(n * 3),
    };
  }, [layout, full, n]);

  const geometries = useMemo(() => {
    const dynamic = (count: number) => {
      const g = new THREE.BufferGeometry();
      g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(count * 3), 3).setUsage(THREE.DynamicDrawUsage));
      g.setAttribute("color", new THREE.BufferAttribute(new Float32Array(count * 3), 3).setUsage(THREE.DynamicDrawUsage));
      g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), layout.extent * 3); // never culled
      return g;
    };
    return {
      bridges: dynamic(nl * SEG * 2),
      glows: dynamic(n),
      pulses: dynamic(scene.pulseLinks.length),
      moon: new THREE.SphereGeometry(1.9, 20, 20),
    };
  }, [layout, n, nl, scene]);

  const orbits = useMemo(
    () =>
      layout.planets.map((p) => {
        const pts = Array.from({ length: 97 }, (_, j) => new THREE.Vector3(...orbitPoint(p, (j / 96) * Math.PI * 2)));
        return new THREE.BufferGeometry().setFromPoints(pts);
      }),
    [layout],
  );

  // The dashed "learning road" from the sun through every planet in course order
  const road = useMemo(() => {
    const pts = [new THREE.Vector3(), ...layout.planets.map((p) => new THREE.Vector3(...p.pos))];
    const curve = new THREE.CatmullRomCurve3(pts);
    const line = new THREE.Line(
      new THREE.BufferGeometry().setFromPoints(curve.getPoints(400)),
      new THREE.LineDashedMaterial({ color: 0xffffff, transparent: true, opacity: 0.16, dashSize: 3, gapSize: 4 }),
    );
    line.computeLineDistances();
    return line;
  }, [layout]);

  const labels = useMemo(() => {
    const planet = layout.planets.map((p) => textLabel(`${p.code} ${p.title}`, { size: 30, weight: 700, color: p.color }));
    const moon = full ? layout.moons.map((m) => textLabel(m.title, { size: 24, weight: 500 })) : [];
    const sun = textLabel("Python", { size: 40, weight: 700, color: "#ffd43b" });
    return { planet, moon, sun };
  }, [layout, full]);

  useEffect(
    () => () => {
      glow.dispose();
      Object.values(geometries).forEach((g) => g.dispose());
      orbits.forEach((g) => g.dispose());
      road.geometry.dispose();
      (road.material as THREE.Material).dispose();
      const all: Label[] = [...labels.planet, ...labels.moon, labels.sun];
      all.forEach((l) => l.texture.dispose());
    },
    [glow, geometries, orbits, road, labels],
  );

  // Moon base colours follow progress: not started = dim module colour, learning = module colour, done = yellow
  useEffect(() => {
    layout.moons.forEach((m, i) => {
      const s = statusOf(m.id);
      const c = s === 2 ? YELLOW : scene.planetColor[m.planet];
      const k = s === 0 ? 0.45 : 1;
      scene.base[i * 3] = c.r * k;
      scene.base[i * 3 + 1] = c.g * k;
      scene.base[i * 3 + 2] = c.b * k;
    });
  }, [statusOf, layout, scene]);

  // ---------- refs to the objects the frame loop updates ----------
  const moonMesh = useRef<THREE.InstancedMesh>(null);
  const planetMats = useRef<(THREE.MeshStandardMaterial | null)[]>([]);
  const planetLabels = useRef<(THREE.Sprite | null)[]>([]);
  const moonLabels = useRef<(THREE.Sprite | null)[]>([]);
  const focusGlow = useRef<THREE.Sprite>(null);
  const sunGlow = useRef<THREE.Sprite>(null);
  const fly = useRef<Flight | null>(null);
  const clock = useRef({ t: 0 });

  useLayoutEffect(() => {
    const mesh = moonMesh.current;
    if (!mesh) return;
    const white = new THREE.Color(1, 1, 1);
    for (let i = 0; i < n; i++) mesh.setColorAt(i, white); // creates instanceColor before the first frame
  }, [n]);

  // ---------- camera ----------
  // Scratch objects reused every frame, so the loop allocates nothing
  const tmp = useMemo(
    () => ({
      v: [0, 0, 0] as Vec3,
      a: new THREE.Vector3(),
      b: new THREE.Vector3(),
      m4: new THREE.Matrix4(),
      col: new THREE.Color(),
      p0: [0, 0, 0] as Vec3,
      p1: [0, 0, 0] as Vec3,
      p2: [0, 0, 0] as Vec3,
      prev: [0, 0, 0] as Vec3,
      next: [0, 0, 0] as Vec3,
      linkOn: new Uint8Array(nl),
      linkStrong: new Uint8Array(nl),
    }),
    [nl],
  );
  const moonVec = (i: number, out: THREE.Vector3) => out.set(scene.pos[i * 3], scene.pos[i * 3 + 1], scene.pos[i * 3 + 2]);

  const flyTo = (target: THREE.Vector3, dist: number, dur: number, track: number | null = null, done?: () => void) => {
    const c = controls.current;
    if (!c) return;
    c.autoRotate = false;
    const dir = camera.position.clone().sub(c.target).normalize();
    const to = target.clone().add(dir.multiplyScalar(dist)).add(new THREE.Vector3(0, dist * 0.25, 0));
    fly.current = {
      t0: performance.now(),
      dur: latest.current.reduced ? 1 : dur,
      from: camera.position.clone(),
      to,
      fromTarget: c.target.clone(),
      target: target.clone(),
      track,
      follow: false,
      done,
    };
  };
  const goHome = () => {
    const d = Math.hypot(...homeCamera(layout));
    flyTo(new THREE.Vector3(), d * 0.97, 1800, null, () => {
      if (controls.current) controls.current.autoRotate = !latest.current.reduced;
    });
  };
  const apiRef = useRef({ flyTo, goHome });
  useLayoutEffect(() => {
    apiRef.current = { flyTo, goHome };
  });

  useEffect(() => {
    const api: SceneApi = {
      flyToMoon(id) {
        const i = layout.moonIndex.get(id);
        if (i === undefined) return;
        apiRef.current.flyTo(moonVec(i, new THREE.Vector3()), 48, 1500, i);
      },
      flyToPlanet(id) {
        const p = layout.planets[layout.planetIndex.get(id) ?? -1];
        if (p) apiRef.current.flyTo(new THREE.Vector3(...p.pos), p.orbit * 3.4, 1600);
      },
      home: () => apiRef.current.goHome(),
    };
    latest.current.onReady(api);
    if (process.env.NODE_ENV !== "production") {
      // For checking the scene from the browser console / automated tests
      (window as unknown as { __mv?: object }).__mv = { api, camera, controls, layout, pos: scene.pos, getState };
    }
    // Full view: swoop in from far away on first load
    if (full) apiRef.current.goHome();
    // eslint-disable-next-line react-hooks/exhaustive-deps -- moonVec reads the shared buffer, stable per layout
  }, [layout, full]);

  // Dragging cancels "follow the moon"; in the full view it also stops auto-rotate
  useEffect(() => {
    const el = gl.domElement;
    const stop = () => {
      if (fly.current?.follow) fly.current = null;
    };
    el.addEventListener("pointerdown", stop);
    return () => el.removeEventListener("pointerdown", stop);
  }, [gl]);

  // Keep the focus clear of the side panel (full) or of the headline (hero), by shifting the picture
  const { panelOpen, captionOpen } = props;
  useEffect(() => {
    let dx = 0;
    let dy = 0;
    if (full && panelOpen && latest.current.shift) [dx, dy] = latest.current.shift();
    if (full && captionOpen) {
      if (size.width > 860) dx -= 230;
      else dy += size.height * 0.25;
    }
    if (!full && size.width > 900) dx = -size.width * 0.18;
    if (dx || dy) camera.setViewOffset(size.width, size.height, dx, dy, size.width, size.height);
    else camera.clearViewOffset();
  }, [camera, full, panelOpen, captionOpen, size.width, size.height]);

  // ---------- the frame loop ----------
  useFrame((state, delta) => {
    const p = latest.current;
    const dt = Math.min(0.05, delta);
    const now = performance.now();
    if (!p.reduced) clock.current.t += dt;
    const T = clock.current.t;
    if (process.env.NODE_ENV !== "production") {
      const w = window as unknown as { __mvFrames?: number };
      w.__mvFrames = (w.__mvFrames ?? 0) + 1;
    }

    const lit = p.lit;
    const ripple = p.ripple;
    const elapsed = ripple ? (p.reduced ? Infinity : now - ripple.t0) : 0;
    const currentIdx = p.current ? (layout.moonIndex.get(p.current) ?? -1) : -1;

    // Moons
    const mesh = moonMesh.current;
    const { m4, col } = tmp;
    const glowPos = geometries.glows.attributes.position.array as Float32Array;
    const glowCol = geometries.glows.attributes.color.array as Float32Array;
    for (let i = 0; i < n; i++) {
      const v = moonPosition(layout, i, T, tmp.v);
      scene.pos.set(v, i * 3);
      const id = layout.moons[i].id;
      let on = !lit || lit.has(id);
      if (ripple) {
        const d = ripple.depth.get(id);
        on = d !== undefined && elapsed / RIPPLE_STEP >= d;
      }
      scene.dim[i] += ((on ? 1 : 0.12) - scene.dim[i]) * Math.min(1, dt * 5);
      const dim = scene.dim[i];
      const cur = i === currentIdx;
      const k = 0.15 + 0.85 * dim;
      if (mesh) {
        const s = (cur ? 1.6 : 1) * (0.75 + 0.25 * dim);
        m4.makeScale(s, s, s).setPosition(v[0], v[1], v[2]);
        mesh.setMatrixAt(i, m4);
        col.setRGB(scene.base[i * 3] * k, scene.base[i * 3 + 1] * k, scene.base[i * 3 + 2] * k);
        mesh.setColorAt(i, col);
      }
      glowPos.set(v, i * 3);
      const g = 0.55 * dim;
      glowCol[i * 3] = scene.base[i * 3] * g;
      glowCol[i * 3 + 1] = scene.base[i * 3 + 1] * g;
      glowCol[i * 3 + 2] = scene.base[i * 3 + 2] * g;
      const label = moonLabels.current[i];
      if (label) {
        tmp.a.set(v[0], v[1], v[2]);
        const dc = state.camera.position.distanceTo(tmp.a);
        label.position.set(v[0], v[1] + 3.6, v[2]);
        label.visible = (dc < 110 || cur || (!!lit && lit.has(id) && dc < 260)) && dim > 0.5;
      }
    }
    if (mesh) {
      mesh.instanceMatrix.needsUpdate = true;
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
      mesh.computeBoundingSphere(); // moons move, so picking needs a fresh bound
    }
    geometries.glows.attributes.position.needsUpdate = true;
    geometries.glows.attributes.color.needsUpdate = true;

    // The emphasised moon gets an extra pulsing glow
    const fg = focusGlow.current;
    if (fg) {
      fg.visible = currentIdx >= 0;
      if (currentIdx >= 0) {
        fg.position.set(scene.pos[currentIdx * 3], scene.pos[currentIdx * 3 + 1], scene.pos[currentIdx * 3 + 2]);
        const s = 14 + Math.sin(T * 6) * 2;
        fg.scale.set(s, s, 1);
      }
    }
    if (sunGlow.current) (sunGlow.current.material as THREE.SpriteMaterial).opacity = 0.8 + Math.sin(T * 1.5) * 0.1;

    // Light bridges and their pulses
    const bPos = geometries.bridges.attributes.position.array as Float32Array;
    const bCol = geometries.bridges.attributes.color.array as Float32Array;
    const { p0: a, p1: b, p2: c, prev, next, linkOn, linkStrong } = tmp;
    const strong = p.strong;
    layout.links.forEach((l, li) => {
      a[0] = scene.pos[l.from * 3];
      a[1] = scene.pos[l.from * 3 + 1];
      a[2] = scene.pos[l.from * 3 + 2];
      b[0] = scene.pos[l.to * 3];
      b[1] = scene.pos[l.to * 3 + 1];
      b[2] = scene.pos[l.to * 3 + 2];
      bridgeControl(a, b, l.cross, c);
      const ida = layout.moons[l.from].id;
      const idb = layout.moons[l.to].id;
      let on = !lit || (lit.has(ida) && lit.has(idb));
      let isStrong = !!strong && strong.has(ida) && strong.has(idb);
      if (ripple) {
        const da = ripple.depth.get(ida);
        const db = ripple.depth.get(idb);
        on = da !== undefined && db === da + 1 && elapsed / RIPPLE_STEP >= db - 0.5;
        isStrong = on;
      }
      linkOn[li] = on ? 1 : 0;
      linkStrong[li] = isStrong ? 1 : 0;
      const bright = (on ? (isStrong ? 0.95 : l.cross ? 0.2 : 0.15) : 0.025) * (full ? 1 : 0.7);
      const lc = isStrong ? YELLOW : scene.linkColor[li];
      bezier(a, c, b, 0, prev);
      for (let s = 1; s <= SEG; s++) {
        bezier(a, c, b, s / SEG, next);
        const o = (li * SEG + s - 1) * 6;
        bPos[o] = prev[0];
        bPos[o + 1] = prev[1];
        bPos[o + 2] = prev[2];
        bPos[o + 3] = next[0];
        bPos[o + 4] = next[1];
        bPos[o + 5] = next[2];
        for (let e = 0; e < 6; e += 3) {
          bCol[o + e] = lc.r * bright;
          bCol[o + e + 1] = lc.g * bright;
          bCol[o + e + 2] = lc.b * bright;
        }
        prev[0] = next[0];
        prev[1] = next[1];
        prev[2] = next[2];
      }
    });
    geometries.bridges.attributes.position.needsUpdate = true;
    geometries.bridges.attributes.color.needsUpdate = true;

    const pPos = geometries.pulses.attributes.position.array as Float32Array;
    const pCol = geometries.pulses.attributes.color.array as Float32Array;
    scene.pulseLinks.forEach((li, k) => {
      const l = layout.links[li];
      const isStrong = linkStrong[li] === 1;
      if (!p.reduced) scene.pulseT[k] = (scene.pulseT[k] + dt * (isStrong ? 0.7 : 0.25)) % 1;
      a[0] = scene.pos[l.from * 3];
      a[1] = scene.pos[l.from * 3 + 1];
      a[2] = scene.pos[l.from * 3 + 2];
      b[0] = scene.pos[l.to * 3];
      b[1] = scene.pos[l.to * 3 + 1];
      b[2] = scene.pos[l.to * 3 + 2];
      bridgeControl(a, b, l.cross, c);
      pPos.set(bezier(a, c, b, scene.pulseT[k], next), k * 3);
      const lc = isStrong ? YELLOW : scene.linkColor[li];
      const bright = p.reduced ? 0 : linkOn[li] ? (isStrong ? 1 : 0.6) : 0;
      pCol[k * 3] = lc.r * bright;
      pCol[k * 3 + 1] = lc.g * bright;
      pCol[k * 3 + 2] = lc.b * bright;
    });
    geometries.pulses.attributes.position.needsUpdate = true;
    geometries.pulses.attributes.color.needsUpdate = true;

    // Planets dim when none of their concepts is lit
    layout.planets.forEach((pl, i) => {
      const on = !lit || graph.moduleById.get(pl.id)!.concepts.some((x) => lit.has(x.id));
      const mat = planetMats.current[i];
      if (mat) mat.emissiveIntensity = on ? 0.28 : 0.04;
      const lab = planetLabels.current[i];
      if (lab) (lab.material as THREE.SpriteMaterial).opacity = on ? 1 : 0.3;
    });

    // Camera flights
    const f = fly.current;
    const ctl = controls.current;
    if (f && ctl) {
      if (!f.follow) {
        const kf = Math.min(1, (now - f.t0) / f.dur);
        const e = ease(kf);
        const target = f.track !== null ? moonVec(f.track, tmp.a) : f.target;
        const to = f.track !== null ? tmp.b.copy(target).add(f.to).sub(f.target) : f.to;
        camera.position.lerpVectors(f.from, to, e);
        ctl.target.lerpVectors(f.fromTarget, target, e);
        if (kf >= 1) {
          f.done?.();
          if (f.track !== null) f.follow = true;
          else fly.current = null;
        }
      } else if (f.track !== null) {
        const d = moonVec(f.track, tmp.a).sub(ctl.target);
        ctl.target.add(d);
        camera.position.add(d);
      }
    }
  });

  // ---------- pointer handling ----------
  function hover(e: ThreeEvent<PointerEvent>, text: string | null) {
    if (text) e.stopPropagation();
    gl.domElement.style.cursor = text ? "pointer" : "";
    latest.current.onHover(text, e.nativeEvent.clientX, e.nativeEvent.clientY);
  }
  const isDrag = (e: ThreeEvent<MouseEvent>) => e.delta > 6;

  return (
    <>
      <OrbitControls
        ref={controls}
        makeDefault
        enableDamping
        dampingFactor={0.07}
        enablePan={full}
        enableZoom={full}
        minDistance={8}
        maxDistance={layout.extent * 3}
        autoRotate={!props.reduced && !full}
        autoRotateSpeed={full ? 0.35 : 0.25}
        onStart={() => {
          if (full && controls.current) controls.current.autoRotate = false;
        }}
      />

      {/* Nebulae far behind everything */}
      {(
        [
          ["#1d4e89", -1.7, 0.4, -2.4, 3],
          ["#7a2a4a", 2, -0.35, -1.7, 2.7],
          ["#0f5c55", -0.7, -0.9, 1.7, 2.4],
          ["#3a2a7a", 1.4, 1, 2, 2.4],
        ] as const
      ).map(([color, x, y, z, s]) => (
        <sprite key={color} position={[x * layout.extent, y * layout.extent, z * layout.extent]} scale={[s * layout.extent, s * layout.extent, 1]}>
          <spriteMaterial map={glow} color={color} transparent opacity={0.35} blending={THREE.AdditiveBlending} depthWrite={false} fog={false} />
        </sprite>
      ))}

      {/* The Python sun */}
      <mesh>
        <sphereGeometry args={[14, 48, 48]} />
        <meshBasicMaterial color="#ffd43b" />
      </mesh>
      <sprite ref={sunGlow} scale={[90, 90, 1]}>
        <spriteMaterial map={glow} color="#ffc61a" transparent opacity={0.9} blending={THREE.AdditiveBlending} depthWrite={false} />
      </sprite>
      <sprite scale={[170, 170, 1]}>
        <spriteMaterial map={glow} color="#3776ab" transparent opacity={0.45} blending={THREE.AdditiveBlending} depthWrite={false} />
      </sprite>
      <sprite position={[0, 22, 0]} scale={[labels.sun.aspect * LABEL * 1.3, LABEL * 1.3, 1]} renderOrder={5}>
        <spriteMaterial map={labels.sun.texture} transparent depthWrite={false} sizeAttenuation={false} fog={false} />
      </sprite>

      <primitive object={road} />

      {/* Planets: one per module */}
      {layout.planets.map((pl, i) => {
        const fraction = graph.moduleFraction(pl.id, statusOf);
        return (
          <group key={pl.id} position={pl.pos}>
            <mesh
              onClick={(e) => {
                if (isDrag(e)) return;
                e.stopPropagation();
                latest.current.onPlanet(pl.id);
              }}
              onPointerOver={(e) => hover(e, `${pl.code} · ${pl.title}`)}
              onPointerOut={(e) => hover(e, null)}
            >
              <sphereGeometry args={[pl.radius, 40, 40]} />
              <meshStandardMaterial
                ref={(m) => {
                  planetMats.current[i] = m;
                }}
                color={pl.color}
                emissive={pl.color}
                emissiveIntensity={0.28}
                roughness={0.55}
                metalness={0.15}
              />
            </mesh>
            <sprite scale={[pl.radius * 5, pl.radius * 5, 1]}>
              <spriteMaterial map={glow} color={pl.color} transparent opacity={0.38} blending={THREE.AdditiveBlending} depthWrite={false} />
            </sprite>
            {pl.ringed && (
              <mesh rotation={[Math.PI / 2.4, 0, 0]}>
                <ringGeometry args={[pl.radius * 1.4, pl.radius * 1.9, 64]} />
                <meshBasicMaterial color={pl.color} transparent opacity={0.35} side={THREE.DoubleSide} />
              </mesh>
            )}
            {/* Module progress: a yellow arc around the planet, always facing the camera */}
            <Billboard>
              <mesh>
                <ringGeometry args={[pl.radius * 1.18, pl.radius * 1.26, 64]} />
                <meshBasicMaterial color="#ffffff" transparent opacity={0.12} />
              </mesh>
              {fraction > 0 && (
                <mesh>
                  <ringGeometry args={[pl.radius * 1.16, pl.radius * 1.3, 64, 1, Math.PI / 2, -fraction * Math.PI * 2]} />
                  <meshBasicMaterial color="#ffd43b" side={THREE.DoubleSide} />
                </mesh>
              )}
            </Billboard>
            <sprite
              ref={(s) => {
                planetLabels.current[i] = s;
              }}
              position={[0, pl.radius + 4, 0]}
              center={[0.5, 0]}
              scale={[labels.planet[i].aspect * LABEL, LABEL, 1]}
              renderOrder={5}
            >
              <spriteMaterial map={labels.planet[i].texture} transparent depthWrite={false} sizeAttenuation={false} fog={false} />
            </sprite>
          </group>
        );
      })}

      {/* Moon orbits */}
      {layout.planets.map((pl, i) => (
        <lineLoop key={pl.id} geometry={orbits[i]}>
          <lineBasicMaterial color={pl.color} transparent opacity={0.18} />
        </lineLoop>
      ))}

      {/* Moons: one instanced mesh for every concept */}
      <instancedMesh
        ref={moonMesh}
        args={[geometries.moon, undefined, n]}
        onClick={(e) => {
          if (isDrag(e) || e.instanceId === undefined) return;
          e.stopPropagation();
          latest.current.onMoon(layout.moons[e.instanceId].id);
        }}
        onPointerOver={(e) => {
          if (e.instanceId === undefined) return;
          const id = layout.moons[e.instanceId].id;
          const s = latest.current.statusOf(id);
          hover(e, `${layout.moons[e.instanceId].title}${s === 2 ? " · done" : s === 1 ? " · learning" : ""}`);
        }}
        onPointerOut={(e) => hover(e, null)}
      >
        {/* Unlit, so a moon's progress colour reads the same on its night side */}
        <meshBasicMaterial />
      </instancedMesh>
      <points geometry={geometries.glows}>
        <pointsMaterial map={glow} size={9} vertexColors transparent blending={THREE.AdditiveBlending} depthWrite={false} />
      </points>
      <sprite ref={focusGlow} visible={false}>
        <spriteMaterial map={glow} color="#ffd43b" transparent opacity={0.9} blending={THREE.AdditiveBlending} depthWrite={false} />
      </sprite>
      {labels.moon.map((lab, i) => (
        <sprite
          key={layout.moons[i].id}
          ref={(s) => {
            moonLabels.current[i] = s;
          }}
          scale={[lab.aspect * 2.5, 2.5, 1]}
          renderOrder={5}
          visible={false}
        >
          <spriteMaterial map={lab.texture} transparent depthWrite={false} />
        </sprite>
      ))}

      {/* Light bridges and pulses */}
      <lineSegments geometry={geometries.bridges}>
        <lineBasicMaterial vertexColors transparent blending={THREE.AdditiveBlending} depthWrite={false} />
      </lineSegments>
      <points geometry={geometries.pulses}>
        <pointsMaterial map={glow} size={full ? 3.4 : 4.5} vertexColors transparent blending={THREE.AdditiveBlending} depthWrite={false} />
      </points>
    </>
  );
}
