# Design System

**Project:** Analytics Platform (Working Name — `PENDING`)  
**Status:** `CONFIRMED` (Core Colors, Fonts, Layout Dimensions) / `PROPOSED` (Extended Tokens & Component Variants)  

---

## Simple Explanation

A **design system** is a shared set of visual rules—exact colors, fonts, spacing, button styles, and card shapes—so every screen in our app looks like it was built by one cohesive team. Instead of picking random shades of blue or padding numbers on every page, developers reuse these exact design tokens.

---

## 1. Visual Identity (`CONFIRMED`)

- **Personality:** Modern, professional, clean, calm, data-focused.
- **Theme Strategy (`CONFIRMED`):** **Light** theme is the default; User Settings supports **Light**, **Dark**, and **System** theme preferences. *(Note: Light-theme core tokens are confirmed below; Dark-theme color tokens are documented in Section 2.4 as `PROPOSED — Pending User Approval`.)*
- **Shared Experience:** The Public Website and Authenticated Analytics Application share the same color palette, typography, and component tokens while keeping distinct navigation shells.

---

## 2. Color Palette

### 2.1 Confirmed Core Tokens (`CONFIRMED`)

| Token Name | Hex Value | Usage |
|---|---|---|
| `--color-primary` | `#315CEB` | Primary actions, active navigation accent, links, key highlights |
| `--color-secondary` | `#7057D9` | Secondary accent, future AI/Intelligence highlights, secondary badges |
| `--color-bg` | `#F7F9FC` | Main application canvas background |
| `--color-surface` | `#FFFFFF` | Cards, tables, modals, sidebar, top navigation bar |
| `--color-text-secondary` | `#64748B` | Captions, table column metadata, helper text, subtle icons |
| `--color-success` | `#16865B` | Completed jobs, valid states, positive trends (always paired with icon/text) |
| `--color-warning` | `#D97706` | Missing-value alerts, data quality cautions, processing notices |
| `--color-danger` | `#D14343` | Errors, failed jobs, destructive confirmation actions |

### 2.2 Proposed Extended Neutral & Interactive Tokens (`PROPOSED`)

| Token Name | Hex Value | Usage |
|---|---|---|
| `--color-text-primary` | `#172033` | Primary headings, body text, table cell data (high contrast on `#FFFFFF` & `#F7F9FC`) |
| `--color-text-muted` | `#94A3B8` | Placeholders, disabled labels |
| `--color-border` | `#E2E8F0` | Card borders, dividers, input borders |
| `--color-border-strong` | `#CBD5E1` | Hover borders, table headers |
| `--color-primary-hover` | `#2549C6` | Primary button hover state |
| `--color-primary-soft` | `#EEF2FF` | Active sidebar item fill, selected pill background |
| `--color-success-soft` | `#ECFDF5` | Success banner/badge background |
| `--color-warning-soft` | `#FFFBEB` | Warning banner/badge background |
| `--color-danger-soft` | `#FEF2F2` | Error banner/badge background |

### 2.3 Chart & Data Visualization Palette (`PROPOSED`)

Designed for distinguishable, colorblind-conscious series in Plotly charts:
1. `#315CEB` (Primary Blue)
2. `#7057D9` (Indigo)
3. `#0D9488` (Teal)
4. `#D97706` (Amber)
5. `#DB2777` (Rose)
6. `#4F46E5` (Deep Violet)
7. `#059669` (Emerald)
8. `#64748B` (Neutral Slate for "Other")

### 2.4 Dark Theme Color Tokens (`PROPOSED — Pending User Approval`)

To support **Dark** and **System** themes (`CONFIRMED` User Settings preferences) while keeping **Light** as the default theme, the following dark-mode tokens are **`PROPOSED — Pending User Approval`** (designed to meet WCAG 2.1 AA contrast):

| Role | Token Name | Proposed Hex Value | Usage |
|---|---|---|---|
| **Page Background** | `--color-bg` | `#0B1120` | Main application canvas background in dark mode |
| **Primary Surface** | `--color-surface` | `#111827` | Cards, tables, modals, sidebar, top navigation bar |
| **Secondary Surface** | `--color-surface-secondary` | `#1E293B` | Nested panels, table headers, hover surfaces, secondary containers |
| **Primary Text** | `--color-text-primary` | `#F1F5F9` | Headings, body copy, table cell values |
| **Secondary Text** | `--color-text-secondary` | `#94A3B8` | Captions, metadata, helper text, subtle icons |
| **Muted Text** | `--color-text-muted` | `#7D8FA8` | Placeholders, disabled labels |
| **Border (Default)** | `--color-border` | `#263244` | Card borders, dividers, table cell borders |
| **Border (Strong)** | `--color-border-strong` | `#334155` | Hover borders, emphasized dividers |
| **Input Background** | `--color-input-bg` | `#0F172A` | Text inputs, search fields, select controls |
| **Interactive Primary** | `--color-primary` | `#4F75F5` | Primary buttons, active navigation accent, links |
| **Interactive Primary Hover** | `--color-primary-hover` | `#6688F8` | Primary button hover state |
| **Interactive Primary Soft** | `--color-primary-soft` | `#1E2A4A` | Active sidebar item fill, selected pill background |
| **Interactive Secondary** | `--color-secondary` | `#8B74E8` | Secondary accents, future AI/Intelligence highlights |
| **Focus Indicator** | `--color-focus-ring` | `#60A5FA` | Visible `2px` keyboard focus ring (`2px` offset) |
| **Status — Success** | `--color-success` / `--color-success-soft` | `#34D399` / `#064E3B` | Completed/ready states, valid feedback (paired with icon/text) |
| **Status — Warning** | `--color-warning` / `--color-warning-soft` | `#FBBF24` / `#451A03` | Missing-value alerts, data quality cautions |
| **Status — Danger** | `--color-danger` / `--color-danger-soft` | `#F87171` / `#450A0A` | Errors, failed jobs, destructive confirmation actions |

#### Dark Theme Plotly Chart Palette (`PROPOSED — Pending User Approval`)
For Plotly charts rendered in Dark mode (with `#111827` plot background, `#263244` gridlines, and `#E2E8F0` axis labels):
1. `#60A5FA` (Bright Blue)
2. `#A78BFA` (Violet)
3. `#2DD4BF` (Teal)
4. `#FBBF24` (Amber)
5. `#F472B6` (Rose)
6. `#818CF8` (Indigo)
7. `#34D399` (Emerald)
8. `#94A3B8` (Neutral Slate for `"Other"`)

---

## 3. Typography (`CONFIRMED`)

| Role | Font Family | Weights | Usage |
|---|---|---|---|
| **UI & Headings** | `Inter` (fallback: `system-ui, sans-serif`) | 400, 500, 600, 700 | All navigation, forms, cards, tables, headings |
| **Code & SQL** | `JetBrains Mono` (fallback: `monospace`) | 400, 500 | SQL Lab editor, SQL previews, data type tags, numeric tabular alignment |

### Type Scale (`PROPOSED`)

| Token | Size / Line Height | Weight | Usage |
|---|---|---|---|
| `text-page-title` | `24px / 32px` | `600` | Main workspace page headings |
| `text-section-title` | `18px / 26px` | `600` | Card section headings |
| `text-card-title` | `15px / 22px` | `600` | Individual widget/card headers |
| `text-body` | `14px / 20px` | `400` | Standard paragraphs, table cells, form labels |
| `text-small` | `13px / 18px` | `400` | Helper descriptions, metadata |
| `text-caption` | `12px / 16px` | `500` | Badges, timestamps, column types |
| `text-kpi` | `28px / 34px` | `700` | KPI summary card numbers (`tabular-nums`) |

---

## 4. Layout & Spatial Tokens (`CONFIRMED`)

| Element | Specification | Status |
|---|---|---|
| **Expanded Sidebar Width** | `248px` | `CONFIRMED` |
| **Collapsed Sidebar Width** | `72px` | `CONFIRMED` |
| **Top Navigation Bar Height** | `64px` | `CONFIRMED` |
| **Main Content Padding** | `28px` to `32px` (`p-7` / `p-8` on desktop) | `CONFIRMED` |
| **Card Border Radius** | `10px` to `12px` (`rounded-xl`) | `CONFIRMED` |
| **Button / Input Radius** | `8px` (`rounded-lg`) | `PROPOSED` |
| **Card Border & Shadow** | `1px solid #E2E8F0` + subtle shadow `0 1px 2px rgba(15, 23, 42, 0.04)` | `CONFIRMED` |
| **Icon Library** | `Lucide` (`16px`–`20px` stroke `1.75`) | `PROPOSED` |

---

## 5. Core Reusable Components (`PROPOSED`)

All pages must compose from shared UI primitives rather than custom one-off markup:
- **Buttons:** Primary (`#315CEB`), Secondary (white surface + border), Ghost, Danger (`#D14343`). Minimum `36px`–`40px` touch/click height.
- **Status Badges:** Always display **icon + label + tinted background** (never color alone). Example: `[CheckCircle] Ready`, `[AlertTriangle] 12% Missing`, `[XCircle] Failed`.
- **Data Cards:** White surface (`#FFFFFF`), `10–12px` radius, `1px` subtle border, header slot + action slot + body slot.
- **Data Tables:** Sticky header, clear sort indicators, `tabular-nums` for numbers, monospace column type pills, built-in pagination bar.
- **Empty States:** Centered icon, plain-English explanation, and one clear primary CTA button.
- **Confirmation Modals:** Required for all destructive actions (delete project, delete dataset, delete dashboard) stating exact impact.

---

## 6. Accessibility Requirements (`CONFIRMED`)

- **Contrast:** Minimum `4.5:1` for normal text and `3:1` for large text/UI controls (WCAG 2.1 AA).
- **Focus States:** Visible `2px` focus ring (`#315CEB` with `2px` offset) on every keyboard-focusable element (`focus-visible`).
- **Keyboard Navigation:** Full Tab/Shift+Tab traversal, `Escape` closes modals/drawers, `Enter`/`Space` activates controls.
- **Non-Color Indicators:** Statuses, validation errors, and chart series must use text labels, icons, or patterns alongside color.

---

## Related Documents

- [Information Architecture](./INFORMATION_ARCHITECTURE.md)
- [UI/UX Specifications](./UI_UX_SPECIFICATIONS.md)
- [Responsive Design](./RESPONSIVE_DESIGN.md)
- [Frontend Architecture](../03-architecture/FRONTEND_ARCHITECTURE.md)
