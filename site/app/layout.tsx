import type { Metadata } from "next";
import { Bricolage_Grotesque, DM_Sans, IBM_Plex_Mono } from "next/font/google";
import Link from "next/link";
import { preferenceScript, SearchButton, TextSize, ThemeToggle } from "@/components/HeaderControls";
import SearchPalette from "@/components/SearchPalette";
import "./globals.css";

const dmSans = DM_Sans({ variable: "--font-dm-sans", subsets: ["latin"] });
const bricolage = Bricolage_Grotesque({ variable: "--font-bricolage", subsets: ["latin"] });
const plexMono = IBM_Plex_Mono({ variable: "--font-plex-mono", subsets: ["latin"], weight: ["400", "500", "600"] });

export const metadata: Metadata = {
  metadataBase: new URL(process.env.NEXT_PUBLIC_SITE_URL ?? "https://python-refresher-phi.vercel.app"),
  title: { default: "Python Refresher: see it run", template: "%s · Python Refresher" },
  description:
    "Fast, interactive Python refreshers for JavaScript developers: runnable examples, exercises with tests, quizzes and projects, all in the browser.",
};

const NAV = [
  { href: "/learn", label: "Lessons" },
  { href: "/map", label: "Map" },
  { href: "/projects", label: "Projects" },
  { href: "/pitfalls", label: "Pitfalls" },
  { href: "/playground", label: "Playground" },
];

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html
      lang="en"
      suppressHydrationWarning
      className={`${dmSans.variable} ${bricolage.variable} ${plexMono.variable} h-full antialiased`}
    >
      <head>
        <script dangerouslySetInnerHTML={{ __html: preferenceScript }} />
      </head>
      {/* suppressHydrationWarning: extensions such as Grammarly add attributes to <body> */}
      <body className="flex min-h-full flex-col" suppressHydrationWarning>
        <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-lg focus:bg-surface focus:px-3 focus:py-2">
          Skip to content
        </a>
        <header className="sticky top-0 z-40 border-b border-line bg-bg/85 backdrop-blur-md">
          <div className="mx-auto flex h-16 max-w-[90rem] items-center gap-6 px-4 sm:px-6">
            <Link href="/" className="flex items-center gap-2.5 font-display text-lg font-bold tracking-tight">
              <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-accent font-mono text-sm text-accent-ink">
                &gt;_
              </span>
              <span>
                Python <span className="text-muted">Refresher</span>
              </span>
            </Link>
            <nav className="hidden items-center gap-5 text-[0.95rem] font-medium md:flex">
              {NAV.map((n) => (
                <Link key={n.href} href={n.href} className="text-muted transition hover:text-accent">
                  {n.label}
                </Link>
              ))}
            </nav>
            <div className="ml-auto flex items-center gap-2">
              <SearchButton />
              <TextSize />
              <ThemeToggle />
              <Link href="/progress" className="btn hidden sm:inline-flex">
                Progress
              </Link>
            </div>
          </div>
          <nav className="flex gap-4 overflow-x-auto border-t border-line px-4 py-2 text-sm font-medium md:hidden">
            {NAV.map((n) => (
              <Link key={n.href} href={n.href} className="shrink-0 text-muted">
                {n.label}
              </Link>
            ))}
            <Link href="/progress" className="shrink-0 text-muted">
              Progress
            </Link>
          </nav>
        </header>

        <main id="main" className="flex-1">
          {children}
        </main>

        <footer className="mt-24 border-t border-line">
          <div className="mx-auto flex max-w-[90rem] flex-wrap items-center gap-x-6 gap-y-2 px-4 py-8 text-sm text-muted sm:px-6">
            <span className="font-display font-bold text-ink">&gt;_ Python Refresher</span>
            <span>Python runs in your browser via Pyodide. Nothing is sent to a server.</span>
            <a className="hover:text-ink" href="https://docs.python.org/3/" target="_blank" rel="noreferrer">
              Python docs ↗
            </a>
          </div>
        </footer>
        <SearchPalette />
      </body>
    </html>
  );
}
