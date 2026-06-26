# Gasvla — Technical AUDIT (Impeccable · isolated/blind run)

> Auditor: independent adversarial **technical** auditor. Scope: code-level quality, not design critique.
> Date: 2026-06-18. Method: `reference/audit.md` across 5 dimensions (Accessibility · Performance · Theming · Responsive · Anti-Patterns).
> Primary evidence (read as source): `05_Wireframes/Wireframes_All_Screens_v2.html` (52 screens, 1047 lines, 118 KB).
> Secondary: `07_UI_Kit/UI_Kit.html` (607 lines, 71 KB — a self-documenting kit page).
> Grayscale caveat honored: real-color contrast, gradients and theme tokens are marked **DEFER TO HI-FI**; grayscale-computable contrast was computed and is reported as fact.
> Grounding: `PRODUCT.md`, `DESIGN.md`. Locked decisions respected — no finding proposes undoing them.

---

## Audit Health Score

| # | Dimension | Score | Key finding |
|---|-----------|-------|-------------|
| 1 | Accessibility | **0/4** | Zero real interactive elements (no `<button>/<a>/<input>/<textarea>/<form>`); no focus states; `#777` body text fails AA |
| 2 | Performance | 3/4 | Lean static doc; only real cost is hand-duplicated screen markup (home feed ×3, member modal ×2, etc.) and 283 inline `style=` |
| 3 | Responsive Design | 2/4 | `viewport` present but every frame/col is a hard `width:300px`; 0 media queries; touch targets all < 44×44 |
| 4 | Theming | 3/4 | Wireframe = hardcoded grayscale hex (expected at lo-fi); UI Kit has a real token layer. Real color → DEFER TO HI-FI |
| 5 | Anti-Patterns | 3/4 | No AI-slop tells (this is honest grayscale, not AI gradient soup). Real anti-patterns: div-as-button everywhere, duplicated affordances, two divider tokens for one role |
| **Total** | | **11/20** | **Acceptable — significant work needed (a11y dimension is the anchor dragging the score down)** |

**Caveat on scoring:** This is a *static wireframe deliverable*, not shipping code. The 0/4 accessibility score reflects that the artifact, taken literally as HTML, is inaccessible — every "button" is a `<div>`, nothing is focusable or operable by keyboard, and there is no real form semantics. As a *wireframe* this may be "acceptable as a proxy", but the audit brief asks me to judge the implementation as implementation, and as implementation it fails WCAG A on the most basic operability criteria. The findings below are written so the team knows exactly what must NOT survive into the Figma→code hi-fi build.

---

## Anti-Patterns Verdict — START HERE

**Pass. This does NOT look AI-generated.** None of the classic AI-slop tells are present:
- No AI color palette (it is deliberately grayscale, brand deferred per DESIGN.md).
- No gradient text, no glassmorphism, no faux-glass blur.
- No hero metric block, no generic 3-card "features" grid, no decorative SaaS illustrations.
- Fonts are intentional (Noto Sans Georgian), not Inter-by-default slop.
- Placeholders are honest (`repeating-linear-gradient` hatch labeled "სურათი"), not fake stock photos.

The aesthetic is intentional and coherent. The anti-patterns that DO exist are **structural/code** anti-patterns (semantics, duplication, token drift), not visual-slop ones — see P1/P2 below.

---

## Executive Summary

- **Audit Health Score: 11/20 (Acceptable — significant work needed).**
- **Issues found:** **P0 × 3 · P1 × 7 · P2 × 8 · P3 × 5 = 23 total.**
- **Top 5 critical:**
  1. **[P0] Zero real interactive elements.** Across 52 screens there are `0` `<button>`, `0` `<a href>`, `0` `<input>`, `0` `<textarea>`, `0` `<form>`. Every CTA is `<div class="btn">`, every field is `<div class="field">`, every OTP box is a `<div>`. Nothing is keyboard-operable or screen-reader-announced as a control. (WCAG 4.1.2, 2.1.1.)
  2. **[P0] Font is never loaded + Georgian fallback is broken in the wireframe.** No `<link>`, `@import`, or `@font-face` anywhere. The wireframe body stack is `-apple-system,"Segoe UI","Noto Sans Georgian",sans-serif` — `Segoe UI` (the Windows default) does **not** cover Georgian, so on Windows the entire Georgian product UI renders from the generic `sans-serif` fallback, not the intended Noto Sans Georgian. The font that "covers Georgian" is third in line behind a font that doesn't.
  3. **[P0] No focus indicator / keyboard path anywhere.** `0` occurrences of `:focus`, `:hover`, `:active`, `outline:`, `tabindex`, `transition`. There is no visible focus state to even spec from. (WCAG 2.4.7, 2.1.1.) DESIGN.md promises `prefers-reduced-motion` alternatives — there is `0` `@media (prefers...)` in either file.
  4. **[P1] `#777` muted text fails WCAG AA for body.** Computed: `#777` on white = **4.48:1** (needs 4.5), on raised `#f1f2f4` = **4.00:1**, on sunken `#e6e6e6` = **3.59:1**. This is the placeholder/meta/hint color used on essentially every screen (distance, price, time, "9 დაინტერესებულია", form hints). Not a hi-fi-only concern — it is a real grayscale failure today.
  5. **[P1] Touch targets are universally < 44×44.** `.ic` back/close = 26×24; `.sos` = 34×24 (emergency control!); `.filt`/`.mloc` = 30×30; `.swt` = 30×17; chat send `.btn.sm` ≈ 28 tall; tabbar dots 18×18. DESIGN.md already flags this but the wireframe still ships sub-spec hit areas with no padded hit-area mechanism.

- **Recommended next steps (detail at end):** `/impeccable harden` (semantics + a11y + focus + font loading), then `/impeccable optimize` (de-duplicate screen markup / collapse inline styles), then `/impeccable typeset` (lock font-loading + Georgian-first stack + the 8px→12px floor the kit already calls out), finishing with `/impeccable polish`.

---

## Georgian-specific checks (mandatory — explicit results)

| Check | Result | Evidence |
|---|---|---|
| **`text-transform: uppercase` / `capitalize` on Georgian** | **PASS** | Exactly one hit in the repo: `07_UI_Kit/UI_Kit.html:242`, and it is **inside a `<code>` snippet** documenting the rule "`text-transform:uppercase` არ გამოიყენო". It is never applied to live UI. `0` real `text-transform` rules in CSS of either file. No Mtavruli/tofu risk from transforms. |
| **Font stack actually covers Georgian glyphs** | **PARTIAL FAIL** | The *intended* font, **Noto Sans Georgian**, does cover Georgian. BUT (a) it is **never loaded** (no `<link>`/`@import`/`@font-face`), so it only works if installed locally; and (b) in `Wireframes_All_Screens_v2.html:10` the stack is `-apple-system,"Segoe UI","Noto Sans Georgian",sans-serif` — `Segoe UI` precedes the Georgian-covering font and does **not** render Georgian, so Windows users get generic `sans-serif`, not Noto. The UI Kit (`:120`) correctly puts `"Noto Sans Georgian"` first. The wireframe does not. → flagged P0 (#2 above). |
| **Georgian + English render without clipping/overflow** | **PASS (with one caveat)** | No `overflow:hidden` clipping risk on text containers beyond intentional `.scroll`/`.chips`/`.ttabs`; line-heights (1.25/1.4/1.45) are set on multi-line text. Caveat: micro type sizes (8px badge/tag, 7.5px tabbar, 9px meta) are below legibility floors for Georgian — flagged P1 below — but this is a legibility, not a clipping/overflow, problem. No evidence of truncation/ellipsis hiding Georgian content. |

---

## Detailed Findings by Severity

### P0 — Blocking

**[P0] No semantic interactive elements (div-as-everything)**
- Location: entire `Wireframes_All_Screens_v2.html`; e.g. `.btn` ×53 (`:205`, `:259`, `:566`, `:648`…), `.field` OTP boxes `:395`, chat input `:769`, segmented controls `:297`/`:718`, toggles `.swt` `:165`/`:515`.
- Category: Accessibility.
- Impact: A screen-reader user perceives no buttons, no form fields, no links; a keyboard user cannot Tab to or activate anything. Total operability failure. The 53 `aria-label`s present sit on non-interactive `<div>`s, so they do not create a control — they label a generic group at best.
- WCAG: 4.1.2 Name/Role/Value (A), 2.1.1 Keyboard (A).
- Recommendation: In the hi-fi/coded build, every CTA → `<button>`; every field → `<input>/<textarea>` with an associated `<label for>`; OTP → `<input inputmode="numeric" autocomplete="one-time-code">`; toggles → `<button role="switch" aria-checked>`; nav rows → `<a>`. The UI Kit already hints this (`autocomplete=one-time-code` at `:379`) — apply it for real.
- Suggested command: `/impeccable harden`.

**[P0] Web font never loaded + Georgian-broken fallback order (wireframe)**
- Location: `Wireframes_All_Screens_v2.html:10` (`font-family:-apple-system,"Segoe UI","Noto Sans Georgian",sans-serif`); no font `<link>`/`@import`/`@font-face` in either file.
- Category: Accessibility / Theming / i18n.
- Impact: On Windows (Segoe UI default, no local Noto Sans Georgian) the Georgian product UI renders from generic `sans-serif`. Inconsistent glyph shapes vs the approved reference; potential weight/metrics drift vs the 400/500/600/700 the design assumes. DESIGN.md names Noto Sans Georgian as the single family — the wireframe doesn't guarantee it.
- WCAG: not a numeric SC, but a 1.4.x rendering/consistency and i18n correctness defect.
- Recommendation: Load the font explicitly (`<link>` to Google Fonts or self-host `@font-face`) and put `"Noto Sans Georgian"` FIRST in the stack everywhere (match UI Kit `:120`). Subset to Georgian+Latin to keep weight down.
- Suggested command: `/impeccable typeset`.

**[P0] No focus state, no keyboard affordance, no reduced-motion (spec gap)**
- Location: both files — `0` of `:focus` / `:hover` / `:active` / `outline:` / `tabindex` / `transition` / `@media (prefers-reduced-motion)`.
- Category: Accessibility.
- Impact: There is no visible focus ring to implement from; sighted keyboard users would be lost. DESIGN.md commits to `prefers-reduced-motion → instant` and to motion that "conveys status" — none of that scaffolding exists yet, so it cannot be verified and will be easy to forget at build time.
- WCAG: 2.4.7 Focus Visible (AA), 2.1.1 (A); 2.3.3/animation-from-interactions for reduced-motion.
- Recommendation: Define a global focus token (the UI Kit *recommends* `outline:2px solid --ink;offset:2px` at `:371` but never applies it). Add `@media (prefers-reduced-motion: reduce)` zeroing transitions. Bake into the component library before screens are coded.
- Suggested command: `/impeccable harden`.

### P1 — Major (fix before release)

**[P1] `#777` muted text fails AA body contrast (computed)**
- Location: `.muted` (`:33`), `.field` placeholder (`:36`), `.ta` (`:37`), `.eorg`/`.going b`-adjacent meta, `.meta` (`:82`) — used on virtually every screen.
- Category: Accessibility (NOT deferred — grayscale-computable).
- Impact/evidence: `#777`→white **4.48:1** (fails 4.5), →`#f1f2f4` **4.00:1**, →`#e6e6e6` **3.59:1**. Carries price/time/distance/"N interested"/form hints — load-bearing info per Design Principle #4 ("information first"). Disabled button text `#777` on `#e6e6e6` = **3.59:1**.
- WCAG: 1.4.3 Contrast (Minimum) (AA).
- Recommendation: Darken muted to ≈`#6b6b6b` or darker (≥4.5 on the lightest surface it appears on). Re-check against raised/sunken, not just white. DESIGN.md's hi-fi `--muted oklch(.53 …)` must be validated the same way.
- Suggested command: `/impeccable harden` (verify in `/impeccable colorize` at hi-fi).

**[P1] Touch targets universally below 44×44**
- Location: `.ic` 26×24 (`:30`), `.sos` 34×24 (`:32`), `.filt` 30×30 (`:51`), `.mloc` 30×30 (`:70`), `.swt` 30×17 (`:48`), `.btn.sm` send (`:35`/`:769`), tabbar dot 18×18 (`:64`), chip ~26 tall (`:54`).
- Category: Accessibility / Responsive.
- Impact: Mis-taps, especially the **SOS** emergency control (34×24) and back/close. DESIGN.md flags this with priority SOS→topbar→tabbar but the artifact ships the small sizes with no padded hit-area.
- WCAG: 2.5.5 Target Size (Enhanced, AAA) / 2.5.8 (Minimum, AA = 24px — SOS at 24 tall is on the edge, others like 18×18 tabbar dot fail even 24px on one axis when label is excluded).
- Recommendation: Keep visual size, expand hit area via padding/`::before` to ≥44×44 (≥24 absolute minimum). Prioritize SOS.
- Suggested command: `/impeccable harden`.

**[P1] One `<h1>` for 52 screens; no heading hierarchy; no landmarks**
- Location: `Wireframes_All_Screens_v2.html` — `<h1>` ×1 (`:93`), `<h2>`–`<h6>` ×0, `<nav>/<main>/<header>/<footer>/<section>/<ul>/<ol>/<li>` ×0. Screen titles (`.topbar .t`, `.statebox .big`) are `<div>`s.
- Category: Accessibility.
- Impact: No document outline; AT users cannot navigate by heading or landmark. Per-screen titles aren't headings.
- WCAG: 1.3.1 Info & Relationships (A), 2.4.6 Headings & Labels (AA).
- Recommendation: In coded screens, each screen title → `<h1>`/`<h2>`; wrap tabbar in `<nav>`, content in `<main>`, lists in `<ul>`.
- Suggested command: `/impeccable harden`.

**[P1] Form fields have no programmatic label association**
- Location: login (`:274`), signup (`:295`–`:300`), create (`:713`–`:718`), verify (`:392`–`:395`). `.label` divs sit visually above `.field` divs but with no `for`/`id`, and fields aren't inputs.
- Category: Accessibility.
- Impact: Labels not announced with their field; required state ("აღწერა სავალდებულოა") conveyed only visually/by border, not via `aria-required`/`aria-invalid`.
- WCAG: 1.3.1, 3.3.2 Labels or Instructions (A), 4.1.2.
- Recommendation: Real `<label for>` + `<input id>`; error text linked via `aria-describedby`; invalid fields `aria-invalid="true"`.
- Suggested command: `/impeccable harden`.

**[P1] Error/disabled state encoded by border + ⚠ glyph only (mono), no programmatic signal**
- Location: error screens `:938`, `:953`, `:992`, `:1010`; disabled CTAs `:941`, `:956`, `:973`, `:1012` (`background:#e6e6e6;color:#777`).
- Category: Accessibility.
- Impact: Error notes use a `⚠` emoji + 1.5px border; disabled buttons are a `<div>` with low-contrast text (3.59:1) and no `disabled`/`aria-disabled`. AT users get no state. (The mono error treatment is fine for color-blindness, but it carries no role/state.)
- WCAG: 1.4.1 Use of Color (A) is satisfied (shape+icon), but 4.1.2 state and 1.4.3 contrast are not.
- Recommendation: `aria-disabled`/`disabled` on buttons; error containers `role="alert"`; raise disabled-text contrast.
- Suggested command: `/impeccable harden`.

**[P1] Sub-legibility type sizes for a Trust-&-Safety product (Georgian)**
- Location: badge/tag 8px (`.badge` `:44`, `.tag` `:88`), tabbar 7.5px (`:63`), meta/`.mt` 9px (`:46`/`:82`), `.muted` 10px.
- Category: Accessibility / i18n.
- Impact: The verification badges ("✓ ტელეფონი", "ახალი წევრი", "0 გამოუცხადებლობა") are the product's core trust signal (Design Principle #2) yet render at 8px — borderline unreadable, worse for Georgian glyph complexity. The UI Kit itself calls this out as "#1 hi-fi rule: 8px → 12px" (`:259`).
- WCAG: not a fixed SC at lo-fi, but a clear usability/legibility defect; relevant to 1.4.4 reflow/scaling at hi-fi.
- Recommendation: Adopt the kit's own floors — badge/tag ≥12px, meta ≥12px, tabbar ≥11px, input ≥16px (iOS no-zoom). DESIGN.md type scale already encodes these; ensure screens use them.
- Suggested command: `/impeccable typeset`.

### P2 — Minor

**[P2] Hand-duplicated full-screen markup (maintainability/perf)**
- Location: home feed appears 3× (`#a-home :120`, `#b-home :335`, `#home-filtered :1030`); activity-detail variants ×4 (A/B group/B open/C); member modal ×2 (`#member :226`, `#c-member :573`); the string "ლაშქრობა მთაწმინდაზე" repeats 20×; tabbar block copy-pasted ~12×.
- Category: Performance / Anti-Pattern.
- Impact: 118 KB doc is mostly duplicated DOM; any copy/spacing fix must be made in many places → drift risk (already visible: line-height 1.45 vs 1.4 between `:197` and `:541` for the same description).
- Recommendation: At build, componentize (one feed-card, one tabbar, one activity-detail with state props). For the static doc it's acceptable, but do not carry copy-paste into code.
- Suggested command: `/impeccable optimize`.

**[P2] 283 inline `style=` attributes**
- Location: throughout `Wireframes_All_Screens_v2.html`.
- Category: Performance / Theming.
- Impact: Layout values (`margin-top:200px`, `height:74px`, `width:232px`, hardcoded `#e6e6e6`/`#1a1a1a`) live inline, bypassing the class system and any token. Hard to theme, hard to keep consistent.
- Recommendation: Promote repeated inline values to utility classes/variants; replace inline hex with tokens.
- Suggested command: `/impeccable optimize`.

**[P2] Divider token drift — two values for one role**
- Location: list-row dividers `#eee` (`.member`/`.req`/`.lrow`) vs section divider `#c4c4c4` (`.divider`). The UI Kit explicitly flags this (`UI_Kit.html:321`).
- Category: Theming / Anti-Pattern.
- Impact: Same visual role, two tokens → inconsistent seams.
- Recommendation: Consolidate to one or formalize as two named tokens with a documented rule.
- Suggested command: `/impeccable document` then `/impeccable polish`.

**[P2] `#c4c4c4` card/border line fails non-text contrast**
- Location: `.ecard`/`.card`/`.note`/`--line2` borders.
- Category: Accessibility (grayscale-computable).
- Impact: `#c4c4c4` on white = **1.74:1** (< 3:1). Card boundaries rely on this hairline; low-vision users may not perceive card separation. (Borders that are purely decorative are exempt, but these are the primary container affordance.)
- WCAG: 1.4.11 Non-text Contrast (AA) — applies if the border is the only thing defining the component boundary.
- Recommendation: At hi-fi, pair border with elevation/fill so separation isn't border-only, or darken to ≥3:1 where the border is the sole boundary cue. DESIGN.md `--line oklch(.908 …)` is similarly light — verify.
- Suggested command: `/impeccable harden`.

**[P2] `#8a8a8a` input border at 3.45:1 — passes non-text by a thin margin, fails if treated as text-adjacent**
- Location: `.field`/`.search`/`.ic` borders (`--line`).
- Category: Accessibility (computable).
- Impact: 3.45:1 vs white — clears the 3:1 non-text bar but leaves little headroom on tinted surfaces; on `#f1f2f4` search background it drops further.
- Recommendation: Re-verify the input-border contrast on every surface it appears on at hi-fi; nudge darker if needed.
- Suggested command: `/impeccable harden`.

**[P2] Icons are text glyphs / emoji, not the speced Lucide SVG**
- Location: `‹` `✕` `↗` `➤` `≡` `⚑` `⊘` `↺` `⚠` `★` `➤` throughout; SOS as text.
- Category: Accessibility / Theming / Anti-Pattern.
- Impact: Emoji/glyph icons render inconsistently across platforms (some are color-emoji, breaking the monochrome system and the "SOS = only red, by shape too" rule), and have no accessible name on their own. DESIGN.md specs Lucide inline SVG with `aria-label`.
- Recommendation: Replace with Lucide inline SVG (`currentColor`, `aria-hidden` on decorative, label on the control). Expected at hi-fi — flagged so it isn't forgotten.
- Suggested command: `/impeccable harden`.

**[P2] `aria-label`s are in Georgian but some controls mix languages / abbreviations**
- Location: e.g. `aria-label="გადაუდებელი დახმარება — SOS"` (good), but visible "Report / დაბლოკვა" mixes English "Report" into Georgian UI (`:242`, `:587`, `:857`). PRODUCT.md keeps some English terms deliberately (Trust & Safety, SOS, Solo, Share my plan) but "Report" is not on that locked list.
- Category: Anti-Pattern / i18n consistency.
- Impact: Inconsistent localization; "Report" is generic jargon, not an established locked term, so per working-style §8 it should be simplified to Georgian.
- Recommendation: Decide "Report" → Georgian (e.g. „გასაჩივრება"/„დაარეპორტე") or formally add to the kept-terms list. (Flagging only; this is a copy decision.)
- Suggested command: `/impeccable clarify`.

**[P2] Title attribute drift / stale changelog labels**
- Location: `<title>` says "Wireframes v4 · მდგომარეობებად" (`:6`) and the cover comment says "v4 · 42 ეკრანი" (`:9` in kit, `:98`/`:177`) while the H1 and CLAUDE.md say **v5 · 52 screens**. The UI Kit pill says "42 ეკრანი".
- Category: Anti-Pattern (documentation integrity).
- Impact: Version/screen-count mismatch across `<title>`, changelog, kit cover, and the live H1 — confuses provenance.
- Recommendation: Sync version + count strings to v5/52.
- Suggested command: `/impeccable document`.

### P3 — Polish

**[P3] `lang="ka"` set on root but bilingual content has no per-element `lang`**
- Location: `:2` both files; English fragments ("Crossroads", "Google", "Apple", "Report", "Share my plan", "SOS") inherit `lang="ka"`.
- Category: Accessibility (i18n) — minor.
- Impact: Screen readers may mispronounce English fragments with a Georgian voice.
- Recommendation: Wrap known English runs in `<span lang="en">` at build.
- Suggested command: `/impeccable harden`.

**[P3] Decorative status-bar dots `● ● ●` and `9:41` are literal text in every frame**
- Location: `.sb` in all 52 frames.
- Category: Performance / Anti-Pattern (minor).
- Impact: Repeated literal chrome; fine for a mock, noise for AT (should be `aria-hidden`).
- Recommendation: Mark device chrome `aria-hidden="true"`.
- Suggested command: `/impeccable polish`.

**[P3] Placeholder hatch uses `repeating-linear-gradient` ×many**
- Location: `.ph` (`:42`), `.map` (`:66`), `.camera` (`:74`).
- Category: Performance (negligible).
- Impact: Many painted gradients; trivial at this scale but multiplied by duplicated screens.
- Recommendation: Fine for wireframe; replace with real imagery at hi-fi (DESIGN.md: Unsplash/pravatar).
- Suggested command: `/impeccable optimize`.

**[P3] No `<meta name="description">` / `<html>` doc has no skip-link**
- Location: `<head>` both files.
- Category: Accessibility (minor, doc-level).
- Recommendation: Add skip-to-content link in the coded app shell.
- Suggested command: `/impeccable harden`.

**[P3] Single inline `<style>` block, no caching boundary**
- Location: `:7–90` wireframe, `:7–170` kit.
- Category: Performance (minor).
- Impact: For a single static file it's optimal; only matters once this becomes a multi-page app (extract shared CSS).
- Recommendation: Extract shared stylesheet at build.
- Suggested command: `/impeccable optimize`.

---

## Patterns & Systemic Issues

1. **"Everything is a `<div>`."** The single biggest systemic gap: 53 fake buttons, 0 real inputs, 0 landmarks, 1 heading. The visual layer is solid; the semantic layer is absent. This is one decision, repeated everywhere — fix it once in the component library and it propagates.
2. **Design intent lives in docs, not in the artifact.** Focus states, reduced-motion, Lucide icons, touch hit-areas, 8px→12px floor, semantic colors — all are *described* (DESIGN.md / UI Kit callouts) but *not present* in the HTML. The risk is that "documented" gets mistaken for "done". Every callout in `UI_Kit.html` (lines 237, 259, 321, 357, 371, 412) is an unimplemented promise.
3. **Grayscale masks real contrast debt.** `#777` (body) and `#c4c4c4` (card border) already fail today; they will be inherited by the OKLCH `--muted`/`--line` tokens unless re-verified per surface at hi-fi. The grayscale palette is not a free pass — three pairs fail right now.
4. **Copy-paste duplication invites drift.** Already-observable inconsistencies (line-height 1.45 vs 1.4 on the same description; v4/v5 and 42/52 version strings) are the early symptoms.

## Positive Findings (maintain & replicate)

- **No AI slop.** Honest grayscale, real font choice, hatched placeholders — exactly the right posture for a low-fi wireframe; do not let hi-fi "prettify" it into gradient/glass soup (anti-references in PRODUCT.md agree).
- **53 `aria-label`s already authored in Georgian** on icon-only affordances — the *intent* and the copy are there; they just need to live on real `<button>`s.
- **Error/empty/loading/cancelled states genuinely exist** (D section: 11 non-happy-path screens) — verification error, SMS-mismatch with timer, processing spinner, empty search, filtered feed, destructive-action confirms (SOS, block). This is well above typical wireframe coverage and directly serves Design Principle #3 ("no dead-ends") — every rejection/cancel screen ends with alternatives + a return button.
- **Real token layer in the UI Kit** (`:12–47`): surfaces/text/border/radius/spacing/border-width are named and aliased to legacy vars — a clean migration path to OKLCH.
- **Color-blind-safe discipline already encoded**: status by shape (outline vs solid) not color alone; SOS by shape+label; women-only by badge — matches WCAG 1.4.1 before color even arrives.
- **`text-transform:uppercase` correctly avoided** on all live Georgian text (the one occurrence is a documentation snippet) — the Mtavruli/tofu trap is respected.

---

## Recommended Actions (priority order)

1. **[P0] `/impeccable harden`** — Convert every control to semantic HTML (`<button>/<a>/<input>/<textarea>/<form>` + `<label for>`), add a visible focus token, ARIA roles/states (`role="switch"`, `aria-disabled`, `role="alert"` on errors), landmarks + heading hierarchy, `prefers-reduced-motion`, ≥44px hit-areas (SOS first), and raise `#777`/`#c4c4c4` to passing contrast.
2. **[P0] `/impeccable typeset`** — Load Noto Sans Georgian for real (`<link>`/`@font-face`, Georgian+Latin subset), put it FIRST in every stack (fix `Wireframes…:10`), and apply the kit's own legibility floors (badge/tag ≥12, meta ≥12, tabbar ≥11, input ≥16).
3. **[P1] `/impeccable optimize`** — De-duplicate the copy-pasted screen markup (feed card, tabbar, activity-detail, member modal) into components; lift the 283 inline styles into classes/tokens; sync the v4/v5 · 42/52 version strings.
4. **[P2] `/impeccable document`** — Consolidate the two divider tokens, record the kept-English-terms decision (incl. "Report"), and reconcile version/count metadata.
5. **[P2] `/impeccable colorize`** (hi-fi only) — Apply Deep Teal tokens, then **re-verify every contrast pair per surface** (this is where the deferred real-color contrast checks get done).
6. **[final] `/impeccable polish`** — Tidy decorative chrome (`aria-hidden` on status bar), micro-spacing, and final pass.

> Re-run `/impeccable audit` after the harden + typeset passes — the Accessibility dimension should jump from 0 to ~3 and the total from 11 to ~16+.

---

### Appendix — computed grayscale contrast (fact, not deferred)

| Pair | Ratio | Body 4.5 | Non-text 3.0 |
|---|---|---|---|
| `#777` muted on white | 4.48:1 | FAIL | pass |
| `#777` on raised `#f1f2f4` | 4.00:1 | FAIL | pass |
| `#777` on sunken `#e6e6e6` | 3.59:1 | FAIL | pass |
| disabled `#777` on `#e6e6e6` | 3.59:1 | FAIL | pass |
| tabbar `#666` on white | 5.74:1 | pass | pass |
| dimlabel `#6b6e72` on white | 5.12:1 | pass | pass |
| `#333` on white | 12.63:1 | pass | pass |
| `#444` label/badge on white | 9.74:1 | pass | pass |
| `#555` icon glyph on white | 7.46:1 | pass | pass |
| input border `#8a8a8a` on white | 3.45:1 | n/a | pass (thin) |
| card border `#c4c4c4` on white | 1.74:1 | n/a | **FAIL** |
| white on `#1a1a1a` (solid btn/SOS) | 17.40:1 | pass | pass |

*Real-color (Deep Teal / semantic) contrast → DEFER TO HI-FI; re-run this table against actual OKLCH renders.*
