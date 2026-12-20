import Link from "next/link";

export default function NotFound() {
  return (
    <div className="mx-auto max-w-2xl px-4 py-24 text-center">
      <p className="eyebrow">404</p>
      <h1 className="mt-3 font-display text-4xl font-bold">NameError: page is not defined</h1>
      <p className="mt-4 text-muted">That page doesn&apos;t exist (yet). Some modules are still being written.</p>
      <Link href="/learn" className="btn-primary mt-8">
        Back to lessons
      </Link>
    </div>
  );
}
