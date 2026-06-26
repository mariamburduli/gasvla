# Gasvla — Impeccable DETECT Report
**Auditor role:** Independent detector (isolation mode — no Figma review files referenced)
**Date:** 2026-06-18
**Artifacts scanned:**
- PRIMARY: `05_Wireframes/Wireframes_All_Screens_v2.html` (52 screens, 1046 lines)
- SECONDARY: `07_UI_Kit/UI_Kit.html` (606 lines)

---

## A. Raw Detector Output (verbatim JSON)

### A1. Primary — Wireframes_All_Screens_v2.html

```json
[
  {
    "antipattern": "single-font",
    "name": "Single font for everything",
    "description": "Only one font family is used for the entire page. Pair a distinctive display font with a refined body font to create typographic hierarchy.",
    "severity": "warning",
    "file": "05_Wireframes/Wireframes_All_Screens_v2.html",
    "line": 10,
    "snippet": "only font used is noto sans georgian"
  },
  {
    "antipattern": "em-dash-overuse",
    "name": "Em-dash overuse",
    "description": "More than two em-dashes (— or --) in body copy is an AI cadence tell. Use commas, colons, periods, or parentheses instead.",
    "severity": "warning",
    "file": "05_Wireframes/Wireframes_All_Screens_v2.html",
    "line": 0,
    "snippet": "115 em-dashes in body text"
  }
]
```
*Exit code 2 (findings present). Tool ran successfully.*

### A2. Secondary — UI_Kit.html

```json
[
  {
    "antipattern": "em-dash-overuse",
    "name": "Em-dash overuse",
    "description": "More than two em-dashes (— or --) in body copy is an AI cadence tell. Use commas, colons, periods, or parentheses instead.",
    "severity": "warning",
    "file": "07_UI_Kit/UI_Kit.html",
    "line": 0,
    "snippet": "70 em-dashes in body text"
  },
  {
    "antipattern": "numbered-section-markers",
    "name": "Numbered section markers (01 / 02 / 03)",
    "description": "Numbered display markers as section labels (01, 02, 03) are the AI editorial scaffold one tier deeper than tracked eyebrow chips.",
    "severity": "advisory",
    "file": "07_UI_Kit/UI_Kit.html",
    "line": 0,
    "snippet": "Sequence: 08, 10, 11, 12"
  }
]
```
*Exit code 2 (findings present). Tool ran successfully.*

---

## B. Manual Deterministic Checks (supplemental)

The automated detector runs in static-HTML / jsdom mode and focuses on a subset of rules (color contrast, typography, copy patterns). The following checks were applied manually via grep over the full source.

### B1. `text-transform: uppercase` on Georgian

**Result: PASS (no instances)**
Source: `grep -n "text-transform.*uppercase"` — zero matches in both files.
The prohibition is even documented inline in UI_Kit.html line 242: `"ქართულ მთავრულზე text-transform:uppercase არ გამოიყენო (tofu-ს იძლევა)"`.

### B2. Hardcoded hex colors instead of CSS variables

**Wireframes — FINDING (warning, structural)**
The wireframe uses a CSS custom-property system (`--ink`, `--line`, `--line2`, `--fill`, `--fill2`, `--muted`, `--paper`, `--bg`) defined at root (line 8). However, **57 inline style occurrences use raw hex values** that are not always from the root token set. Specific examples found via grep:

- Line 16: `.statesub{color:#555;}` — not a defined token; equivalent to `--muted`-ish but not aliased.
- Line 20: `.cap b{color:#333;}` — hardcoded mid-gray; should reference `--ink` or `--muted`.
- Line 30: `.ic{color:#555;}` — same issue.
- Line 52: `.filt span{background:#777;}` — should use `var(--line)` (which is `#8a8a8a`) or `var(--muted)`.
- Line 59: `.ecard .ewhen{color:#333;}`, `.ecard .going b{color:#333;}` — repeated raw value.
- Line 61: `.star{color:#333;}` — same.
- Line 63: `.tabbar{color:#666;}` — a sixth distinct gray (#666) not in the token set.
- Line 66: `.map{background:#eceef0, #e4e6e9}` — map grid colors not tokenized.
- Many inline `style="color:#333"`, `style="color:#555"` on individual elements (283 total inline style attributes).

**Verdict:** Grayscale wireframe intentionally uses raw grays throughout (this is low-fi stage), but the number of distinct non-tokenized gray values (at least 6: `#1a1a1a`, `#333`, `#444`, `#555`, `#666`, `#777`) exceeds the declared token set. Low severity for a wireframe; real impact in hi-fi.

**UI Kit — NOTE**
UI_Kit.html explicitly documents its 23-grayscale-color palette as a token inventory at lines 14–33. The raw hex values in the component CSS match those tokens by value (e.g. `#1a1a1a` = `--ink`, `#8a8a8a` = `--line`). This is intentional for a low-fi kit: the semantic color slots are marked `TBD · hi-fi`. No separate finding.

### B3. Font stack priority order — Wireframes

**FINDING (warning)**
`body{font-family:-apple-system,"Segoe UI","Noto Sans Georgian",sans-serif;}` (line 10)

`-apple-system` (San Francisco) does NOT cover the Georgian Unicode block (U+10A0–U+10FF). On Apple devices, Georgian characters fall through to Noto Sans Georgian, which is correct in practice. However, `"Segoe UI"` (Windows) also does not cover Georgian, so on Windows the fallback chain silently drops to the OS default before hitting `"Noto Sans Georgian"` — only if Noto is installed locally. Since this is a wireframe preview doc loaded in a browser (not a Figma spec), the risk is that a reviewer on Windows without Noto locally sees system-default Georgian rendering. The DESIGN.md spec (line 48) states: `"Erto ოჯახი: Noto Sans Georgian, fallback system-ui"` — the wireframe's font stack is backwards from the intent (it should be Noto first, then system-ui as fallback).

**Source:** line 10: `body{font-family:-apple-system,"Segoe UI","Noto Sans Georgian",sans-serif;}`
**Expected:** `font-family:"Noto Sans Georgian", system-ui, sans-serif;` (per DESIGN.md §Typography)

### B4. Single-font finding — adjudication

**Detector flagged:** single-font (warning) — only Noto Sans Georgian used.

**Verdict: FALSE POSITIVE for wireframe context, but DEFER TO HI-FI for the underlying principle.**
DESIGN.md §Typography explicitly specifies a single family: `"Erto ოჯახი: Noto Sans Georgian (400/500/600/700), fallback system-ui"`. The product brief calls for simplicity. Pairing a second display font is not part of the design system. This finding should be dismissed on the wireframe and on the hi-fi kit. *Adjudication: not a real issue.*

### B5. Em-dash overuse — adjudication

**Detector flagged:** 115 em-dashes in wireframes body text / 70 in UI Kit.

**Verdict: PARTIAL FALSE POSITIVE — annotation layer, not product copy.**
The em-dashes appear almost entirely in:
1. Page annotation `<div class="cap">` blocks (documentation text describing what each screen does) — not UI copy.
2. The `<title>` and changelog comment block at top of file.
3. The `<div class="statehdr">` section headers (e.g. `"A · არაავტორიზებული — რისი ნახვა..."`) — annotation, not product copy.

The actual product UI copy (button labels, field labels, status messages, notification text) uses the Georgian middle-dot `·` (U+00B7) as a separator and does not overuse em-dashes. Verified on lines 130, 605–607, 821–824.

**Conclusion:** The em-dash count is driven by the annotation layer (wireframe scaffold comments, section headers). This is not a product copy problem. Dismiss for product UI; advisory for documentation cleanup.

**Georgian `·` (middle-dot, U+00B7) note:** The detector did not flag the 133 middle-dot uses in Wireframes or 134 in UI Kit. These are correct — `·` is the intended meta-separator used throughout Georgian UI copy and is not an em-dash.

### B6. Numbered section markers — UI Kit — adjudication

**Detector flagged:** sequence 08, 10, 11, 12 in UI_Kit.html.

**Verdict: FALSE POSITIVE.**
These numbers appear in:
- A component roadmap table (lines 564–574) listing numbered TODOs: `<td>10</td><td>Status badge…</td>` — this is a development checklist row, not a page section label.
- A spacing table row `<td>12</td><td>11,12,13</td>` — pixel values, not section numbers.
- Map component demo with cluster badge `"14"` and `"4"` — these are map pin counts.

None are `01/02/03` section label headers in the editorial "AI scaffold" sense. Dismiss.

### B7. `<div>` and `<span>` used as interactive controls (no `<button>`)

**FINDING (error — accessibility)**
Zero `<button>` elements exist in either artifact (`grep -c '<button'` = 0 in both files). All interactive controls are `<div>` or `<span>` with one of:
- `class="btn"` or `class="btn solid"` — plain div, no role, no tabindex
- `role="button"` without `tabindex="0"` — keyboard-inaccessible

**Count:** 6 elements have `role="button"` (`.filt` ×3, `.sos` ×2, send arrow ×1). None have `tabindex="0"`. All other CTA buttons (24 × `class="btn"`) lack both `role` and `tabindex`.

**Screens with the highest impact:**
- Line 205: `"გაწევრიანების მოთხოვნა"` (Join request CTA) — primary action, div with no role
- Line 276–279: Login/Register/Google/Apple CTAs — divs, no role/tabindex
- Line 884: SOS confirmation `"დარეკე 112-ს..."` — safety-critical action, div with no role
- Lines 858–859: Report / Block actions — divs with `.ic` icons, no role on the row

**Note on `.ic` elements:** `.ic` (26×24px) is used as a back-button (‹), close button (✕), share button (↗), and nav-forward (›). Those with `aria-label` (e.g. `aria-label="უკან"`) have some labeling but still lack `role="button"` and `tabindex`. Five `.ic` elements that serve as list-row chevrons (`›`) on "Who's going" list (lines 215–219) have no `aria-label` and no role — but those rows are the parent click target, so the chevron is decorative there.

**Exception — `.ic` used decoratively:** The `.ic` with `↺` (recent search icon, lines 179–180) appears to be decorative (the adjacent text is the tappable label), no finding needed.

### B8. Touch targets below 44×44px

**FINDING (error — accessibility, PRODUCT.md §Accessibility priority)**
The product spec explicitly states: `"Touch target ≥44px (wireframe-ში icon-button-ები პატარაა → hit-area გასაზრდელი, პრიორ.: SOS → topbar → tabbar)"`.

CSS-defined sizes for interactive elements:

| Element | CSS size | Gap from 44px target |
|---|---|---|
| `.ic` (back/close/share) | 26×24px | -18px width, -20px height |
| `.sos` (SOS button in topbar) | 34×24px | -10px width, -20px height |
| `.filt` (filter button) | 30×30px | -14px width, -14px height |
| `.mloc` (map locate) | 30×30px | -14px width, -14px height |
| `.swt` (toggle switch) | 30×17px | -14px width, -27px height |
| tabbar items (`.tabbar div`) | ~60×36px effective | height borderline |

The SOS button is the most critical: it is a safety feature (emergency call) yet its tap area is 34×24px — well below the 44px minimum. This is a known and acknowledged issue in the product spec itself; the wireframe has not yet applied the hit-area fix.

**Source:** line 32 `.sos{min-width:34px;height:24px;}` / line 30 `.ic{width:26px;height:24px;}`.

### B9. Search field — missing semantic role

**FINDING (warning)**
The search bar is implemented as `<div class="search">` throughout (6 instances, lines 123, 138, 177, 338, 1021, 1033). No `role="searchbox"`, no `role="combobox"`, no `<input type="search">`. This is a wireframe simplification, but worth flagging as a pattern to fix before hi-fi handoff.

Additionally, the filter icon `.filt` on line 1033 (screen `home-filtered`) is missing `role="button"` and `aria-label` — the only instance across the three screens where `.filt` lacks these attributes:
- Line 123: `role="button" aria-label="ფილტრები"` — correct
- Line 138: `role="button" aria-label="ფილტრები"` — correct
- Line 338: `role="button" aria-label="ფილტრები"` — correct
- **Line 1033: no role, no aria-label** — inconsistency

### B10. `<input>` replaced by `<div class="field">` throughout

**FINDING (warning)**
Zero `<input>` elements; 24 `<div class="field">` instances. Zero `<textarea>` elements; 4 `<div class="ta">` instances. This is acceptable for a lo-fi wireframe (no live interaction needed), but all form fields lack `<label>` associations, `type`, `name`, and placeholder semantics. Must be corrected before hi-fi handoff.

### B11. Missing `<main>` landmark / `role="main"`

**FINDING (advisory)**
Neither artifact contains `<main>` or `role="main"`. The wireframe is a static gallery (52 frames side-by-side) rather than a live app page, so this is lower severity. Screen reader users reviewing the wireframe have no landmark to jump to content. Advisory only.

### B12. Tabbar — no `role="tablist"` / `role="tab"` / `role="navigation"`

**FINDING (warning)**
The bottom navigation (`<div class="tabbar">`) uses plain `<div>` children with text labels. No `role="navigation"`, no `role="tablist"`, no `role="tab"` on items. Items have visible text labels (good) but no `aria-selected` or `aria-current` to indicate the active tab to screen readers. The active state is only communicated via `class="on"` (visual only).

### B13. `prefers-reduced-motion` — absent from both files

**FINDING (advisory)**
Neither file contains a `prefers-reduced-motion` media query. PRODUCT.md §Accessibility states: `"prefers-reduced-motion — ყველა მოძრაობას ალტერნატივა (crossfade/instant)"`. The wireframes are static (no animations), so this is advisory for now — but should be added in the hi-fi and component library.

### B14. `lang="ka"` — PASS

Both files have `<html lang="ka">` (line 2 in both). Correct.

### B15. Viewport meta — PASS

Both files have `<meta name="viewport" content="width=device-width, initial-scale=1.0">`. Correct.

### B16. `text-transform: uppercase` — PASS (explicit note)

Zero instances. The UI Kit even documents the prohibition inline. This is the most critical Georgian-specific rule and it is correctly honored.

### B17. Rejection screen has alternatives — PASS (LLM review)

Design principle #3: "no dead ends." Checked:
- Line 598 (cap annotation): `"უარყოფილი → ალტერნატივები"` — confirmed in wireframe logic.
- Lines 627–636 (`id="rejected"`): statebox shows `"სცადე ერთ-ერთი ალტერნატივა ქვემოთ"` and two alternative activity cards below.
- Lines 673–682 (`cap` + cancelled screen): `"ღონისძიების/ჯგუფის გაუქმება ჩიხად არ იქცევა"` — alternatives present.
- Lines 821–822 (notification copy): `"ნახე ალტერნატივები"` link in notifications for rejected and cancelled events.

**Verdict: PASS** — no-dead-end principle is correctly implemented throughout.

### B18. Registration gate timing — PASS (LLM review, Sandro persona)

Locked decision #1: feed opens without registration. Checked:
- State A (`id="home"`, lines 119–132): full feed rendered with no auth gate, no sign-in prompt in view.
- Registration modal (`id="login-sheet"`, line 272–283): only appears as a bottom sheet, triggered by a social action (join request).
- Line 205: `"დაჭერისას გაიხსნება შესვლის ფურცელი"` — join CTA explicitly notes this opens the sign-in sheet as a triggered action, not a gate.

**Verdict: PASS.**

### B19. "Create activity" fields — description mandatory — PASS (LLM review)

Locked decision #9: description is mandatory. Checked `id="create"` (line 709–721):
- Line 713: title field
- Line 714: date field
- Line 715: place field
- **Line 716: `<div class="label">აღწერა</div><div class="ta">…</div>`** — description textarea present.
- Line 717: seats + category
- Line 718: join mode (confirm vs automatic)

**Verdict: PASS.** All 6 mandatory fields from locked decision #9 are present.

### B20. SOS color-blind safety (shape/text redundancy) — PASS (LLM review, grayscale)

In the grayscale wireframe:
- `.sos` button renders as a filled dark pill with white "SOS" text label — text redundancy is present.
- SOS confirmation modal (line 881): circular icon also has "SOS" text label inside.
- This is color-independent identification; shape + text redundancy is sufficient.

**Note:** In hi-fi, SOS will use `--danger oklch(.525 .205 25)` (red). The text label must remain for color-blind safety. Current wireframe correctly implements this via text.

### B21. Women-only filter — shape redundancy — PASS (LLM review, grayscale)

Line 165: women-only toggle uses a text label `"მხოლოდ ქალებისთვის"` + a `.swt` (toggle switch) component — shape (toggle ON/OFF position) provides redundant signaling independent of color. In hi-fi the switch will use `--women oklch(.52 .12 330)` (purple). The current wireframe correctly provides shape + text.

### B22. px-only sizing (no rem) — ADVISORY

All font sizes are in `px` (e.g. `font-size:10px`, `font-size:11px`). No `rem` or `em` units used for typography. DESIGN.md §Typography specifies a `"fixed rem scale"`. The wireframe predates the hi-fi spec and uses absolute px, which doesn't respect user font-size preferences. This is a known lo-fi limitation.

---

## C. Rules Deferred to Hi-Fi (grayscale = cannot fire)

The following rules from the detector's rule set could not be evaluated because the wireframe and UI Kit are intentionally grayscale (23-gray palette, no brand/semantic color). Each is marked DEFER TO HI-FI — they must be re-run against `HiFi_Screens_DeepTeal.html` and the Figma build.

| Rule ID | Rule name | Why deferred |
|---|---|---|
| `low-contrast` | WCAG AA contrast (4.5:1 / 3:1) | All text is `#1a1a1a` on `#fff`/`#eef0f2` — trivially passes in grayscale. Must re-check after brand color (`oklch(.488 .104 211)`) is applied to text/buttons. |
| `gray-on-color` | Gray text on chromatic background | No chromatic backgrounds exist in grayscale. Must check when Deep Teal brand color is applied to button fills and tag chips. |
| `ai-color-palette` | Purple/violet on headings | No color; deferred. |
| `gradient-text` | Background-clip gradient text | No gradients in wireframe. |
| `border-accent-on-rounded` | Colored accent border on rounded cards | Borders are all grayscale; deferred to hi-fi. |
| `side-tab` | Thick side border accent (left/right) | Border widths are 1–1.5px grayscale; deferred. |
| `icon-tile-stacked` | Icon tile above heading (AI layout tell) | Cannot fire without rendered color/image tiles. |
| Brand/palette color rules | Any chromatic brand checks | All deferred; brand = Deep Teal (oklch .488 .104 211); to be validated against `07_UI_Kit/HiFi_Screens_DeepTeal.html`. |
| `prefers-color-scheme` | Dark mode support | Not in scope for grayscale lo-fi stage. |
| Semantic color slots | pending=amber, confirmed=green, rejected=neutral, SOS=red, women=purple, verified=blue | All `TBD · hi-fi` in UI Kit (line 230–233). Must be checked against DESIGN.md semantic table in hi-fi. |

---

## D. False Positives Adjudicated

| Detector finding | Verdict | Evidence |
|---|---|---|
| `single-font` — "Pair a distinctive display font" | **FALSE POSITIVE** | DESIGN.md §Typography explicitly specifies one family: Noto Sans Georgian. Multi-font pairing is not the design intent. |
| `em-dash-overuse` (115 in wireframes) | **PARTIAL FP** | Em-dashes appear almost entirely in annotation `<div class="cap">` and `<div class="statehdr">` scaffold text, not in product UI copy. Product copy uses `·` (U+00B7). |
| `em-dash-overuse` (70 in UI Kit) | **PARTIAL FP** | Same reason — annotation and documentation layer. Product component labels do not use em-dashes. |
| `numbered-section-markers` (08, 10, 11, 12) | **FALSE POSITIVE** | These are table row numbers in a component roadmap checklist and pixel values in a spacing table — not editorial section headers. |
| Georgian `·` middle-dot (not flagged) | **CORRECT** | The 133 middle-dot separators in wireframes are the correct Georgian UI meta-separator. Not an em-dash. Not a finding. |

---

## E. Summary by Severity

### ERROR (must fix before hi-fi handoff)
1. **`<div>` as button — no `<button>` element anywhere** (B7): All 24+ CTA buttons and 6 `role="button"` elements lack proper keyboard semantics (`tabindex="0"` missing from all `role="button"`; all `class="btn"` divs lack `role` entirely). Safety-critical: SOS confirmation button (line 884) is a `<div>` with no role.
2. **Touch targets below 44px** (B8): `.ic` (26×24px), `.sos` (34×24px), `.filt` (30×30px), `.swt` (30×17px) all below spec. SOS is priority 1 per product spec.

### WARNING (fix before hi-fi; carry intent forward)
3. **Font stack order reversed** (B3): `-apple-system,"Segoe UI","Noto Sans Georgian"` — Noto should come first per DESIGN.md. Reviewers on Windows without Noto locally may see incorrect Georgian rendering.
4. **Non-tokenized gray values** (B2): 6 distinct raw grays outside the declared token set; 283 inline style attributes. Increases hi-fi migration risk.
5. **Tabbar: no `role="tablist"`/`role="tab"`/`aria-selected`** (B12): Active tab communicated only by `class="on"`.
6. **Search div missing `role="searchbox"`** (B9): 6 instances; also one `.filt` (line 1033) missing `role="button"` and `aria-label`.
7. **All form fields are `<div class="field">`, not `<input>`** (B10): 24 field divs, 4 textarea divs — no semantic form elements.
8. **px-only font sizes** (B22): Does not respect user browser font preferences; DESIGN.md specifies rem scale.

### ADVISORY (note for hi-fi; low immediate risk)
9. **`prefers-reduced-motion` absent** (B13): Required per PRODUCT.md accessibility spec; no animations in wireframe yet so no immediate harm.
10. **No `<main>` landmark** (B11): Static gallery document; low impact for wireframe review.
11. **Em-dash overuse in annotation layer** (B5): Annotation/documentation text, not product copy. Cosmetic only.

### PASS (verified correct)
- `text-transform: uppercase` absent — correct (Georgian protection)
- `lang="ka"` on `<html>` — correct
- Viewport meta — correct
- Rejection/cancel screens have alternatives — correct (design principle #3)
- Feed opens without registration gate — correct (locked decision #1)
- Create activity includes description field — correct (locked decision #9)
- SOS has text label for color-blind safety — correct
- Women-only filter has shape+text redundancy — correct

---

## F. Top 3 Real Hits (highest signal-to-noise, confirmed findings)

**#1 — ERROR — No `<button>` elements; SOS confirmation is a `<div>`**
Every interactive control in both artifacts is a `<div>` or `<span>`. The highest-risk instance is the SOS emergency confirmation button (line 884: `<div class="btn solid block">დარეკე 112-ს და შეატყობინე ჯგუფს</div>`) — a safety-critical action with no semantic role, no tabindex, not keyboard-accessible. Applies to 24+ CTA buttons across 52 screens.

**#2 — ERROR — Touch targets below 44px; SOS topbar button is 34×24px**
The `.sos` topbar element (lines 659, 763) renders at 34×24px — well below the 44×44px minimum required by PRODUCT.md. The `.ic` back/close/share buttons are 26×24px. The product spec itself acknowledges this as the #1 hit-area priority (`SOS → topbar → tabbar`). The wireframe has not applied the hit-area expansion.

**#3 — WARNING — Font stack puts Noto Sans Georgian third behind `-apple-system` and `"Segoe UI"`**
Line 10: `body{font-family:-apple-system,"Segoe UI","Noto Sans Georgian",sans-serif;}`. DESIGN.md specifies Noto Sans Georgian as the primary family. On Windows without Noto locally installed, Segoe UI resolves first and Georgian characters fall through to OS default (typically not Noto) — breaking the intended typography. The stack should be `"Noto Sans Georgian", system-ui, sans-serif`.

---

*Report generated by independent DETECT auditor. FLAG-ONLY — no artifacts were modified.*
