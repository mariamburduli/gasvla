# 28-comment decision questionnaire — lead review 2026-06-22

Status key: ✅ done (confirm) · 🔶 partly done · ⬜ pending · 🔒 gate (research+mockup before Figma).
Each row: my recommendation + your decision (filled as we go).

| # | Screen · comment | Status | My recommendation | Decision |
|---|---|---|---|---|
| 1 | **Login-error** — if unknown which field, redden both; password→Helper text; Input needs helper (C1) | ⬜ | Input `Error` state + danger **Helper text** under the field; for ambiguous credentials show a form-level **Feedback(error) banner** | |
| 2 | **Home/TabBar** — "Indicator missing everywhere" (B) | ✅ | Already done — iOS **home-indicator** added to all 69; keep | |
| 3 | **All screens** — remove dropshadow (R1) | ✅ | Already removed; keep | |
| 4 | **Filter** — flat 16px, not grouped (A1) | ✅ | Already done — label→8 / between-groups→24, bound to Space vars; keep | |
| 5 | **Search-overlay** — 8px; same component as type/distance (A2) | ✅ | Spacing grouped; suggestion rows reuse the list-row component (intended); keep | |
| 6 | **Search-overlay** — balance spacings (A3) | ✅ | Done via grouping; keep | |
| 7 | **F1 area** — "balance these spacings" (loose pin) (A4) | 🔶 | Extend the 8-pt consistency pass to **all** F1 screens (per your "consistency everywhere") | |
| 8 | **Search-results** — insert images (E1) | 🔒 | Embed real covers from ui_screens.html (after embed-feasibility test) | |
| 9 | **Search-empty** — your own "what's indicator?" (R2) | ✅ | No action — answered (indicator = home bar) | |
| 10 | **Map-denied** — insert map (readability) (E2) | ⬜ | Upgrade stylized map mock (no real tile in HTML) + verify text readability | |
| 11 | **Activity-anon** — real map; height too short? (E3) | ⬜ | Stylized map + revisit hero/map height | |
| 12 | **Activity-gated** — "4px here" (A5) | ⬜ | Fix micro-gap to 8/12 token | |
| 13 | **Activity-gated** — "16px here" (A6) | ⬜ | Fix to token per the rule | |
| 14 | **Attendees** — rating out of container (G) | ⬜ | Fix overflow (truncate/reserve, like the scard fix) | |
| 15 | **Member** — research a better UI (F1) | 🔒 | **Research online + impeccable HTML mockup → your review → Figma** | |
| 16 | **Member** — rating vs Feedback look alike (C2) | ⬜ | Differentiate: rating = stars/number; feedback = the new banner | |
| 17 | (reply "FB მოგწერე") | — | Not a directive — skip | |
| 18 | **Signup** — 14px gap; is 14 a real token? (A7) | 🔶 | Retire the off-grid **Space 14** → remap to 12/16 (8-pt grid) | |
| 19 | **Signup-success** — make a consistent Feedback component (C3) | 🔶 | Feedback banner built; **apply** it here + everywhere relevant | |
| 20 | **Verify-phone** — research the step indicator (F2) | 🔒 | **Research + mockup → Figma**; drop the redundant dots | |
| 21 | **My-activities-joining** — readability / 320 / a11y (D1) | 🔒 | Rework readability + 320/a11y; treat as a **mockup-first** visual change | |
| 22 | **Day-of** — insert images; +8 = avatar height (E4) | 🔶 | Fix **+8 height** now (concrete); images via the embed gate | |
| 23 | **Rate** — split into steps/sections (F3) | 🔒 | **Multi-step Rate** (you chose steps) — **mockup first** | |
| 24 | **Rate** — balance spacing (A8) | ⬜ | Token spacing on the roster rows | |
| 25 | **Create-error** — textarea Helper text, not a banner (C4) | ⬜ | Textarea `Error` state + Helper text (no banner for a single-field error) | |
| 26 | **Manage** — buttons fail a11y, break at 320 (D2) | ⬜ | Stack the two buttons **vertically** (safest at 320) | |
| 27 | **Notifications** — padding-top too tight to top nav (A9) | ✅ | Already bumped; keep | |
| 28 | **SOS-fail** — why is the icon dimmed? (R3) | ✅ | It's the failed-state styling; keep (or un-dim if you prefer) | |

## DECISIONS (owner, 2026-06-22) — locked
- **Confirmed DONE/keep:** #2 home-indicator · #3 dropshadow · #5/#6 search-overlay spacing · #9 (own Q) · #28 SOS-fail dimmed.
- **Space 14:** KEEP the token; do NOT remap — use 14 where necessary. (Reverses earlier "retire".)
- **Error model (#1,#19,#25,#16):** APPLY — Input/Textarea error+Helper-text; single-field→helper; form-wide/credential + success→Feedback banner; Member rating made visually distinct from feedback.
- **Manage #26:** stack the two buttons VERTICALLY.
- **Images (#8,#10,#11,#22):** test embed feasibility → embed real covers/avatars from ui_screens.html; map = stylized mock; fix Day-of **+8 height** regardless.
- **Concrete gaps/overflow (#12,#13,#24,#14):** fold into the all-screens consistency pass.
- **#4 Filter, #27 Notifications:** re-verify inside the consistency pass (not final).
- **MOCKUP-FIRST (research → impeccable HTML mockup → sign-off → Figma):** #15 Member profile · #20 Verify step-indicator + the whole verification flow · #21 My-activities readability · #23 Rate → multi-step.

## Execution order
1. Image-embed feasibility test (gate).  2. Quick concretes: Manage vertical (#26), Day-of +8 (#22).  3. Error model: Input helper + apply Feedback banner (#1,#19,#25,#16).  4. Consistency pass on all 69 (C-1) incl. #4,#7,#12,#13,#14,#24,#27.  5. Kit organization (C-2).  6. Images (if feasible).  7. Mockup-first set (#15,#20,#21,#23) → sign-off → Figma.

## ✅ DONE this session (concrete batch) — verified by screenshot
- **Foundations:** HomeIndicator comp + on all 69 (#2) · device shadow confirmed removed (#3) · Feedback banner comp built (info/success/warning/error).
- **Spacing:** Filter 8/24 (#4) · all 5 forms 24-between-groups · Search-overlay grouped (#5/#6) · Notifications top-padding (#27).
- **Error model:** Login-error → both fields Error + Feedback(error) banner (#1) · Create-error → Textarea Error + helper text, banner removed (#25) · Signup-success → Feedback(info) banner (#19).
- **Images:** real covers on 18 cover/hero/thumb nodes (#8 search-results etc.) + real avatars on 39 nodes (#22 Day-of, Attendees, Member, etc.) — embedded via upload_assets→imageHash.
- **Bugs:** Manage buttons → vertical stack (#26) · Day-of +8 = avatar height (#22) · Attendees ★rating overflow → sub-line wraps (#14).
- **Kit org (C-2):** Spinner/TopNav2/HomeIndicator/Feedback moved into "UI Kit — Added (2026-06)" frame (850:2051).
- **Space 14:** kept as a token (per owner) — no remap.

## ⏳ Remaining
- **Consistency (C-1):** 8-pt rule applied to label/form screens; ~55 detail/list/state screens are on-grid (16/24) — a full per-screen audit + the Activity-gated micro-gaps (#12/#13) still want a focused pass (or the lead's pixel-precise pointer). Map/readability (#10/#11) pending.
- **MOCKUP-FIRST:** ✅ **#23 Rate → multi-step — mockup approved → BUILT in Figma** (4 frames: organizer/activity/companions/success, kit-component + Space-var + 8-pt, real images; old single Rate removed; new reusable **StepBar** comp 854:2063). ✅ **#20 Verify step-indicator + flow — variant B (slim StepBar, same as Rate) chosen → BUILT**: removed vdots, inserted StepBar (Step1 phone / Step2 selfie / Step3 ID) + step titles on 8 verify screens (phone screen verified; others share the build). ✅ **#21 My-activities** — approved → BUILT: new activity cards (thumbnail + readable title + date + own-line status chip, 320-safe) on joining list + host tab (host statuses closeout/requests/none). ✅ **#15 Member** — v5 (clean statcards, after 4 iterations) approved → BUILT: ★4.8/★4.7 statcards + trust subnote + distinct testimonial reviews (#16 resolved) + badges + privacy + report/block. **ALL 4 mockup-first items DONE.**

## Cross-cutting (your new directives)
- **C-1 Consistency everywhere:** apply the 8-pt gap/grouping rule to **all 69** screens (incl. non-form/detail/list), not just forms.
- **C-2 Kit organization:** move loose kit components (HomeIndicator, Feedback, any others) **into the UI-kit frame**, sectioned.
- **C-3 Big-visual workflow:** for #15, #20, #21, #23 → web research → impeccable mockup (HTML) → your sign-off → Figma.
