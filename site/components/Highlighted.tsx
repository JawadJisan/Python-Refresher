import { highlight } from "@/lib/highlight";

/** Server component: syntax-highlighted code in a plum panel. */
export default async function Highlighted({
  code,
  lang = "python",
  className = "code-block not-prose my-5 overflow-hidden rounded-xl border border-code-line bg-code",
}: {
  code: string;
  lang?: string;
  className?: string;
}) {
  const html = await highlight(code, lang);
  return <div className={className} dangerouslySetInnerHTML={{ __html: html }} />;
}
