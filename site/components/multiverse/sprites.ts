// Canvas-drawn textures for the multiverse: a soft glow and text labels. Drawn locally, so no font or
// image is fetched from a CDN.
import * as THREE from "three";

export function glowTexture(): THREE.Texture {
  const c = document.createElement("canvas");
  c.width = c.height = 128;
  const g = c.getContext("2d")!;
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, "rgba(255,255,255,1)");
  gr.addColorStop(0.25, "rgba(255,255,255,0.55)");
  gr.addColorStop(1, "rgba(255,255,255,0)");
  g.fillStyle = gr;
  g.fillRect(0, 0, 128, 128);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

/** The site's display font (Bricolage Grotesque via next/font), for labels drawn on a canvas. */
export function displayFont(): string {
  const v = getComputedStyle(document.body).getPropertyValue("--font-bricolage").trim();
  return v ? `${v}, system-ui, sans-serif` : "system-ui, sans-serif";
}

export interface Label {
  texture: THREE.Texture;
  /** Width / height of the label in world units for a height of 1 */
  aspect: number;
}

export function textLabel(text: string, { size = 28, weight = 600, color = "#ffffff", font = displayFont() } = {}): Label {
  const c = document.createElement("canvas");
  const g = c.getContext("2d")!;
  const spec = `${weight} ${size * 2}px ${font}`; // drawn at 2x for crisp text
  g.font = spec;
  const w = Math.ceil(g.measureText(text).width) + 48;
  const h = size * 2 + 36;
  c.width = w;
  c.height = h;
  g.font = spec;
  g.textBaseline = "middle";
  g.lineJoin = "round";
  g.lineWidth = 12;
  g.strokeStyle = "rgba(4,6,12,0.85)";
  g.strokeText(text, 24, h / 2);
  g.fillStyle = color;
  g.fillText(text, 24, h / 2);
  const texture = new THREE.CanvasTexture(c);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.minFilter = THREE.LinearFilter;
  return { texture, aspect: w / h };
}
