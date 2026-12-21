import type { Metadata } from "next";
import ConceptMap from "@/components/map/ConceptMap";
import { getConceptMap } from "@/lib/concepts";
import { highlight } from "@/lib/highlight";

export const metadata: Metadata = {
  title: "Concept map",
  description:
    "Every Python concept in the course as one interactive map: see what to learn first, run examples, and follow a guided path.",
};

export default async function MapPage() {
  const data = getConceptMap();
  // Example code is highlighted at build time, like the lessons' code blocks
  const codeHtml = Object.fromEntries(
    await Promise.all(data.concepts.map(async (c) => [c.id, await highlight(c.code, "python")] as const)),
  );
  return <ConceptMap data={data} codeHtml={codeHtml} />;
}
