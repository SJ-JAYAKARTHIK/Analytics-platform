export interface PublicConfig {
  appName: string;
  supabaseUrl: string | null;
  supabasePublishableKey: string | null;
}

function normalizePublicValue(raw: string | undefined): string | null {
  if (!raw) {
    return null;
  }
  const trimmed = raw.trim();
  if (!trimmed || (trimmed.startsWith("<") && trimmed.endsWith(">"))) {
    return null;
  }
  return trimmed;
}

function normalizePublicUrl(raw: string | undefined): string | null {
  const value = normalizePublicValue(raw);
  if (!value) {
    return null;
  }
  try {
    const parsed = new URL(value);
    if (parsed.protocol !== "http:" && parsed.protocol !== "https:") {
      return null;
    }
    return parsed.toString().replace(/\/$/, "");
  } catch {
    return null;
  }
}

/**
 * Loads only browser-safe NEXT_PUBLIC_* environment variables.
 * Server-only secrets (e.g., SUPABASE_SECRET_KEY, DATABASE_URL)
 * must never be referenced in client-accessible modules.
 */
export function getPublicConfig(): PublicConfig {
  return {
    appName:
      normalizePublicValue(process.env.NEXT_PUBLIC_APP_NAME) ??
      "Analytics Platform",
    supabaseUrl: normalizePublicUrl(process.env.NEXT_PUBLIC_SUPABASE_URL),
    supabasePublishableKey: normalizePublicValue(
      process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY
    ),
  };
}
