import { afterEach, describe, expect, it } from "vitest";
import { getPublicConfig } from "@/lib/config";

describe("getPublicConfig", () => {
  const originalEnv = { ...process.env };

  afterEach(() => {
    process.env = { ...originalEnv };
  });

  it("ignores placeholder values and returns safe defaults", () => {
    process.env.NEXT_PUBLIC_APP_NAME = "";
    process.env.NEXT_PUBLIC_SUPABASE_URL = "<your_supabase_project_url>";
    process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY =
      "<your_supabase_publishable_key>";

    const config = getPublicConfig();

    expect(config.appName).toBe("Analytics Platform");
    expect(config.supabaseUrl).toBeNull();
    expect(config.supabasePublishableKey).toBeNull();
  });

  it("parses valid NEXT_PUBLIC_* values and strips trailing slash", () => {
    process.env.NEXT_PUBLIC_APP_NAME = "Analytics Platform Dev";
    process.env.NEXT_PUBLIC_SUPABASE_URL = "https://example.supabase.co/";
    process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY =
      "sb_publishable_example_key";

    const config = getPublicConfig();

    expect(config.appName).toBe("Analytics Platform Dev");
    expect(config.supabaseUrl).toBe("https://example.supabase.co");
    expect(config.supabasePublishableKey).toBe("sb_publishable_example_key");
  });

  it("rejects non-http(s) URLs", () => {
    process.env.NEXT_PUBLIC_SUPABASE_URL = "javascript:alert(1)";

    const config = getPublicConfig();

    expect(config.supabaseUrl).toBeNull();
  });
});
