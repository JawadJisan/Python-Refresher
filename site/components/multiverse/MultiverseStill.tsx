// The multiverse as a flat picture: the same layout projected to 2D, drawn as SVG. Server-rendered, so it is
// what everyone sees first, and what phones, reduced-motion users and low-end devices keep. Planets are real
// links to their module's lessons; in the full view, moons open the concept panel.
import Link from "next/link";
import { useMemo } from "react";
import type { ConceptGraph, Status } from "@/lib/concept-graph";
import { moonPosition, projectAll, type Layout, type Vec3 } from "@/lib/multiverse-layout";

const W = 1200;
const H = 720;

interface StillProps {
  mode: "full" | "hero";
  graph: ConceptGraph;
  layout: Layout;
  statusOf: (id: string) => Status;
  onMoon?: (id: string) => void;
}

export default function MultiverseStill({ mode, graph, layout, statusOf, onMoon }: StillProps) {
  const { sun, planets, moons, unit } = useMemo(() => {
    const pts: Vec3[] = [[0, 0, 0], ...layout.planets.map((p) => p.pos), ...layout.moons.map((_, i) => moonPosition(layout, i, 0))];
    const { points, unit } = projectAll(layout, pts, W, H, 40);
    return { sun: points[0], planets: points.slice(1, 1 + layout.planets.length), moons: points.slice(1 + layout.planets.length), unit };
  }, [layout]);

  // Draw far things first so near planets sit on top
  const order = layout.planets.map((_, i) => i).sort((a, b) => planets[a][2] - planets[b][2]);

  return (
    <svg className="mv-still" viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="xMidYMid meet" role="img" aria-label="The Python multiverse: every module as a planet, every concept as a moon">
      <defs>
        <radialGradient id="mv-glow">
          <stop offset="0" stopColor="#fff" stopOpacity="0.9" />
          <stop offset="0.3" stopColor="#fff" stopOpacity="0.35" />
          <stop offset="1" stopColor="#fff" stopOpacity="0" />
        </radialGradient>
      </defs>

      {/* Light bridges */}
      <g fill="none" strokeWidth="1">
        {layout.links.map((l) => {
          const a = moons[l.from];
          const b = moons[l.to];
          const lift = Math.hypot(b[0] - a[0], b[1] - a[1]) * (l.cross ? 0.3 : 0.2);
          return (
            <path
              key={`${l.from}-${l.to}`}
              d={`M${a[0]},${a[1]} Q${(a[0] + b[0]) / 2},${(a[1] + b[1]) / 2 - lift} ${b[0]},${b[1]}`}
              stroke={layout.planets[layout.moons[l.to].planet].color}
              strokeOpacity={l.cross ? 0.3 : 0.22}
            />
          );
        })}
      </g>

      {/* The sun */}
      <circle cx={sun[0]} cy={sun[1]} r={60 * unit * sun[2]} fill="url(#mv-glow)" opacity="0.4" />
      <circle cx={sun[0]} cy={sun[1]} r={48 * unit * sun[2]} fill="#ffc61a" opacity="0.35" />
      <circle cx={sun[0]} cy={sun[1]} r={14 * unit * sun[2]} fill="#ffd43b" />
      <text x={sun[0]} y={sun[1] - 22 * unit * sun[2]} textAnchor="middle" className="mv-still-sun">
        Python
      </text>

      {order.map((i) => {
        const p = layout.planets[i];
        const [x, y, s] = planets[i];
        const r = p.radius * unit * s;
        const fraction = graph.moduleFraction(p.id, statusOf);
        return (
          <g key={p.id}>
            <circle cx={x} cy={y} r={r * 2.6} fill={p.color} opacity="0.13" />
            {layout.moons.flatMap((m, k) => {
              if (m.planet !== i) return [];
              const [mx, my, ms] = moons[k];
              const st = statusOf(m.id);
              const fill = st === 2 ? "#ffd43b" : p.color;
              const moon = (
                <circle
                  key={m.id}
                  cx={mx}
                  cy={my}
                  r={1.9 * unit * ms * (st === 2 ? 1.3 : 1)}
                  fill={fill}
                  opacity={st === 0 ? 0.55 : 1}
                  className={onMoon ? "mv-still-moon" : undefined}
                  onClick={onMoon ? () => onMoon(m.id) : undefined}
                >
                  <title>{m.title}</title>
                </circle>
              );
              return [moon];
            })}
            <Link href={`/learn/${p.id}`} className="mv-still-planet" aria-label={`${p.code} ${p.title}: open the lessons`}>
              <circle cx={x} cy={y} r={r} fill={p.color} />
              {fraction > 0 && (
                <circle
                  cx={x}
                  cy={y}
                  r={r * 1.25}
                  fill="none"
                  stroke="#ffd43b"
                  strokeWidth="3"
                  pathLength={100}
                  strokeDasharray={`${fraction * 100} 100`}
                  transform={`rotate(-90 ${x} ${y})`}
                />
              )}
              {mode === "full" || i % 2 === 0 || layout.planets.length <= 6 ? (
                <text x={x} y={y - r - 8} textAnchor="middle" fill={p.color} className="mv-still-label">
                  {p.code} {p.title}
                </text>
              ) : null}
            </Link>
          </g>
        );
      })}
    </svg>
  );
}
