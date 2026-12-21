// Where everything sits in the Python multiverse: the sun at the origin, one planet per module on a
// rising spiral, one moon per concept orbiting its planet, and a "light bridge" per prerequisite.
// Pure maths, no three.js, so the static SVG fallback can use it without loading the 3D engine.
import type { ConceptGraph } from "./concept-graph";

export type Vec3 = [number, number, number];

export interface PlanetLayout {
  id: string;
  index: number;
  code: string;
  title: string;
  color: string;
  pos: Vec3;
  radius: number;
  /** Radius of the moons' orbit around the planet */
  orbit: number;
  /** Orbit plane tilt (Euler angles about x and z, applied z first) */
  tiltX: number;
  tiltZ: number;
  /** Planets with a ring, purely decorative */
  ringed: boolean;
}

export interface MoonLayout {
  id: string;
  title: string;
  planet: number;
  /** Starting angle on the orbit */
  phase: number;
  /** Radians per second, signed (neighbouring planets spin opposite ways) */
  speed: number;
}

export interface LinkLayout {
  /** Moon indexes: `from` is the prerequisite, `to` the concept built on it */
  from: number;
  to: number;
  cross: boolean;
}

export interface Layout {
  planets: PlanetLayout[];
  moons: MoonLayout[];
  links: LinkLayout[];
  moonIndex: Map<string, number>;
  planetIndex: Map<string, number>;
  /** Distance from the origin that contains every orbit */
  extent: number;
}

export function buildLayout(graph: ConceptGraph): Layout {
  const planets: PlanetLayout[] = graph.modules.map((m, i) => {
    const count = graph.moduleById.get(m.id)!.concepts.length;
    const angle = i * 0.62 * Math.PI * 0.95 + 0.4;
    const r = 78 + i * 21;
    const radius = 6 + Math.min(4, count * 0.45);
    return {
      id: m.id,
      index: i,
      code: m.code,
      title: m.title,
      color: m.color,
      pos: [Math.cos(angle) * r, -46 + i * 9, Math.sin(angle) * r],
      radius,
      orbit: radius + 9,
      tiltX: ((i % 3) - 1) * 0.35,
      tiltZ: i % 2 ? 0.25 : -0.2,
      ringed: i % 4 === 3,
    };
  });
  const planetIndex = new Map(planets.map((p) => [p.id, p.index]));

  const moons: MoonLayout[] = [];
  for (const p of planets) {
    const list = graph.moduleById.get(p.id)!.concepts;
    list.forEach((c, k) => {
      moons.push({
        id: c.id,
        title: c.title,
        planet: p.index,
        phase: (k / list.length) * Math.PI * 2,
        speed: (0.05 + 0.02 * (p.index % 3)) * (p.index % 2 ? 1 : -1),
      });
    });
  }
  const moonIndex = new Map(moons.map((m, i) => [m.id, i]));

  const links: LinkLayout[] = [];
  for (const c of graph.concepts) {
    for (const pre of c.prerequisites) {
      const from = moonIndex.get(pre);
      const to = moonIndex.get(c.id);
      if (from === undefined || to === undefined) continue;
      links.push({ from, to, cross: moons[from].planet !== moons[to].planet });
    }
  }

  const extent = Math.max(60, ...planets.map((p) => Math.hypot(p.pos[0], p.pos[2]) + p.orbit));
  return { planets, moons, links, moonIndex, planetIndex, extent };
}

/** The point at angle `a` on a planet's tilted moon orbit, written into `out`. */
export function orbitPoint(p: PlanetLayout, a: number, out: Vec3 = [0, 0, 0]): Vec3 {
  // A point on the flat orbit circle, tilted about z, then x (same as three's Euler "XYZ" order)
  const x0 = Math.cos(a) * p.orbit;
  const z0 = Math.sin(a) * p.orbit;
  const x1 = x0 * Math.cos(p.tiltZ);
  const y1 = x0 * Math.sin(p.tiltZ);
  const cx = Math.cos(p.tiltX);
  const sx = Math.sin(p.tiltX);
  out[0] = p.pos[0] + x1;
  out[1] = p.pos[1] + y1 * cx - z0 * sx;
  out[2] = p.pos[2] + y1 * sx + z0 * cx;
  return out;
}

/** A moon's position at time `t` (seconds), written into `out`. */
export function moonPosition(layout: Layout, index: number, t: number, out: Vec3 = [0, 0, 0]): Vec3 {
  const moon = layout.moons[index];
  return orbitPoint(layout.planets[moon.planet], moon.phase + t * moon.speed, out);
}

/** The control point of a light bridge's curve: lifted above the midpoint, more for long hops. */
export function bridgeControl(a: Vec3, b: Vec3, cross: boolean, out: Vec3 = [0, 0, 0]): Vec3 {
  const d = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
  const mx = (a[0] + b[0]) / 2;
  const my = (a[1] + b[1]) / 2;
  const mz = (a[2] + b[2]) / 2;
  const lift = cross ? Math.max(8, d * 0.22) : 3 + d * 0.25;
  const len = Math.hypot(mx, my, mz) || 1;
  const push = cross ? d * 0.08 : 0;
  out[0] = mx + (mx / len) * push;
  out[1] = my + lift + (my / len) * push;
  out[2] = mz + (mz / len) * push;
  return out;
}

/** A point at `s` (0..1) on the quadratic Bezier a → c → b. */
export function bezier(a: Vec3, c: Vec3, b: Vec3, s: number, out: Vec3 = [0, 0, 0]): Vec3 {
  const u = 1 - s;
  for (let k = 0; k < 3; k++) out[k] = u * u * a[k] + 2 * u * s * c[k] + s * s * b[k];
  return out;
}

/** Where the camera starts: above and in front, far enough to see every orbit. */
export function homeCamera(layout: Layout): Vec3 {
  const d = layout.extent * 1.2;
  return [0, d * 0.5, d * 0.87];
}

/**
 * Project 3D points to 2D for the static fallback, seen from above and in front, then fit the result into
 * a `width` × `height` box. Each point becomes [x, y, scale], where scale shrinks with distance.
 */
export function projectAll(layout: Layout, points: Vec3[], width: number, height: number, pad = 24) {
  // Higher and further away than the 3D camera, so near planets don't loom over far ones
  const d = layout.extent * 3;
  const cam: Vec3 = [0, d * 0.7, d * 0.71];
  const len = Math.hypot(...cam);
  const f: Vec3 = [-cam[0] / len, -cam[1] / len, -cam[2] / len]; // looking at the origin
  const right: Vec3 = [-f[2], 0, f[0]]; // cross(f, up) with up = y, normalised below
  const rl = Math.hypot(...right) || 1;
  right[0] /= rl;
  right[2] /= rl;
  const up: Vec3 = [
    right[1] * f[2] - right[2] * f[1],
    right[2] * f[0] - right[0] * f[2],
    right[0] * f[1] - right[1] * f[0],
  ];
  const raw = points.map((p) => {
    const d = [p[0] - cam[0], p[1] - cam[1], p[2] - cam[2]];
    const z = d[0] * f[0] + d[1] * f[1] + d[2] * f[2];
    const x = (d[0] * right[0] + d[1] * right[1] + d[2] * right[2]) / z;
    const y = -(d[0] * up[0] + d[1] * up[1] + d[2] * up[2]) / z;
    return [x, y, 1 / z] as Vec3;
  });
  const xs = raw.map((r) => r[0]);
  const ys = raw.map((r) => r[1]);
  const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  const k = Math.min((width - 2 * pad) / (x1 - x0 || 1), (height - 2 * pad) / (y1 - y0 || 1));
  const ox = (width - (x1 - x0) * k) / 2;
  const oy = (height - (y1 - y0) * k) / 2;
  const meanDepth = raw.reduce((s, r) => s + r[2], 0) / raw.length;
  return {
    points: raw.map(([x, y, w]) => [ox + (x - x0) * k, oy + (y - y0) * k, w / meanDepth] as Vec3),
    /** Pixels per world unit at the average depth: multiply by a point's scale for its size */
    unit: k * meanDepth,
  };
}

export interface Journey {
  key: string;
  label: string;
  note: string;
  from: string;
  to: string;
}

/**
 * The preset journeys, resolved against the real concepts. "Variable to FastAPI" becomes "Variable to web
 * APIs" until a FastAPI concept exists (M12), and switches over by itself once it does.
 */
export function resolveJourneys(graph: ConceptGraph): Journey[] {
  const has = (id: string) => graph.byId.has(id);
  const first = graph.concepts[0]?.id ?? "";
  const variables = has("basics/variables-and-types") ? "basics/variables-and-types" : first;
  const fastapi = graph.concepts.find((c) => /fastapi/i.test(c.id))?.id;
  const out: Journey[] = [
    {
      key: "oop",
      label: "Variable to OOP",
      note: "How a name becomes an object",
      from: variables,
      to: "oop/polymorphism-and-duck-typing",
    },
    {
      key: "decorators",
      label: "Functions to decorators",
      note: "Wrapping behaviour",
      from: "functions/def-and-return",
      to: "advanced/decorators",
    },
    fastapi
      ? { key: "api", label: "Variable to FastAPI", note: "The full road to an API", from: variables, to: fastapi }
      : {
          key: "api",
          label: "Variable to web APIs",
          note: "The road so far (FastAPI arrives in M12)",
          from: variables,
          to: "concurrency-web/json-apis",
        },
  ];
  return out.filter((j) => has(j.from) && has(j.to) && graph.pathBetween(j.from, j.to).length > 1);
}

/** The concept a ripple starts from when none is chosen. */
export function defaultRippleSource(graph: ConceptGraph): string {
  return graph.byId.has("basics/variables-and-types") ? "basics/variables-and-types" : (graph.concepts[0]?.id ?? "");
}
