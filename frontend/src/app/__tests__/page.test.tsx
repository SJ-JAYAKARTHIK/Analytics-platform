import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import HomePage from "@/app/page";

describe("HomePage (Phase 1 Foundation)", () => {
  it("renders the foundation status shell without fake business or pricing links", () => {
    render(<HomePage />);

    expect(
      screen.getByRole("heading", { level: 1, name: /Analytics Platform/i })
    ).toBeInTheDocument();
    expect(screen.getByText(/Phase 1 Foundation/i)).toBeInTheDocument();
    expect(screen.getByText(/Frontend Shell Ready/i)).toBeInTheDocument();
    expect(screen.queryByText(/Pricing/i)).not.toBeInTheDocument();
  });
});
