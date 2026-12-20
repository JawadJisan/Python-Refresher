"use client";

import { useState } from "react";

export default function CopyButton({
  text,
  label = "Copy",
  copiedLabel = "Copied!",
  dark = false,
  className = "",
}: {
  /** Text to copy; a function is evaluated on click (e.g. to read location.href) */
  text: string | (() => string);
  label?: string;
  copiedLabel?: string;
  dark?: boolean;
  className?: string;
}) {
  const [copied, setCopied] = useState(false);
  const copy = async () => {
    const value = typeof text === "function" ? text() : text;
    try {
      await navigator.clipboard.writeText(value);
    } catch {
      const area = document.createElement("textarea");
      area.value = value;
      document.body.appendChild(area);
      area.select();
      document.execCommand("copy");
      area.remove();
    }
    setCopied(true);
    setTimeout(() => setCopied(false), 1600);
  };
  return (
    <button type="button" onClick={copy} className={`${dark ? "btn-dark" : "btn"} ${className}`}>
      {copied ? copiedLabel : label}
    </button>
  );
}
