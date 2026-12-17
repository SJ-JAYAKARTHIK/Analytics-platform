import { getPublicConfig } from "@/lib/config";

export default function HomePage() {
  const config = getPublicConfig();

  return (
    <div className="min-h-screen bg-[var(--color-bg)]">
      <header className="border-b border-[var(--color-border)] bg-[var(--color-surface)]">
        <div className="mx-auto flex h-16 max-w-5xl items-center justify-between px-4 sm:px-6 lg:px-8">
          <div className="flex items-center gap-3">
            <span
              aria-hidden="true"
              className="inline-flex h-8 w-8 items-center justify-center rounded-lg bg-[var(--color-primary)] text-sm font-semibold text-white"
            >
              AP
            </span>
            <span className="text-base font-semibold tracking-tight text-[var(--color-text-primary)]">
              {config.appName}
            </span>
          </div>
          <span className="inline-flex items-center rounded-md bg-[var(--color-primary-soft)] px-2.5 py-1 font-mono text-xs font-medium text-[var(--color-primary)]">
            Phase 1 Foundation
          </span>
        </div>
      </header>

      <main className="mx-auto max-w-5xl px-4 py-8 sm:px-6 sm:py-12 lg:px-8">
        <section className="rounded-xl border border-[var(--color-border)] bg-[var(--color-surface)] p-6 shadow-xs sm:p-8">
          <div className="flex flex-wrap items-center gap-2">
            <span className="inline-flex items-center rounded-md bg-[var(--color-success-soft)] px-2.5 py-1 text-xs font-medium text-[var(--color-success)]">
              Frontend Shell Ready
            </span>
            <span className="inline-flex items-center rounded-md bg-[var(--color-primary-soft)] px-2.5 py-1 text-xs font-medium text-[var(--color-secondary)]">
              Versions 1–7 Planned
            </span>
          </div>

          <h1 className="mt-4 text-2xl font-semibold tracking-tight text-[var(--color-text-primary)] sm:text-3xl">
            {config.appName}
          </h1>
          <p className="mt-3 max-w-2xl text-sm leading-6 text-[var(--color-text-secondary)] sm:text-base">
            Guided Data Analytics &amp; Intelligence Platform foundation shell.
            Core platform workflow:{" "}
            <span className="font-medium text-[var(--color-text-primary)]">
              Upload → Understand → Clean → Query → Analyze → Visualize → Report
              → Predict
            </span>
            .
          </p>

          <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            <div className="rounded-lg border border-[var(--color-border)] bg-[var(--color-bg)] p-4">
              <p className="text-xs font-medium uppercase tracking-wide text-[var(--color-text-secondary)]">
                Frontend Runtime
              </p>
              <p className="mt-1 font-mono text-sm font-medium text-[var(--color-text-primary)]">
                Next.js App Router + TypeScript
              </p>
            </div>

            <div className="rounded-lg border border-[var(--color-border)] bg-[var(--color-bg)] p-4">
              <p className="text-xs font-medium uppercase tracking-wide text-[var(--color-text-secondary)]">
                Backend API Health
              </p>
              <p className="mt-1 font-mono text-sm font-medium text-[var(--color-text-primary)]">
                GET /health/live &amp; /health/ready
              </p>
            </div>

            <div className="rounded-lg border border-[var(--color-border)] bg-[var(--color-bg)] p-4 sm:col-span-2 lg:col-span-1">
              <p className="text-xs font-medium uppercase tracking-wide text-[var(--color-text-secondary)]">
                Supabase Client Config
              </p>
              <p className="mt-1 font-mono text-sm font-medium text-[var(--color-text-primary)]">
                {config.supabaseUrl ? "Configured (Phase 2)" : "Pending Phase 2"}
              </p>
            </div>
          </div>

          <div className="mt-6 rounded-lg border border-[var(--color-border)] bg-[var(--color-bg)] p-4">
            <h2 className="text-sm font-semibold text-[var(--color-text-primary)]">
              Implementation Status
            </h2>
            <p className="mt-1 text-sm text-[var(--color-text-secondary)]">
              Phase 1 establishes the project skeleton, design tokens, typed
              configuration, and health checks. Authentication, workspaces,
              projects, and dataset workflows will be enabled sequentially in
              subsequent phases.
            </p>
            <div className="mt-4 flex flex-wrap gap-3">
              <a
                href="#foundation-details"
                className="inline-flex min-h-10 items-center justify-center rounded-lg bg-[var(--color-primary)] px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-[var(--color-primary-hover)]"
              >
                Foundation Details
              </a>
            </div>
          </div>
        </section>

        <section
          id="foundation-details"
          className="mt-6 rounded-xl border border-[var(--color-border)] bg-[var(--color-surface)] p-6 shadow-xs"
        >
          <h2 className="text-base font-semibold text-[var(--color-text-primary)]">
            Active Phase 1 Scope
          </h2>
          <ul className="mt-3 list-disc space-y-1.5 pl-5 text-sm text-[var(--color-text-secondary)]">
            <li>
              Next.js App Router (<code className="font-mono">src/</code>),
              strict TypeScript, Tailwind CSS tokens, and ESLint.
            </li>
            <li>
              FastAPI modular monolith skeleton with{" "}
              <code className="font-mono">/health/live</code>,{" "}
              <code className="font-mono">/health/ready</code>, and structured
              JSON error envelopes.
            </li>
            <li>
              Zero premature business pages or unimplemented module navigation.
            </li>
          </ul>
        </section>
      </main>
    </div>
  );
}
