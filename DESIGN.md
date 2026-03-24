# Design System Specification: The Legacy Editorial

## 1. Overview & Creative North Star
**Creative North Star: The Digital Heirloom**
This design system rejects the "disposable" feel of modern SaaS. Instead, it draws inspiration from high-end Indian estate law firms and archival document design. The goal is to evoke a sense of permanence, authority, and meticulous care. 

We achieve this through **Editorial Asymmetry**. Rather than a standard centered grid, we utilize wide margins, unexpected typographic scales, and layered parchment surfaces. The UI should feel less like an app and more like a bespoke legal ledger—a "Digital Heirloom" that is as secure as it is sophisticated.

---

## 2. Colors & Surface Architecture
The palette is rooted in traditional prestige: deep forest greens, metallic gold accents, and warm parchment neutrals.

### Color Tokens
*   **Primary (The Authority):** `primary` (#022419) – Used for heavy-weight headings and high-stakes actions.
*   **Secondary (The Notary):** `secondary` (#755b00) – Our "Gold" token. Used for accents, dividers, and validation of legacy.
*   **Background (The Parchment):** `background` (#fef9f1) – A warm, non-white base that reduces eye strain and feels premium.
*   **Tertiary (The Sage):** `tertiary_container` (#003d27) – Used for progress tracking and "safe" states.

### The "No-Line" Rule
To maintain a high-end editorial feel, **prohibit the use of 1px solid borders for sectioning.** Large structural blocks must be defined by shifts in background tone. 
*   Use `surface-container-low` (#f8f3eb) for the main body area.
*   Use `surface-container-high` (#ece8e0) to pull out a sidebar or an informational "affidavit" section.

### Signature Textures
While the user requested flat surfaces, "flat" does not mean "lifeless." Use **Signature Gradients** on primary CTAs: a subtle transition from `primary` (#022419) to `primary_container` (#1a3a2e) at a 145-degree angle. This adds a "silk-press" finish that feels expensive.

---

## 3. Typography
The typographic soul of this system is the contrast between the dignified, high-contrast serif and the hyper-legible, modern sans-serif.

*   **Display & Headlines (Newsreader):** Use `display-lg` and `headline-lg` for section headers. These should be set with tight letter spacing (-0.02em) to mimic traditional typesetting.
*   **Body & UI (Plus Jakarta Sans):** Use `body-md` for all form labels and instructions. This provides a modern, functional counter-balance to the traditional serif.
*   **Trust & Verification (System-Mono):** For blockchain hashes, legal document IDs, or timestamping, use `system-mono`. It conveys "the machine is recording this" without breaking the aesthetic.

---

## 4. Elevation & Depth: Tonal Layering
We do not use standard drop shadows. Depth is achieved through a "Physical Stacking" mental model.

*   **The Layering Principle:** Place a `surface-container-lowest` card on top of a `surface-container-low` background to create a "lifted" effect. The contrast in parchment warmth provides the elevation.
*   **The Ghost Border:** For inputs and cards, use a **0.5px stroke**. This must be mapped to `outline-variant` at 40% opacity. It should feel like a faint pencil line on a legal pad, not a digital box.
*   **Ambient Shadows:** If a floating element (like a modal) is required, use a high-spread, low-opacity shadow: `box-shadow: 0 20px 40px rgba(29, 28, 23, 0.05)`. The shadow color must be a tint of the `on-surface` color (#1d1c17), never pure black.

---

## 5. Components

### Buttons
*   **Primary:** Background `primary`, text `on_primary`, 20px pill radius. Use the signature subtle gradient.
*   **Secondary:** Background `transparent`, 0.5px `outline`, text `primary`.
*   **Tertiary:** No background or border. Text `primary` with a `secondary` (gold) underline of 1px.

### Input Fields
*   **Surface:** `surface_container_lowest` (#ffffff).
*   **Border:** 0.5px `outline_variant`.
*   **Radius:** 8px (sharp enough to feel professional, soft enough to feel modern).
*   **State:** On focus, the border transitions to 1px `primary` with no outer glow.

### The Heirloom Progress Bar
*   **Track:** `surface_container_highest` (#e7e2da).
*   **Indicator:** A gradient from `brand-accent` (#52b788) to `brand-mid` (#2d6a4f).
*   **Style:** 20px pill shape, height 8px.

### Cards & Information Sheets
*   **Rule:** Forbid divider lines within cards.
*   **Separation:** Use `spacing-6` (2rem) of white space or a subtle background shift to `surface_container_low` to separate header from body.
*   **Edge:** 12px border radius.

---

## 6. Do's and Don'ts

### Do
*   **Do** use asymmetrical layouts. Place a headline on the left and the form card offset to the right with a large gutter.
*   **Do** use `secondary` (Gold) for tiny "legalize" text in `label-sm`.
*   **Do** treat white space as a luxury material. Give elements room to breathe.

### Don't
*   **Don't** use 1px high-contrast borders. It makes the UI look like a generic bootstrap template.
*   **Don't** use bright, saturated "app" colors (like "Facebook Blue"). Stick to the earthy, desaturated greens and golds.
*   **Don't** use standard Material Design elevations (DP1, DP2, etc.). Use the Tonal Layering system defined in Section 4.