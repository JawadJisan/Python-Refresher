"use client";

import { useSyncExternalStore } from "react";

/**
 * Should this browser draw the 3D multiverse?
 * - "pending": server render and first paint (show the static picture)
 * - "3d": go ahead
 * - "still": it could, but shouldn't: reduced motion, a phone, or a low-end device
 * - "nowebgl": it can't
 */
export type Can3D = "pending" | "3d" | "still" | "nowebgl";

let webgl: boolean | null = null;

function hasWebGL() {
  if (webgl === null) {
    try {
      const canvas = document.createElement("canvas");
      webgl = Boolean(canvas.getContext("webgl2") ?? canvas.getContext("webgl"));
    } catch {
      webgl = false;
    }
  }
  return webgl;
}

function detect(): Can3D {
  if (!hasWebGL()) return "nowebgl";
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return "still";
  const touchOnly = matchMedia("(pointer: coarse)").matches && !matchMedia("(any-pointer: fine)").matches;
  if (touchOnly || window.innerWidth < 640) return "still";
  const nav = navigator as Navigator & { deviceMemory?: number };
  if ((nav.hardwareConcurrency ?? 8) < 4 || (nav.deviceMemory ?? 8) < 4) return "still";
  return "3d";
}

function subscribe(onChange: () => void) {
  const mq = matchMedia("(prefers-reduced-motion: reduce)");
  mq.addEventListener("change", onChange);
  window.addEventListener("resize", onChange);
  return () => {
    mq.removeEventListener("change", onChange);
    window.removeEventListener("resize", onChange);
  };
}

export function useCan3D(): Can3D {
  return useSyncExternalStore(subscribe, detect, () => "pending");
}
