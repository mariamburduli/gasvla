# Gasvla — Figma Ecosystem · Critical Design Review

> **Reviewer role:** Lead UI/UX Product Designer & Design-Systems Architect (QA-level scrutiny).
> **File:** `Gasvla - Wireframes` · `YD52gh0Ej1Vv3HZGwcbMZH`
> **Date:** 2026-06-23
> **Scope reviewed:** `UI · Screens` (page `239:954`, 72 frames), `UI Kit · Components` (page `200:954`, master `309:1222`), `UI Kit · Foundations` (page `213:954`, frame `241:954`), Variables (Primitive + Semantic + Type + Spacing + Radius + Elevation), and the overall ecosystem.
> **Excluded:** `Wireframes` page (`396:54`), per brief.
> **Method:** every claim is grounded in the live file via Figma MCP (`get_metadata`, `get_variable_defs`, `get_screenshot`) and cross-checked against `DESIGN.md` / build logs. Contrast ratios are **computed on the actual variable hex values**, not estimated. Where I could not see a property directly (e.g. Figma's private "instances of component" count), I say so and give a verification step.

---

## ✅ Remediation status — executed & verified 2026-06-23

> **All five remediation phases were run in the live Figma file** and verified (whole-file `.instances` / `findAll` scans + screenshots). The audit below documents the **original** state; this map shows each finding's resolution. Both HTML sources (`ui_screens.html`, `UI_Kit.html`) were synced to match.

| Area | Finding(s) | Status |
|---|---|---|
| Orphans / clutter | A2a · A2b · A2c | ✅ **Fixed** — deleted 8 dead components + `Badge/Verified`; merged `TopNav2→TopNav`; consolidated kit into one frame; removed stray instance |
| Component adoption | A2d · B1 · B4 | ✅ **Fixed** — `Stepper` adopted for seats; **Share my plan** added to Confirmed; filter live-count restored |
| Gated explanation | B2 | ✅ **Already present** — audit was wrong; a shield note already explained the gate (verified, left as-is) |
| Border contrast | C1 | ✅ **Fixed** — new `Border/Interactive` (Neutral/550 #7f868a, **3.7:1**) on all form-control borders |
| Warning-as-text | C2 | ✅ **N/A** — 0 instances doc-wide (screens already used `Warning/Ink`) |
| Rating stars | C3 | ✅ **Fixed** — empty outline + filled dark-gold edge |
| Touch targets | C4 | ✅ **Fixed** — chips → 44px (toggle/radio compliant via their ≥44px rows; not distorted) |
| Spacing tokens | (new) | ✅ **Fixed** — 1,311 paddings/gaps bound to `Space` tokens (was 0%); `Space 18` gutter added |
| Radius tokens | (new) | ✅ **Fixed** — all non-device radii bound (`full` / scale); 72 phone-frame corners left as device chrome |
| Variables SSOT | A1a | ◐ **Partial** — spacing + radius now tokenized; OKLCH↔hex *color* reconciliation still recommended |
| Foundations doc | A1b | ○ Pending — add the `Surface/Screen` swatch |
| Localization · responsive · prototype · pill components | D1 · D2 · D5 · D7 | ○ Pending (optional, larger scope) |

> `StatusBadge` was **kept** (the canonical status component) rather than force-adopted onto the bespoke `vbadge` / `minibadge` pills — those are a genuinely different pattern.

---

## 0. Executive summary

This is, bluntly, **one of the better-thought-through student/accelerator design systems I have audited** — and that is exactly why it deserves a hard review. The token architecture is professional, the screen set is unusually complete (it ships the empty / loading / offline / error / rejected states most portfolios skip), and the Trust & Safety thinking is real, not decorative.

It is held back by three things, in order of severity:

1. **Accessibility — non-text contrast & touch targets.** Text contrast is strong almost everywhere, but **every border/divider/input outline fails WCAG 1.4.11 (1.3–1.6 : 1 vs the 3 : 1 floor)**, the rating gold fails as a graphic (2.03 : 1), `Warning` fails as text on white (3.17 : 1), and several **interactive chips/toggles are below the 44 px touch minimum**.
2. **Component-library hygiene.** ~**9 of ~50 components are orphans** (defined, never placed), there are **two parallel nav organisms** (`TopNav` deprecated vs `TopNav2` live), the kit is **fragmented across three frames** with a **stray instance at negative coordinates**, and the live nav lives in a date-stamped "Added (2026-06)" appendix while the dead one sits in the official section.
3. **Governance & scope gaps.** Two sources of truth disagree (DESIGN.md OKLCH vs Figma hex), the product is **bilingual but the file is 100 % Georgian**, and everything is a **single 390×844 device** with **no prototype wiring**.

**Scorecard (my ratings):**

| Dimension | Score | One-line |
|---|---|---|
| Variables / token architecture | **8.5 / 10** | Two-tier, aliased, fully tokenized — genuinely strong. |
| Component library | **6.5 / 10** | Good bones, ~18 % dead weight + duplication + clutter. |
| Screen & flow UX | **8.5 / 10** | Exceptional state coverage; a few spec-backed misses. |
| Consistency (screens ↔ kit) | **8 / 10** | 639 instances, token-bound; minor bespoke chrome. |
| Accessibility (WCAG AA) | **6 / 10** | Text great; borders/targets/stars fail. |
| Ecosystem & governance | **6.5 / 10** | SSOT drift, naming, monolingual, static. |
| **Overall** | **~7.3 / 10** | Strong product thinking + a professional token core, dragged down by design-system hygiene and a handful of a11y/scope gaps. |

---

## 1. System Architecture (Foundations & Components)

### 1.1 Variables — **the strongest part of the project** (with refinements)

**What's right (credit where due):**
The file uses a correct **two-tier token model**, verified live:

- **Primitive collection — `Role/Step`** (`get_variable_defs` on `241:954`): full ramps `Primary 50→950`, `Neutral 0→950`, `Positive/Warning/Info/Women/Negative 50→950`, `Rating/500`.
- **Semantic collection — `Role/State`**, aliased to primitives, with a **consistent convention applied to all six color roles**: `Default = 600 · Hover = 700 · Pressed = 800 · Disable = 200 · Soft = 50 · Ink = 700 · On = #fff`.
- **Typography is tokenized** (8 type styles: `Title/Screen`, `Title/Card`, `Label/Section`, `Body/Default`, `Body/Meta`, `Action/Button`, `Badge/Tag`, `Nav/Tabbar`).
- **Elevation/1–3**, **Spacing (`Space N`)**, **Radius (`radius N` + `full`)** all tokenized.
- **Screens consume the tokens** — `get_variable_defs` on Home (`656:1641`) returns `Text/*`, `Surface/*`, `Border/*`, `Primary/*`, `Body/*`, `Space`, `radius`, `Elevation`, `Rating`, `Negative`. So screens genuinely inherit Foundations rather than hardcoding.

This is scalable and serious. Do not let the issues below obscure that the core is right.

**Issues:**

| # | Problem (with evidence) | Recommendation |
|---|---|---|
| **A1a** | **Two sources of truth disagree.** `DESIGN.md` defines every color in **OKLCH** (e.g. danger `oklch(.525 .205 25)`); Figma stores **hex** (`Negative/Default #c62828`). These have drifted — the team's own `Figma_UIKit_GoldStandard_Plan.md` flags drift in `Text/Muted`, `Surface/Page`, `Negative`, `Rating` ("Negative `#c62828`→`#c51224`"). Hand-maintaining two color spaces guarantees divergence. | **Declare Figma Variables the single source of truth.** Regenerate the `DESIGN.md` color table *from* the Figma hex (or auto-export). Delete the parallel OKLCH spec or mark it "derived, do not edit." |
| **A1b** | **Foundations doc is out of sync with the live variables.** `Surface/Screen #f8fbfb` is used on screens (Home `656:1641`) but **is not shown on the Foundations page** (`241:954` shows only Page/Card/Raised/Sunken). | Add `Surface/Screen` to the Foundations swatches. Diff "variables that exist" vs "variables documented" and close the gap. |
| **A1c** | **Aliasing collisions.** `Text/Brand` = `Primary/Ink` = `Primary/Hover` = `#00596a` (= `Primary/700`). Three semantic roles resolve to the same primitive, so you cannot later make hover ≠ ink ≠ link without re-plumbing. | Acceptable today, but document it as intentional, or split `Primary/Hover` off `700` now to keep the option open. |
| **A1d** | **`Warning` ramp steps unevenly.** `Warning/600 #c18434` → `Warning/700 #7a4b21` is a far larger lightness drop than the equivalent step in the other ramps (it skips the expected ~`#9d6a2a`). This makes Warning's Default→Hover visually jarring. | Re-derive `Warning/600–800` for perceptual evenness (match the ΔL cadence of the Primary/Positive ramps). |
| **A1e** | **Baked-fill workaround hides hardcoded values.** Per the build log, instance **root-fill** overrides bound to a variable rendered black in this environment, so the resolved RGB was *baked into the paint* while keeping the binding. Those root fills now carry a literal that will **not follow a token change**. | Audit instance root-fill overrides. Move the fill to a child frame (child fills render bindings correctly) or re-bind; keep a list of any fills that remain baked. |
| **A1f** | **Single mode only (`Mode 1`).** No dark theme. This is a *deliberate* decision (`DESIGN.md`: "one theme"), so not a defect — but note the system is mode-ready and the decision should be recorded in Foundations. | Add a one-line "single mode by decision" note on the Foundations page so it doesn't read as an omission. |

### 1.2 Components — good atomic structure, real clutter

**What's right:** A clean **Atoms → Molecules → Organisms → Icons** taxonomy (`309:1222`), variant-driven (`Style×State`, `Config`, `Size×Ring`, `Variant`), with solid state coverage (Button = 4 styles × 3 states; inputs = 5 states each; Toggle includes an `On-women` state, which is a thoughtful T&S touch). Screens are **~88 % instanced** (639 instances across 72 screens). Visual execution is clean and consistent.

#### 1.2.1 Orphan components (defined, never placed in `UI · Screens`)

**Method & confidence:** I scanned every `<instance>` on page `239:954`. A component with **0 instances** there is either dead or used only *nested inside another component's definition* (which won't show as a screen instance). I mark confidence accordingly. **Verify each in Figma** via right-click → **"Select all instances"** (0 results = safe to delete/merge).

| Component | Direct uses | Verdict | Why / Fix |
|---|---|---|---|
| **`TopNav`** (old, 3 configs) | 0 | **Dead — high confidence** | Fully superseded by `TopNav2` (62 uses). **Delete**, then rename `TopNav2`→`TopNav`. |
| **`BottomSheet`** | 0 | **Dead — high confidence** | `DESIGN.md` mandates "modal = full-page"; the Filter screen (`670:1571`) is full-page. **Delete** or repurpose. |
| **`FooterCTA`** | 0 | **Dead — high confidence** | Footers are built from raw `Button` (87 uses). Either adopt `FooterCTA` everywhere or delete it. |
| **`ListCard`** (pending/confirmed/rejected) | 0 | **Dead — high confidence** | My-activities (`690:1571`) uses bespoke thumbnail rows, not `ListCard`. **Delete** or refactor the bespoke rows to use it. |
| **`StatusBadge`** (pending/confirmed/rejected/closeout) | 0 | **Dead — medium** | Status is shown via `Statebox`/bespoke pills. Reconcile: either route all status pills through `StatusBadge` or remove it. |
| **`SectionHeader`** | 0 | **Dead — medium** | Screens use raw `Label/Section` text. Delete or adopt. |
| **`Stepper`** | 0 | **Dead — high + a UX bug (see A2d)** | The natural home (Create → "seats") uses a plain text input instead. |
| **`StepDots`** | 0 | **Redundant** | Superseded by `StepBar` (11 uses). Keep one step-indicator, delete the other. |
| **`Badge/Verified`** | 0 | **Dead — confirmed** | Build log: "no HTML usage." Screens use `Icon/verified` + text. Delete or adopt. |
| `AvatarStack`, `OptionList` | 0 direct | **Nested-only — verify** | Likely live *inside* `EventCard` / `Input/Select`. Not necessarily dead; confirm before removing. |

➡️ **~9 genuinely dead components out of ~50 = ~18 % dead weight.** For a kit that wants to read as "production," that is the single biggest credibility drag after accessibility.

#### 1.2.2 Other component issues

| # | Problem | Recommendation |
|---|---|---|
| **A2b** | **Versioned / dated naming + inverted hierarchy.** The **live** nav is `TopNav2`; the **live** Spinner/HomeIndicator/Feedback/`TopNav2` all sit in a date-stamped frame **"UI Kit — Added (2026-06)"** (`850:2051`) *outside* Atoms/Molecules/Organisms, while the **deprecated** `TopNav` occupies the official Organisms section. This is backwards and reads as work-in-progress. | Delete old `TopNav`; rename `TopNav2`→`TopNav`. Fold "Added" + the loose `StepBar` into the correct sections. Drop version numbers and dates from component names. |
| **A2c** | **Fragmentation + stray node.** The kit spans **three disconnected frames** (`309:1222`; "Added" at x≈2200; `StepBar` `854:2063` at x≈2220) and there is a **stray `IconButton` instance at x = −168** (`785:3418`) floating left of the kit. | Delete the stray instance. Consolidate into one master frame so the kit is a single, scannable artifact. |
| **A2d** | **`Stepper` not used where it should be.** Create → "ადგილები" (seats) is a **free-text input** (`689:1571`), inviting invalid entries (letters, negatives, 9999). The kit already has a `Stepper`. | Replace the seats field with `Stepper` (min 1, sensible max) or add numeric/range validation. |
| **A2e** | **Bespoke chrome not componentized.** Removable filter chip (`fchip` with ✕), `loadmore`, map pills, alt chip, `lockstrip`, and 3 composite Statebox cards are hand-built (per build log + observed on `665:1838`). The removable filter chip recurs (filtered + empty states) and deserves to be a component. | Componentize the removable filter chip as a `Chip/Filter` variant (`removable=true`). Leave one-offs as-is but document them. |
| **A2f** | **Component descriptions appear empty.** The kit has no visible usage/“do & don’t”/slot documentation (Figma `description` field). | Add a one-line description + when-to-use to each top-level component before handoff. |

---

## 2. UI Screens & UX Flows

### 2.1 Heuristic strengths (credit — these are genuinely above bar)

- **State coverage is exceptional.** Of 72 frames I see explicit **empty** (`665:1838`), **loading** (`665:1964`), **offline** (`665:2047`), **error/validation** (`681:1764`, `690:1812`), **rejected** (`686:1812`), **cancelled** (`687:1691`), **full** (`674:1663`), and **location-denied** (`671:1684`) states. Most products — and nearly all student projects — ship the happy path only. *(Nielsen #1 visibility, #5 error prevention, #9 recover from errors.)*
- **The rejection screen is a model.** `686:1812` uses **neutral** copy ("it's not about you — seats may have filled") + **2–3 real alternative cards** + a way back. No dead end. This directly fulfils persona Tekla's design impact #3 and locked decision #4. *(Nielsen #9.)*
- **Offline state is honest and recoverable.** `665:2047` names the cause ("external sources e.g. TKT.ge sometimes unavailable"), offers **Retry** + **view cached**. *(Nielsen #1, #9.)*
- **Trust & Safety is wired through the flows**, not bolted on: two-sided reputation + no-show count + verification badges on Profile (`694:1571`); "who's going" with verified badges and a **"new member" marker** before requesting (`676:1571`, fulfils locked #5); **SOS** with a **"cancel — false alarm" escape** (`696:1626`); chat shows the **3-day-open** note (`692:1789`, locked #6). *(Nielsen #3 user control, #10.)*
- **Micro-details:** OTP **resend** link + 1-of-3 step bar on verification (`682:1611`); soft-nudge close-out reminder on My-activities (`690:1571`, matches the 2026-06-19 decision).

### 2.2 Flow & heuristic issues

| # | Problem (with evidence) | Recommendation |
|---|---|---|
| **B1** | **"Share my plan" is missing at the moment it matters.** The **Confirmed** screen (`687:1571`) offers only *Open group chat* + *View activity*. But persona Tekla impact #2 and locked #4 say the app should **offer Share-my-plan at the moment of confirmation**. Today it lives only in a separate safety flow (`696:1723`), so the most anxious user (just confirmed, going to meet strangers) is not prompted. | Add a **"Share my plan"** affordance to **Confirmed** and **Day-of** (`687:1618`). This is spec-backed and high-value. |
| **B2** | **The "gated" state under-explains the gate.** `673:1765` signals locking only through the CTA label ("Pass verification"). There is no lock icon or one-line *why*. The anon / verified / gated variants differ subtly and a first-timer may not understand the wall. | Add a small lock glyph + one line ("This group requires verification") above the CTA. *(Nielsen #1, #10.)* |
| **B3** | **Create form — weak error prevention.** No required-field markers (description is *mandatory* per locked #9 but unmarked); seats is free-text (B = A2d); date/place are plain inputs with no picker affordance. A `Create error` screen exists (good) but inline prevention beats post-hoc errors. | Mark required fields, use date/time & location pickers, validate inline. *(Nielsen #5.)* |
| **B4** | **Filter CTA lost its live count.** The kit `BottomSheet` reads **"აჩვენე 24 შედეგი"** (show 24 results); the live full-page Filter (`670:1571`) reads **"აჩვენე შედეგები"** (no count). The count is better feedback and was already designed. | Restore the live result count on the filter CTA. *(Nielsen #1.)* |
| **B5** | **Rate-host default is ambiguous.** On `689:1651` the came/no-show toggles — what is the state **before** the organizer acts? If default = "came", a forgotten attendee is silently marked present; if "no-show", a silent false no-show that lands on a profile. | Default to an explicit unset (organizer must choose), or keep "came" as default and rely on the (good) amber warning for no-show. Make the default explicit in the spec. *(Nielsen #5.)* |
| **B6** | **No prototype / interaction layer (verify).** The 72 frames are static and named by flow, but there appear to be no wired transitions. For a flow-driven UX deliverable this leaves the journeys unproven. | Wire at least the spine flow (discover → detail → join → confirm → rate) so reviewers can walk it. |
| **B7** | **Minor polish:** a notification dot on the tab bar where the source had none; "ჩემი" tab uses `Icon/calendar` vs `cal-check` elsewhere (both self-flagged in build log). | Reconcile during the cleanup pass. |

### 2.3 Consistency (screens ↔ kit)

Strong: screens are heavily instanced and token-bound (verified §1.1). The main consistency *fault lines* are the **kit-vs-reality divergences** already listed — the kit advertises a `BottomSheet` modal pattern the screens don't use, a `ListCard`/`StatusBadge`/`Stepper` the screens replace with bespoke equivalents, and an `Icon/calendar` vs `cal-check` slip. **Every consistency issue here traces back to the orphan/duplication problem in §1.2** — fix the kit and the screens fall in line.

---

## 3. Accessibility (WCAG 2.x AA) & Best Practices

> All ratios below are **computed on the live variable hex** (sRGB relative luminance, WCAG formula). AA thresholds: **4.5 : 1** normal text, **3 : 1** large text / UI components & graphics.

### 3.1 Text contrast — strong (credit)

| Pair | Ratio | AA |
|---|---|---|
| `Text/Primary #161d21` → Card | **17.05** | ✅ |
| `Text/Secondary #3f464a` → Card | **9.61** | ✅ |
| `Text/Muted #666d70` → Card | **5.27** | ✅ |
| `Text/Brand #00596a` → Card (links) | **7.96** | ✅ |
| `#fff` → `Primary/Default #006e81` (primary btn) | **5.92** | ✅ |
| `#fff` → `Negative #c62828` (SOS btn) | **5.62** | ✅ |
| `Warning/Ink` → `Warning/Soft` (pending badge) | **6.41** | ✅ |
| `Positive/Ink` → `Positive/Soft` (confirmed) | **8.03** | ✅ |
| `Women/Ink` → `Women/Soft` | **7.30** | ✅ |
| `Info/Default` → `Info/Soft` | **4.73** | ✅ |

Status is also encoded by **icon + shape + color** (color-blind safe, per `DESIGN.md`). Good.

### 3.2 Failures (must fix)

| # | Failure (measured) | Fix |
|---|---|---|
| **C1 — systemic** | **Non-text contrast (1.4.11) FAILS on borders.** `Border/Default #dde1e3` = **1.32 : 1**; `Border/Strong #c9ced0` = **1.59 : 1** vs the **3 : 1** floor. Every **input outline, card edge, and divider** that *relies on the border to define a control* is non-compliant. | Introduce a **`Border/Interactive` token ≥ 3 : 1** (≈ `#767d80` or darker) for input/control boundaries and focus targets. Keep the light hairline (`#dde1e3`) only for **purely decorative** dividers, which are exempt. |
| **C2** | **`Warning/Default #c18434` as text on white = 3.17 : 1** — fails 4.5 for text (passes 3 : 1 only as a ≥24 px icon). | Never use `Warning/Default` as small text/glyph on light bg — use **`Warning/Ink #7a4b21`** (6.4 : 1). The badge usage is already correct; guard the inline-text usage. |
| **C3** | **`Rating/Default #e3ad4b` on white = 2.03 : 1** (1.4.11 graphic) and filled-vs-empty reads as color/opacity. | Make filled/empty a **shape** difference (solid vs outline star), add a subtle outline/darken the gold, and keep pairing with a numeric value (already done on cards). |
| **C4** | **Touch targets below minimum.** `Chip/Filter` 76×**34**, `Chip/Category` 126×**36**, `Toggle` 48×**28**, `Radio` **22×22** — all under **44×44 pt (iOS) / 48 dp (Android)** (WCAG 2.5.5 / platform HIG). `Button` (52) and `IconButton` (48) are fine. | Raise chip height to ≥ 44 (or add an invisible 44 px hit area); enlarge radio/toggle hit targets to 44. |
| **C5 — watch** | **Zero-margin passes.** `Text/Muted` → `Surface/Sunken` = **exactly 4.50**; → Page 4.94; `Info/Default`→`Info/Soft` 4.73. Any future bg darkening or muted lightening breaks AA. | Nudge `Text/Muted` one step darker (≈ `Neutral/650`) to buy margin, especially on `Sunken`/`Raised`. |
| **C6** | **Disabled tokens.** `Primary/Disable #b0e0e8` + white text ≈ 1.3 : 1. Disabled is WCAG-exempt, but white-on-light-teal would be invisible. | Keep disabled buttons neutral-gray (as the kit shows); never place `On`/white text on `*/Disable` fills. |
| **C7** | **Focus beyond inputs.** Input focus ring `Border/Focus #008597` = 4.37 : 1 (good), but no focus state is defined for chips/buttons/cards. | If this ever runs on web, define a visible focus ring for **all** interactive elements. |

---

## 4. Auditor's Addendum — what the brief didn't ask but a complete audit must cover

These are the dimensions I would be negligent to omit. Several are **higher-impact than cosmetic UI fixes**.

| # | Gap | Why it matters | Recommendation |
|---|---|---|---|
| **D1 — Localization (top addition)** | The product is **bilingual** (Georgian default + English secondary, locked #11), but the Figma is **100 % Georgian** — zero English screen or component variants. | Georgian and English text lengths differ substantially; buttons, chips, nav titles, and KV strips are **untested for the second language**. A bilingual product whose design file only proves one language is shipping unvalidated layouts. | Build an **English variant of ~5 representative screens** (feed, detail, create, profile, a long-button case) to validate reflow. Use component **text properties** sized for the longer string. |
| **D2 — Responsive & dynamic type** | Every frame is **390×844 only**. No small (SE 375×667), no large (Pro Max 430×932), no Android, **no large-text / Dynamic Type** test. | Georgian + accessibility text scaling can overflow KV strips, chips, and nav titles — and you can't see it at one fixed size. | Spot-check 3 screens at **375** and **430** width and at **120 % / 200 %** text scale; fix the overflows before handoff. |
| **D3 — Governance / SSOT** | DESIGN.md (OKLCH) and Figma (hex) are **two authorities that disagree** (see A1a). | Drift is already documented by the team's own plan; it will worsen each edit. | One source of truth = Figma Variables; everything else *derived*. Write the sync rule into `CLAUDE.md`. |
| **D4 — Naming & taxonomy** | Versioned/dated names (`TopNav2`, "Added (2026-06)"), mixed casing (`status-bar`, `HomeIndicator`, `Icon/*`, `Badge/Women`). | A library is judged on whether a stranger can find and trust a component by name. | Adopt one convention (PascalCase, `Category/Component/Variant`), de-version, and de-date before submission. |
| **D5 — Prototype / flow wiring** | Static frames only (see B6). | This is a *UX* deliverable; the journeys are the point. | Wire the spine flow + the rejection→alternative recovery, which is your best story. |
| **D6 — Kit documentation** | Empty component descriptions; Foundations missing `Surface/Screen`; no do/don't. | Handoff and grading both reward self-documenting kits. | Add descriptions, fix the Foundations gap, add 1–2 usage notes per organism. |
| **D7 — Reusable empty/state template** | Screens have excellent empty/error states, but the **kit** only ships `Skeleton` + `Spinner` + `Feedback`. | The pattern is your strength; make it inheritable so new screens don't reinvent it. | Add an **`EmptyState` molecule** (icon + title + body + up-to-3 actions) — you already use this exact shape on `665:1838` / `665:2047` / `686:1812`. |

---

## 5. Prioritized fix list (do these in order)

**P0 — accessibility & correctness (ship-blockers):**
1. New `Border/Interactive` token ≥ 3 : 1; apply to all input/control outlines (C1).
2. Raise chip/toggle/radio touch targets to 44 px (C4).
3. Swap inline `Warning/Default` text → `Warning/Ink` (C2); fix star filled/empty as shape (C3).
4. Add **"Share my plan"** to Confirmed + Day-of (B1).

**P1 — library hygiene (credibility):**
5. Delete the ~9 orphans after "Select all instances" confirmation; delete old `TopNav`, rename `TopNav2`→`TopNav` (1.2.1, A2b).
6. Consolidate the 3 kit frames into one; delete the stray `IconButton` at x = −168 (A2c).
7. Use `Stepper` for Create → seats (A2d / B3).

**P2 — governance & scope:**
8. Make Figma Variables the SSOT; regenerate DESIGN.md from it (A1a / D3).
9. Add an English variant of 5 screens; spot-check 375/430 width + 200 % text (D1 / D2).
10. Fix Foundations doc (`Surface/Screen`), even out the Warning ramp, add component descriptions (A1b, A1d, D6).

**P3 — polish:** filter live-count (B4), gated lock+reason (B2), rate-host default (B5), prototype wiring (D5), `EmptyState` component (D7).

---

### Appendix — evidence map (node IDs cited)

- Pages: Wireframes `396:54` (excluded) · UI Kit · Components `200:954` (`309:1222`) · UI Kit · Foundations `213:954` (`241:954`) · UI · Screens `239:954` (72 frames).
- Kit sections: Atoms `309:1223` · Molecules `309:1226` · Organisms `309:1229` · Icons `309:1232` · Added `850:2051` · StepBar `854:2063` · stray IconButton `785:3418`.
- Screens cited: Home `656:1641` · Home empty `665:1838` · offline `665:2047` · Filter `670:1571` · Activity gated `673:1765` · Attendees `676:1571` · Verify SMS `682:1611` · Rejected `686:1812` · Confirmed `687:1571` · Rate-host `689:1651` · Create `689:1571` · My-activities host `690:1571` · Chat `692:1789` · Profile `694:1571` · SOS active `696:1626`.
- Contrast computed on live hex from `get_variable_defs` (`241:954`).

*Note on method: `get_metadata` with no nodeId listed only 2 of the 4 pages; all four were confirmed by direct node probes. Orphan counts are from a page-wide instance scan and should be confirmed with Figma's "Select all instances" before deletion.*
