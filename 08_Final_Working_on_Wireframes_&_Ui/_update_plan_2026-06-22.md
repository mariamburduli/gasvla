# Project update plan — lead review 2026-06-22 (UI · Screens, file YD52gh0Ej1Vv3HZGwcbMZH)

Built from the 28 lead comments ([_lead_review_2026-06-22.md](_lead_review_2026-06-22.md)) + owner Q&A + owner general-improvement plan. Every comment is mapped to a workstream below.

## Decisions locked (owner Q&A)
- **Spacing:** 8-pt scale `4/8/12/16/24/32`. Rule everywhere: label→content **8** · within-group **12** · between groups **24** · major sections **32**. Retire the off-grid **14px** token (remap usages → 12 or 16). Every gap bound to a Spacing variable.
- **Indicator:** = **iOS home-indicator bar** (thin pill, very bottom, all frames). NOT a toast.
- **Errors:** **field Helper/error text** (in Input/Textarea) **+ a separate Feedback banner** component (info/success/error/warning) for screen-level messages.
- **Accessibility:** **WCAG AA** (4.5:1 text / 3:1 large, ≥44×44 targets, ~12px min body) + must reflow at **320px**.
- **Images:** use the **real assets from ui_screens.html** (Unsplash covers, pravatar avatars) embedded for real; map stays a stylized mock (no real tile in HTML).
- **Redesign appetite:** explore alternatives (Member, step-indicator); **Rate → multi-step**.
- **Device shadow:** remove from all frames.

## Workstreams (component-level first → propagates; then per-screen)

### WS1 · Spacing system → comments A1–A9 (+ owner #1)
- Foundations: confirm Spacing tokens 4/8/12/16/24/32; deprecate 14 (remap).
- Apply grouping rule to **all 69 screens**; bind gaps to variables.
- Named spots: Filter A1 · Search-overlay A2/A3 · Activity-gated 4px(A5)+16px(A6) · Signup 14px(A7) · Rate roster A8 · Notifications top-padding A9 · F1 loose-pin A4 (locate near canvas 3092,579 & balance).

### WS2 · iOS home-indicator → comment B (+ owner #3)
- New kit component `HomeIndicator` (~134×5, radius 3, centered, `Text/Primary` @ ~0.25, ~8px from bottom). Place on **all 69 frames** at bottom-center (sits in the tabbar/sticky safe-area zone).

### WS3 · Errors & Feedback → comments C1–C4 (+ owner #4)
- Extend **Input/Textarea** kit comps: add `error` state + **Helper text** slot (under field; danger color on error).
- New **Feedback banner** comp: variants info/success/error/warning (icon + text, soft bg + ink), token-bound.
- Apply: Login-error C1 (field errors / dual-redden or helper) · Create-error C4 (textarea helper, drop banner) · Signup-success C3 (use Feedback banner) · Member C2 (distinguish rating vs feedback). Replace ad-hoc notes with the new comps.

### WS4 · Accessibility & 320px → comments D1–D2 (+ owner #2)
- Component: Button text/contrast pass (text-buttons likely fail AA on light); min sizes; text styles.
- Per-screen 320px reflow audit (truncate/wrap/stack); all 69.
- Named: Manage buttons D2 (small-button vs vertical, per fit) · My-activities-joining D1 (readability rework + 320 + a11y).

### WS5 · Real images / avatars → comments E1–E4
- ⚠️ GATE: verify a working embed path (`upload_assets` / `createImage(bytes)`); the prior `createImageAsync(url)` was unsupported.
- Pull URLs from ui_screens.html; replace gray placeholders (covers, avatars, thumbs, phero, mcard) across screens.
- Map E2/E3: keep/upgrade stylized mock; revisit hero/map height for readability.
- Day-of +8 chip E4: set height = avatar height (concrete, do regardless).

### WS6 · Design explorations (GATE: propose → approve → build) → comments F1–F3
- Member profile F1: 1–2 alternative directions.
- Verify step-indicator F2: stronger step UI (drop the redundant dots — older comment too).
- Rate F3: rebuild as multi-step flow (organizer → activity → members).

### WS7 · Concrete bugs / cleanup → comment G + R1
- Attendees organizer ★rating overflow G: truncate/reserve (same pattern as the scard fix).
- Remove device drop-shadow from all 69 frames (R1).
- SOS-fail dimmed icon (R3): leave as-is (owner OK).

## Suggested sequence
1. **Foundations (component-level):** WS1 tokens, WS2 HomeIndicator, WS3 Input/Feedback, WS4 Button a11y, WS7 shadow removal. 2. **Image-embed feasibility check (WS5 gate).** 3. **Propagate across 69 screens:** spacing rule, home-indicator, error patterns, images, 320/a11y. 4. **WS6 explorations (after proposal approval).** 5. **Verify:** screenshot every screen + 320px reflow + AA contrast spot-checks.

## Still open (handle during execution)
- WS5 embed feasibility (verify first).
- WS6 proposals need owner approval before build.
- Feedback-banner copy/status mapping per screen (spec during WS3).
- A4 loose-pin exact screens (locate during WS1).
