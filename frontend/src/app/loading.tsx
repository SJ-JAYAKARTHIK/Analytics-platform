export default function Loading() {
  return (
    <main
      aria-busy="true"
      aria-label="Loading application"
      className="mx-auto flex min-h-screen w-full max-w-4xl flex-col justify-center px-4 py-12 sm:px-6 lg:px-8"
    >
      <div className="rounded-xl border border-[var(--color-border)] bg-[var(--color-surface)] p-6 shadow-xs sm:p-8">
        <div className="h-5 w-40 animate-pulse rounded bg-[var(--color-border)]" />
        <div className="mt-4 h-8 w-72 max-w-full animate-pulse rounded bg-[var(--color-border)]" />
        <div className="mt-4 h-4 w-full animate-pulse rounded bg-[var(--color-border)]" />
        <div className="mt-2 h-4 w-5/6 animate-pulse rounded bg-[var(--color-border)]" />
      </div>
    </main>
  );
}
