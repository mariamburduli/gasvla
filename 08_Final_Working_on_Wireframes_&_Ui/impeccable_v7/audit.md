# Impeccable · AUDIT — Gasvla Wireframes v7 (FLAG-ONLY)

**Target:** `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html` — v7, 68 screens, 11 flows (F1–F11), grayscale low-fi.
**Method:** `~/.claude/skills/impeccable/reference/audit.md` (5 dimensions). **Ground:** `PRODUCT.md`, `DESIGN.md`.
**Date:** 2026-06-19 · **Mode:** independent, adversarial, flag-only (no fixes applied).
**Verification:** facts below are grounded in source greps + live DOM measurement (server render); contrast computed numerically; Georgian render measured (glyph width + codepoint test), not eyeballed. Per CLAUDE.md §0.

> **Scope note (carry-forward).** The file's own changelog (lines 109–119) already documents a CARRY-FORWARD list to Phase 2/3 hi-fi/build: *semantic HTML, font-load + Noto-first, focus/ARIA/reduced-motion, real contrast, 44px targets, Lucide SVG, overflow tokens, pluralization, skeleton-shimmer, toast-component.* **Confirmed present and accurate.** Those are NOT treated as new blockers here. This audit separates **(A) confirmed carry-forward** from **(B) genuinely-new / wireframe-tier** issues and flags (B) prominently.

---

## Audit Health Score

| # | Dimension | Score | Key Finding |
|---|-----------|-------|-------------|
| 1 | Accessibility | 2/4 | All controls are `<div>` (0 `<button>/<a>/<input>`) — documented carry-forward; partial ARIA already added (94 `aria-label`, 21 labeled `role=button`) |
| 2 | Performance | 4/4 | 150 KB, single file, 68 frames, no JS, no expensive effects; 388 inline styles is the only minor weight |
| 3 | Responsive Design | 3/4 | Fixed 300×642 frames intentional for a gallery; **2 frames clip content** (`overflow:hidden`) — NEW wireframe-tier |
| 4 | Theming | 3/4 | Grayscale token set + hardcoded hex duplicates (`#1a1a1a`/`#fff` repeat `var(--ink)` etc.) — DEFER to hi-fi; structural only |
| 5 | Anti-Patterns | 4/4 | **Clean.** 0 gradient-text, 0 glassmorphism, 0 AI-cream-bg; all gradients are legit wireframe hatching placeholders |
| **Total** | | **16/20** | **Good** — address the weak dimensions (a11y is carry-forward; fix the 2 new clip issues) |

**Rating band: 16/20 — Good.** For a low-fi wireframe spec sheet this is strong; the deductions are mostly the *deliberately-deferred* build-tier items, not defects.

---

## Anti-Patterns Verdict — PASS

Does this look AI-generated? **No.** Brutally honest read:
- **No AI slop tells.** No gradient text (`-webkit-background-clip:text` count = 0), no glassmorphism/`backdrop-filter` (0), no glowing hero metrics, no cream/lavender AI palette, no generic-SaaS card grid. It reads as an intentional, disciplined grayscale wireframe.
- The 5 `repeating-linear-gradient` instances are **diagonal hatch placeholders** for photos/maps — a standard wireframe convention, not decoration.
- `PRODUCT.md` anti-reference "no clinical/cold dating-app, no aggressive safety-first warnings" is **respected** — SOS/Trust elements are neutral grayscale tiles, not alarm-styled.

---

## Georgian checks (MANDATORY — each reported)

| Check | Result | Evidence |
|---|---|---|
| `text-transform: uppercase` on Georgian | **PASS** | grep for `uppercase`/`capitalize` = **0 hits** in the whole file. The Mtavruli→tofu risk (CLAUDE.md §8, DESIGN.md, PRODUCT.md) is fully avoided. |
| `letter-spacing` touching Georgian | **PASS** | 4 instances (`.5px` ×3, `4px` ×1). All apply to **Latin-only** runs: `.pg`="PAGE", `.md`="MODAL", `.sos`="SOS", `.rate-stars`=★ glyphs. **No Georgian text is letter-spaced.** |
| Font stack covers Georgian | **PASS (with caveat)** | Stack = `-apple-system, "Segoe UI", "Noto Sans Georgian", sans-serif`. Live DOM measure: GEO probe "აღმოაჩინე გასვლა ლაშქრობა" = **205px** (non-zero, variable width ⇒ real glyphs, not `.notdef` boxes). First card title renders Georgian codepoints (U+10D0–10FF) correctly. **Caveat:** Noto-Georgian is 3rd in order — on Linux / non-Apple-non-Windows it falls to generic `sans-serif`. This is exactly the documented *"font-load + Noto-first"* carry-forward; reconfirmed, not new. |
| GEO + EN render without clipping | **PASS for glyphs; see RESP-1 for layout clip** | No glyph clipping/tofu. Two frames clip *vertically* (content taller than the fixed frame) — that is a layout issue (RESP-1 below), independent of Georgian/EN text rendering. `<html lang="ka">` correctly set. |

**Georgian verdict: 4/4 PASS.** No Mtavruli/uppercase hits anywhere — the single highest-risk Georgian failure mode is clean.

---

## Executive Summary

- **Audit Health Score: 16/20 (Good).**
- **Issues by severity:** **P0: 0 · P1: 1 · P2: 4 · P3: 4.** (The lone P1 is documented carry-forward, not a surprise.)
- **NEW (not in carry-forward): 2 issues** — RESP-1 (frame content clipping) and AP-1 (SMS-error dead CTA). Everything else is either carry-forward or defer-to-hi-fi.
- **Top findings:**
  1. **[P2·NEW] Content clips inside fixed frames** — `#home` overflows by 454px, `#a-attendees` by 1652px; `.scroll{overflow:hidden}` silently truncates the bottom (incl. likely CTAs) in the gallery.
  2. **[P2·NEW] SMS-code-error screen has a dead primary CTA** — `#v1-error` shows only a *disabled* "დადასტურება"; resend is passive timer text, not a control. Borderline dead-end (back-arrow exists, so not fully trapped).
  3. **[P1·carry-forward] Zero semantic controls** — 0 `<button>/<a>/<input>/<form>`; all interactivity is `<div>` (+ partial `role=button`/`aria-label`). Already on the Phase-2 list; reconfirmed.

---

## Detailed Findings by Severity

### [P1] No semantic interactive elements (carry-forward — reconfirmed)
- **Location:** entire file — `grep <button>=0, <a>=0, <input>=0, <form>=0`. CSS `.btn`, `.search`, `.field`, `.chip`, `.swt`, `.iconbtn`, `.tabbar div` are all non-semantic `<div>`.
- **Category:** Accessibility · **WCAG:** 4.1.2 Name/Role/Value, 2.1.1 Keyboard.
- **Impact:** Not keyboard-focusable, not announced as controls by screen readers, no native states. For a Trust & Safety product this matters at build time (SOS/verify must be operable).
- **Mitigation already in place:** 94 `aria-label`, 21 `role="button"` (all 21 carry a label — verified 0 unlabeled), `aria-label="დახურვა"` on every modal ✕, back-arrows labeled `aria-label="უკან"`. The `.swt` toggles lack `role="switch"`/`aria-checked` (0 each).
- **Status:** **Carry-forward** (changelog "semantic HTML, focus/ARIA"). Do NOT block v7 on it; convert in hi-fi/build.
- **Suggested command:** `/impeccable harden` (Phase 2, on the hi-fi build).

### [P2·NEW] Frame content clips — `overflow:hidden` + fixed 642px height
- **Location:** `.scroll{flex:1 1 auto;overflow:hidden;…}` (line 29) + `.frame{height:642px}` (line 21). Measured live: `#home` content over by **454px**; `#a-attendees` over by **1652px** (5 member rows + activity header + avstack + sticky CTA exceed one frame).
- **Category:** Responsive / Anti-pattern (silent truncation).
- **Impact:** In the static gallery, the **bottom of these screens is invisible** — for `#home` that hides lower feed cards; for `#a-attendees` it likely hides the primary join CTA. A reviewer reading the spec sheet cannot see what's cut.
- **Why NEW:** the changelog's "overflow tokens" carry-forward refers to *chips/horizontal* overflow inside content, not *whole-frame vertical truncation*. This specific clip is not called out.
- **Recommendation:** For the spec sheet, either (a) let over-tall frames grow (`height:auto` / `min-height` on those frames) so the full screen is documented, or (b) add a visible "scrolls ↓" affordance and ensure the first viewport ends at a sensible fold. Keep `overflow:hidden` only where the design intends a single fixed viewport.
- **Suggested command:** `/impeccable layout`.

### [P2·NEW] SMS-error screen: dead primary action (`#v1-error`)
- **Location:** `#v1-error` (lines 623–638) — sole sticky CTA is `<div class="btn block dis">დადასტურება</div>` (disabled); "ხელახლა გაგზავნა 25 წმ-ში" is static muted text, not a button.
- **Category:** Anti-pattern (near dead-end) · contradicts PRODUCT.md Principle #3 "ჩიხი არ არსებობს".
- **Impact:** A user with a wrong code has **no enabled forward action** on the screen — only the back-arrow escapes. The wrong-code recovery (edit code / resend now) isn't actionable.
- **Note:** Not a *full* dead-end (top-bar ‹ "უკან" works), hence P2 not P1. By contrast `#login-error`, `#v2-error`, `#verify-fail`, `#rejected`, `#cancelled` all correctly offer an enabled action + alternatives — so this one is an inconsistency, not a systemic gap.
- **Recommendation:** Make the OTP fields editable-looking + provide an enabled "ხელახლა გაგზავნა" once the timer elapses (or show it as a tappable control disabled-until-0, consistent with the others).
- **Suggested command:** `/impeccable clarify` (error-state copy + action).

### [P2] `--muted` token is borderline sub-AA even in grayscale
- **Location:** `--muted:#777` (line 8), used for `.muted`, `.meta`, search/field placeholder, tabbar idle.
- **Category:** Accessibility (contrast) · **WCAG:** 1.4.3.
- **Evidence (computed, grayscale lower-bound):** `#777` on `#fff` = **4.48:1** (just under 4.5 body); `#777` on `#f1f2f4` fill2 = **4.0:1**; `#777` on `#e6e6e6` disabled-btn = **3.59:1**. (For reference, `#555`=7.46:1, `#444`=9.74:1, `#333`=12.6:1 all pass comfortably.)
- **Impact:** Meta/placeholder/disabled text sits at or below AA *before* color is even introduced. DESIGN.md's hi-fi `--muted oklch(.53 .010 226)` is in the same risk zone.
- **Status:** "real contrast" is carry-forward, BUT flag specifically: **darken `--muted` one step in hi-fi** rather than assume color fixes it — it won't, chroma is near-zero here.
- **Suggested command:** `/impeccable colorize` (set hi-fi `--muted` to clear ≥4.5:1) — defer to Phase 3.

### [P2] Toggles missing switch semantics
- **Location:** `.swt` (women-only filter, settings) — `role="switch"`=0, `aria-checked`=0. State is conveyed only by class `.off` + position.
- **Category:** Accessibility · **WCAG:** 4.1.2.
- **Impact:** Screen-reader users can't perceive on/off of the women-only filter — an *inclusion* feature per PRODUCT.md, so semantically important.
- **Status:** subset of the ARIA carry-forward; called out because of its Trust/inclusion role.
- **Suggested command:** `/impeccable harden` (Phase 2).

### [P3] Inline-style bloat (388 occurrences)
- **Location:** 388 `style="…"` attributes across 68 frames.
- **Category:** Performance / maintainability.
- **Impact:** Negligible at runtime (file is 150 KB, no JS). It does make per-screen overrides hard to keep consistent and bloats the doc. Acceptable for a wireframe.
- **Suggested command:** `/impeccable optimize` (only if this HTML is ever promoted past wireframe).

### [P3] Hardcoded hex duplicates the token set
- **Location:** `#1a1a1a` ×27, `#fff` ×33, `#555` ×7, `#444` ×7, etc. — literal repeats of `var(--ink)`, `var(--paper)`, `var(--muted)`.
- **Category:** Theming.
- **Impact:** None at wireframe stage (grayscale). Structural note only: when ported to hi-fi these must map to Deep-Teal tokens, not stay literal. **DEFER to hi-fi** per instructions.
- **Suggested command:** `/impeccable colorize` (token mapping in Phase 3).

### [P3] No heading hierarchy inside frames
- **Location:** single `<h1>` (page title); screen titles use `.topbar .t` / `.statehdr` `<div>`s.
- **Category:** Accessibility (document structure).
- **Impact:** Minor for a gallery; in the real app each screen title should be an `<h1>`/`<h2>`. Part of semantic-HTML carry-forward.
- **Suggested command:** `/impeccable harden` (Phase 2).

### [P3] Gallery page itself doesn't reflow (`@media`=0, `.col{width:300px}`)
- **Location:** no media queries; fixed-width columns in flex-wrap `.row`.
- **Category:** Responsive.
- **Impact:** The *spec sheet* is desktop-review-oriented; columns wrap but don't shrink. Intentional and fine — flagged only for completeness. The 300px frames are deliberate phone mockups, NOT a responsive bug.
- **Suggested command:** none (working as intended).

---

## Patterns & Systemic Issues

- **Single systemic gap = semantic HTML / ARIA**, already captured as carry-forward. The author pre-mitigated more than typical (every modal ✕ labeled, every back-arrow labeled, 94 aria-labels) — so it's a *known* gap with partial groundwork, not neglect.
- **Error/empty states are a genuine strength, with one outlier.** 11 error/empty/offline screens exist; 10 follow Principle #3 (enabled action + 2–3 alternatives). Only `#v1-error` (AP-1) breaks the pattern → fix for consistency.
- **`--muted` contrast** is a one-token systemic risk that propagates to ~every meta/placeholder; fix at the token, not per-screen.

## Positive Findings (maintain & replicate)

- **Zero AI-slop tells** — distinctive, disciplined grayscale; anti-references honored.
- **Georgian discipline is excellent** — zero uppercase/Mtavruli anywhere; `lang="ka"`; verified real-glyph render. This is the project's top-risk area and it's clean.
- **68 screens, fully named, 11 coherent flows**, every modal has a labeled close, all nav-gap chains present (report→reason→sent; settings→signout-confirm; verify-fail→help).
- **Lean & fast** — one 150 KB file, no JS, no expensive CSS, no external requests.
- **Partial ARIA already invested** — 94 `aria-label`, all 21 `role="button"` labeled, decorative status ✓ are correctly non-interactive (not mislabeled controls).
- **Accurate self-documentation** — the changelog's claims (every modal ✕, dedup, dead-end fixes, carry-forward list) all verified true.

---

## Recommended Actions (priority order)

1. **[P2·NEW] `/impeccable layout`** — fix frame clipping: let over-tall frames (`#home`, `#a-attendees`, audit any other >642px) document their full content, or add a visible fold/scroll affordance.
2. **[P2·NEW] `/impeccable clarify`** — `#v1-error`: give the wrong-code state an enabled action (editable OTP + active resend), matching the other error screens.
3. **[P1·Phase 2] `/impeccable harden`** — convert `<div>` controls to semantic elements, add focus/keyboard, `role="switch"`+`aria-checked` on toggles, heading hierarchy. (Carry-forward — do at hi-fi/build, not now.)
4. **[P2·Phase 3] `/impeccable colorize`** — when applying Deep Teal: darken `--muted` to a verified ≥4.5:1, map hardcoded hex → tokens.
5. **[final] `/impeccable polish`** — once the above land, re-sweep.

> Run these one at a time or in any order. **For v7 sign-off, only items 1 and 2 are new/wireframe-tier**; 3–4 are the already-planned hi-fi/build carry-forward. Re-run `/impeccable audit` after fixes.

---

### Bottom line
**16/20 Good. No P0. Georgian checks 4/4 PASS (zero uppercase/Mtavruli — verified). Anti-patterns clean. Only 2 genuinely-new issues** (frame clipping P2, SMS-error dead CTA P2); everything else is documented carry-forward or defer-to-hi-fi. v7 is in solid shape for a wireframe and ready to proceed to hi-fi once the two new items are addressed.
