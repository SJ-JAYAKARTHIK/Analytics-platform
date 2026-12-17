# Responsive Design Specification

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Multi-Device Usability) / `PROPOSED` (Exact Breakpoints)  

---

## Simple Explanation

Users may open our website on a large office monitor, a 13-inch laptop, a tablet, or a phone. **Responsive design** ensures the sidebar, charts, and data tables adapt smoothly to each screen width instead of overflowing off the screen or squishing buttons together.

---

## 1. Breakpoints (`PROPOSED` — Tailwind CSS Standard)

| Tier | Viewport Width | Target Devices | Layout Behavior |
|---|---|---|---|
| **Mobile** | `< 768px` (`default`, `sm`) | Phones (`375px`–`767px`) | Sidebar becomes slide-out drawer; single-column cards; `16px`–`20px` content padding |
| **Tablet** | `768px`–`1023px` (`md`) | Tablets / small windows | Sidebar defaults to collapsed (`72px`) or overlay drawer; 2-column grids; `24px` padding |
| **Desktop** | `1024px`–`1279px` (`lg`) | Standard laptops | Collapsible sidebar (`248px` / `72px`); 2–3 column grids; `28px` padding |
| **Wide Desktop** | `>= 1280px` (`xl`, `2xl`) | External monitors | Expanded sidebar (`248px`); full split-pane SQL Lab & Viz Studio; `32px` padding |

---

## 2. Navigation & Shell Adaptation

| Viewport | Sidebar (`248px` / `72px`) | Top Bar (`64px`) |
|---|---|---|
| **Desktop (`>= 1024px`)** | Fixed left rail; user toggle between `248px` (labels + icons) and `72px` (icons + tooltips) | Full breadcrumbs, quick actions, user menu |
| **Tablet (`768px–1023px`)** | Defaults to `72px` icon rail; expands as overlay or pushes content on toggle | Compact project selector + icon/text quick CTA |
| **Mobile (`< 768px`)** | Hidden off-canvas; opens as accessible slide-over drawer (`Escape` or backdrop closes) | Hamburger menu button, concise page title, user avatar menu |

---

## 3. Component-Specific Responsive Rules

### 3.1 Data Tables (Datasets, SQL Results, EDA Stats)
- **Horizontal Scroll Container:** Wide tables wrap inside `overflow-x-auto` containers with sticky first/key columns where helpful (`PROPOSED`), never breaking page-level horizontal scroll.
- **Pagination Bar:** Stacks cleanly onto two rows on mobile (`Showing 1–50 of 2,400` above page controls).

### 3.2 Split-Pane Tools (SQL Lab, Data Cleaning, Visualization Studio)
- **Desktop (`>= 1024px`):** Side-by-side layout (e.g., Schema Explorer left, Editor + Results right; Chart Config left, Plotly Canvas right).
- **Tablet & Mobile (`< 1024px`):**
  - Schema explorer collapses into an expandable drawer/accordion above the editor.
  - Chart configuration stacks above the chart canvas (`100%` width).

### 3.3 Plotly Charts & Dashboards
- All Plotly charts use `responsive: true` and `useResizeHandler` so charts resize automatically when the sidebar toggles (`248px ↔ 72px`) or the browser resizes.
- On mobile (`< 768px`), Dashboard multi-column grids automatically stack into a **single-column vertical flow** preserving widget reading order.
- Minimum chart container height: `280px` on mobile, `340px+` on desktop so axes and labels remain legible.

### 3.4 Touch & Pointer Targets
- Minimum interactive target size of `40px × 40px` on mobile/tablet touchscreens for buttons, menu items, and pagination controls.

---

## Related Documents

- [Design System](./DESIGN_SYSTEM.md)
- [Information Architecture](./INFORMATION_ARCHITECTURE.md)
- [Frontend Architecture](../03-architecture/FRONTEND_ARCHITECTURE.md)
