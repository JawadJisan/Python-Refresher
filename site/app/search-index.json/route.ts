import { getSearchDocs } from "@/lib/content";

// Prerendered at build time: only synchronous file reads, no request data.
export function GET() {
  return Response.json(getSearchDocs());
}
