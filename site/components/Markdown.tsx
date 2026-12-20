import type { Element, ElementContent } from "hast";
import type { Link, Paragraph, Root, Text } from "mdast";
import Link_ from "next/link";
import ReactMarkdown, { type Components } from "react-markdown";
import rehypeSlug from "rehype-slug";
import remarkGfm from "remark-gfm";
import { visit } from "unist-util-visit";
import type { Runtime, SourceFile } from "@/lib/types";
import CodeRunner from "./CodeRunner";
import Highlighted from "./Highlighted";
import TryCode from "./TryCode";

/** Turns a paragraph that is only `[▶ label](path)` into <runnable-example src="path">. */
function remarkRunnable() {
  return (tree: Root) => {
    visit(tree, "paragraph", (node: Paragraph) => {
      if (node.children.length !== 1 || node.children[0].type !== "link") return;
      const link = node.children[0] as Link;
      const first = link.children[0] as Text | undefined;
      if (!first || first.type !== "text" || !first.value.trim().startsWith("▶")) return;
      node.data = { hName: "runnable-example", hProperties: { src: link.url } };
      node.children = [];
    });
  };
}

function textOf(node: ElementContent | Element): string {
  if (node.type === "text") return node.value;
  if ("children" in node) return node.children.map((c) => textOf(c as ElementContent)).join("");
  return "";
}

interface MarkdownProps {
  children: string;
  /** Files that ▶ embeds can reference (lesson examples) */
  files?: SourceFile[];
  runtime?: Runtime;
  packages?: string[];
  /** Repo-relative folder of the lesson, used for "run locally" commands and draft keys */
  baseDir?: string;
  /** Python fences get a "Try it" button (off for specs/guides where code is fragmentary) */
  tryable?: boolean;
}

export default function Markdown({ children, files = [], runtime = "browser", packages = [], baseDir = "", tryable = true }: MarkdownProps) {
  const components = {
    "runnable-example": ({ src }: { src: string }) => {
      const file = files.find((f) => f.path === src);
      if (!file) return <p className="text-bad">Missing example: {src}</p>;
      // An example inside its own folder (examples/greeter/main.py) is a multi-file program:
      // bring its sibling files along as tabs so `import greetings` works.
      const folder = file.path.split("/").length > 2 ? file.path.slice(0, file.path.lastIndexOf("/") + 1) : null;
      const group = folder
        ? [file, ...files.filter((f) => f.path.startsWith(folder) && f.path !== file.path)]
        : [file];
      return (
        <CodeRunner
          files={group.map((f) => ({ path: f.path, code: f.code }))}
          entry={file.path}
          runtime={runtime}
          packages={packages}
          localCommand={`uv run ${baseDir}/${file.path}`}
          draftKey={baseDir ? `${baseDir}/${file.path}` : undefined}
        />
      );
    },
    pre: ({ node }: { node?: Element }) => {
      const code = node?.children.find((c): c is Element => c.type === "element" && c.tagName === "code");
      const className = (code?.properties?.className as string[] | undefined) ?? [];
      const lang = className.find((c) => c.startsWith("language-"))?.replace("language-", "") ?? "text";
      const source = (code ? textOf(code) : "").replace(/\n$/, "");
      const block = <Highlighted code={source} lang={lang} />;
      if (tryable && runtime === "browser" && (lang === "python" || lang === "py")) {
        return <TryCode code={source}>{block}</TryCode>;
      }
      return block;
    },
    a: ({ href = "", children: kids }: { href?: string; children?: React.ReactNode }) =>
      href.startsWith("/") ? (
        <Link_ href={href}>{kids}</Link_>
      ) : (
        <a href={href} target={href.startsWith("http") ? "_blank" : undefined} rel="noreferrer">
          {kids}
        </a>
      ),
  } as unknown as Components;

  return (
    <ReactMarkdown remarkPlugins={[remarkGfm, remarkRunnable]} rehypePlugins={[rehypeSlug]} components={components}>
      {children}
    </ReactMarkdown>
  );
}
