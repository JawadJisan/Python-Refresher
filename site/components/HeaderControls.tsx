"use client";

import { useSyncExternalStore } from "react";

/** Subscribe to attribute changes on <html> (theme class, data-size). */
function subscribeHtml(listener: () => void) {
  const observer = new MutationObserver(listener);
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ["class", "data-size"] });
  return () => observer.disconnect();
}

export function SearchButton() {
  return (
    <button
      type="button"
      onClick={() => window.dispatchEvent(new Event("open-search"))}
      className="flex items-center gap-2 rounded-lg border border-line bg-surface px-3 py-1.5 text-sm text-muted transition hover:border-ink/30 hover:text-ink"
      aria-label="Search lessons (Ctrl+K)"
    >
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" aria-hidden>
        <circle cx="11" cy="11" r="7" />
        <path d="m20 20-3.5-3.5" />
      </svg>
      <span className="hidden sm:inline">Search</span>
      <kbd className="hidden rounded border border-line px-1.5 font-mono text-[0.68rem] sm:inline">Ctrl K</kbd>
    </button>
  );
}

const SIZES = [
  { key: "sm", label: "A−", title: "Smaller text" },
  { key: "md", label: "A", title: "Default text size" },
  { key: "lg", label: "A+", title: "Larger text" },
] as const;

export function TextSize() {
  const size = useSyncExternalStore(
    subscribeHtml,
    () => document.documentElement.getAttribute("data-size") ?? "md",
    () => "md",
  );
  const choose = (key: string) => {
    if (key === "md") document.documentElement.removeAttribute("data-size");
    else document.documentElement.setAttribute("data-size", key);
    localStorage.setItem("pyrefresh:size", key);
  };
  return (
    <div className="hidden overflow-hidden rounded-lg border border-line md:flex" role="group" aria-label="Text size">
      {SIZES.map((s) => (
        <button
          key={s.key}
          type="button"
          title={s.title}
          onClick={() => choose(s.key)}
          aria-pressed={size === s.key}
          className={`px-2 py-1 text-xs font-semibold transition ${size === s.key ? "bg-ink text-bg" : "bg-surface text-muted hover:text-ink"}`}
        >
          {s.label}
        </button>
      ))}
    </div>
  );
}

export function ThemeToggle() {
  const dark = useSyncExternalStore(
    subscribeHtml,
    () => document.documentElement.classList.contains("dark"),
    () => false,
  );
  const toggle = () => {
    const next = !dark;
    document.documentElement.classList.toggle("dark", next);
    localStorage.setItem("pyrefresh:theme", next ? "dark" : "light");
  };
  return (
    <button
      type="button"
      onClick={toggle}
      className="rounded-lg border border-line bg-surface p-1.5 text-muted transition hover:text-ink"
      aria-label={dark ? "Switch to light mode" : "Switch to dark mode"}
      title={dark ? "Light mode" : "Dark mode"}
    >
      {dark ? (
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden>
          <circle cx="12" cy="12" r="4" />
          <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
        </svg>
      ) : (
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden>
          <path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z" />
        </svg>
      )}
    </button>
  );
}

/** Runs before paint (inlined in <head>) so there's no flash of the wrong theme/size. */
export const preferenceScript = `(function(){try{var t=localStorage.getItem("pyrefresh:theme");if(t==="dark"||(!t&&matchMedia("(prefers-color-scheme: dark)").matches))document.documentElement.classList.add("dark");var s=localStorage.getItem("pyrefresh:size");if(s&&s!=="md")document.documentElement.dataset.size=s;}catch(e){}})();`;
