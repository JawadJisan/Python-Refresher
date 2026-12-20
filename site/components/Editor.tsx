"use client";

import { python } from "@codemirror/lang-python";
import { HighlightStyle, indentUnit, syntaxHighlighting } from "@codemirror/language";
import { Prec } from "@codemirror/state";
import { EditorView, keymap } from "@codemirror/view";
import { tags as t } from "@lezer/highlight";
import CodeMirror from "@uiw/react-codemirror";
import { useEffect, useMemo, useRef } from "react";
import { syntax } from "@/lib/syntax-colors";

const plumTheme = EditorView.theme(
  {
    "&": { color: syntax.text, backgroundColor: "transparent" },
    ".cm-content": { caretColor: "#f2c14e", padding: "12px 0" },
    ".cm-cursor, .cm-dropCursor": { borderLeftColor: "#f2c14e", borderLeftWidth: "2px" },
    "&.cm-focused .cm-selectionBackground, .cm-selectionBackground, ::selection": {
      backgroundColor: "#4a3b55 !important",
    },
    ".cm-gutters": { backgroundColor: "transparent", color: "#6f6378", border: "none" },
    ".cm-activeLine": { backgroundColor: "#ffffff08" },
    ".cm-activeLineGutter": { backgroundColor: "transparent", color: "#cbbfd3" },
    ".cm-matchingBracket": { backgroundColor: "#ffffff1a", outline: "none" },
    ".cm-tooltip": { backgroundColor: "#2d2334", border: "1px solid #3d3146" },
  },
  { dark: true },
);

const plumHighlight = HighlightStyle.define([
  { tag: [t.comment, t.lineComment, t.blockComment], color: syntax.comment, fontStyle: "italic" },
  { tag: [t.keyword, t.controlKeyword, t.definitionKeyword, t.moduleKeyword, t.operatorKeyword, t.self], color: syntax.keyword },
  { tag: [t.string, t.docString], color: syntax.string },
  { tag: [t.special(t.string), t.escape], color: syntax.special },
  { tag: [t.number, t.bool, t.null], color: syntax.number },
  { tag: [t.function(t.variableName), t.function(t.propertyName)], color: syntax.func },
  { tag: [t.definition(t.variableName), t.function(t.definition(t.variableName))], color: syntax.func },
  { tag: [t.className, t.definition(t.className), t.typeName], color: syntax.type },
  { tag: [t.standard(t.variableName)], color: syntax.builtin },
  { tag: [t.meta], color: syntax.special },
  { tag: [t.operator, t.punctuation, t.bracket], color: syntax.punct },
]);

const SUBMIT_EVENT = "pyrefresh-submit";

interface EditorProps {
  value: string;
  onChange?: (value: string) => void;
  readOnly?: boolean;
  /** Ctrl/⌘+Enter handler (e.g. run) */
  onSubmit?: () => void;
  minHeight?: string;
  maxHeight?: string;
  label?: string;
}

export default function Editor({ value, onChange, readOnly, onSubmit, minHeight = "8rem", maxHeight = "32rem", label }: EditorProps) {
  // Ctrl/⌘+Enter dispatches a DOM event; listening here keeps the extensions static,
  // so the editor isn't reconfigured whenever the handler changes.
  const wrapper = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const el = wrapper.current;
    if (!el || !onSubmit) return;
    const handler = () => onSubmit();
    el.addEventListener(SUBMIT_EVENT, handler);
    return () => el.removeEventListener(SUBMIT_EVENT, handler);
  }, [onSubmit]);

  const extensions = useMemo(
    () => [
      python(),
      indentUnit.of("    "),
      syntaxHighlighting(plumHighlight),
      EditorView.lineWrapping,
      EditorView.contentAttributes.of({ "aria-label": label ?? "Python code editor" }),
      // Highest precedence: the default keymap binds Mod-Enter to insertBlankLine
      Prec.highest(
        keymap.of([
          {
            key: "Mod-Enter",
            preventDefault: true,
            run: (view) => {
              view.dom.dispatchEvent(new CustomEvent(SUBMIT_EVENT, { bubbles: true }));
              return true;
            },
          },
        ]),
      ),
    ],
    [label],
  );

  return (
    <div ref={wrapper}>
    <CodeMirror
      value={value}
      onChange={onChange}
      readOnly={readOnly}
      editable={!readOnly}
      theme={plumTheme}
      extensions={extensions}
      minHeight={minHeight}
      maxHeight={maxHeight}
      basicSetup={{
        foldGutter: false,
        highlightActiveLine: !readOnly,
        highlightActiveLineGutter: !readOnly,
        autocompletion: true,
        tabSize: 4,
      }}
    />
    </div>
  );
}
