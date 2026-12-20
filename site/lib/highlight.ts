// Shiki highlighter (JS regex engine, loaded synchronously). Shiki reads the clock while
// tokenising, which Cache Components rejects during prerender, so `highlight` is a
// "use cache" function: each (code, lang) pair is highlighted once at build time.
import { cacheLife } from "next/cache";
import { createHighlighterCoreSync } from "shiki/core";
import { createJavaScriptRegexEngine } from "shiki/engine/javascript";
import bash from "@shikijs/langs/bash";
import ini from "@shikijs/langs/ini";
import javascript from "@shikijs/langs/javascript";
import json from "@shikijs/langs/json";
import powershell from "@shikijs/langs/powershell";
import python from "@shikijs/langs/python";
import toml from "@shikijs/langs/toml";
import typescript from "@shikijs/langs/typescript";
import yaml from "@shikijs/langs/yaml";
import { syntax } from "./syntax-colors";

const theme = {
  name: "pyrefresh-plum",
  type: "dark" as const,
  colors: { "editor.background": "#241c2a", "editor.foreground": syntax.text },
  tokenColors: [
    { scope: ["comment", "punctuation.definition.comment"], settings: { foreground: syntax.comment, fontStyle: "italic" } },
    { scope: ["keyword", "storage", "storage.type", "keyword.operator.logical", "keyword.operator.word"], settings: { foreground: syntax.keyword } },
    { scope: ["string", "punctuation.definition.string"], settings: { foreground: syntax.string } },
    { scope: ["constant.character.escape", "constant.character.format.placeholder", "meta.fstring.python punctuation"], settings: { foreground: syntax.special } },
    { scope: ["constant.numeric", "constant.language"], settings: { foreground: syntax.number } },
    { scope: ["entity.name.function", "meta.function-call.generic", "support.function"], settings: { foreground: syntax.func } },
    { scope: ["support.function.builtin", "support.type", "support.type.python"], settings: { foreground: syntax.builtin } },
    { scope: ["entity.name.type", "entity.name.class", "support.class"], settings: { foreground: syntax.type } },
    { scope: ["variable.parameter", "variable.parameter.function"], settings: { foreground: syntax.param } },
    { scope: ["entity.name.function.decorator", "meta.function.decorator"], settings: { foreground: syntax.special } },
    { scope: ["keyword.operator", "punctuation"], settings: { foreground: syntax.punct } },
  ],
};

const highlighter = createHighlighterCoreSync({
  themes: [theme],
  langs: [python, bash, javascript, typescript, json, yaml, toml, ini, powershell],
  engine: createJavaScriptRegexEngine(),
});

const ALIASES: Record<string, string> = {
  py: "python",
  sh: "bash",
  shell: "bash",
  console: "bash",
  js: "javascript",
  jsx: "javascript",
  ts: "typescript",
  tsx: "typescript",
  yml: "yaml",
  ps1: "powershell",
};

export async function highlight(code: string, lang = "python"): Promise<string> {
  "use cache";
  cacheLife("max"); // content only changes with a new deploy
  const resolved = ALIASES[lang] ?? lang;
  const loaded = highlighter.getLoadedLanguages().includes(resolved) ? resolved : "text";
  return highlighter.codeToHtml(code, { lang: loaded, theme: "pyrefresh-plum" });
}
