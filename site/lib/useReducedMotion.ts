"use client";

import { useSyncExternalStore } from "react";

const QUERY = "(prefers-reduced-motion: reduce)";

function subscribe(listener: () => void) {
  const mq = window.matchMedia(QUERY);
  mq.addEventListener("change", listener);
  return () => mq.removeEventListener("change", listener);
}

/** True when the visitor asked the OS for less motion. Animations then run with zero duration. */
export function useReducedMotion(): boolean {
  return useSyncExternalStore(
    subscribe,
    () => window.matchMedia(QUERY).matches,
    () => false,
  );
}

/** Animation duration helper: `dur(650, reduced)` is 0 under reduced motion. */
export const dur = (ms: number, reduced: boolean) => (reduced ? 0 : ms);
