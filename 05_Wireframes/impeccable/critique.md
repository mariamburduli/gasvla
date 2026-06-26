# Gasvla — Wireframes v5 · Adversarial Design Critique (ISOLATED RUN)

**Auditor:** Independent Impeccable `critique` (single method, blind run)
**Date:** 2026-06-18
**Primary artifact:** `/Users/mariami/Documents/my project/05_Wireframes/Wireframes_All_Screens_v2.html` (52 screens, grayscale low-fi, mobile-first, frames 300×642px)
**Secondary:** `/Users/mariami/Documents/my project/07_UI_Kit/UI_Kit.html`
**Method:** Two independent assessments merged — (A) LLM design review scoring Nielsen's 10 heuristics + cognitive load; (B) AI-slop detection (structural, grayscale-aware) + bundled `detect.mjs` deterministic scan.
**Evidence basis:** HTML/CSS source read directly (lines cited). No browser render required for grayscale static wireframes; spot-claims verified by grep.

> **Grayscale caveat applied throughout:** any finding meaningful only at hi-fi (true color-contrast ratios, gradients, theming, color-based slop) is marked **DEFER TO HI-FI** and never silently passed. Locked decisions were treated as constraints, never as faults.

---

## 1. AI-SLOP VERDICT: **PASS**

This does **not** read as AI-generated. It reads as a deliberately information-architected wireframe set built by someone reasoning about states, not a model emitting a template. The structural tells that betray AI output are mostly **absent**, and where repetition exists it is *intentional state-variance* (the same screen shown in anon/auth/verified versions), which is the opposite of lazy duplication.

### Why it passes — concrete structural evidence
- **Real visual hierarchy exists.** Cards layer title (12px/700) > when (10px/#333) > org/meta (9px/muted) > "going" row (avatars + count). The `.eorg` line deliberately compresses distance + organizer + rating into one muted line (line 126). This is editorial weighting, not the AI flat-card sameness where every line is the same weight.
- **Not card-for-everything.** Lists use bare `.member`/`.lrow`/`.req` rows with hairline dividers (lines 215–219, 779–780, 746–747) — no card wrapper. Status flow screens use a centered `.statebox`, not a card. The card is reserved for content objects (activities, status items), which is correct restraint.
- **No nested-card slop.** Cards are not wrapped in cards. The one near-exception — `.card` inside the "join — cover letter" sheet (line 561) — is a single context summary, not decorative nesting.
- **Spacing is varied and purposeful, not uniform.** The kit codifies a real 4px-base scale with half-steps (UI_Kit lines 262–277). Screens use different paddings for different jobs (`padding-bottom:56px` to clear the tabbar on feeds, line 122; tight `padding:4px 0` on the organizer row, line 200). AI slop is uniform 16/24px everywhere — this isn't that.
- **Not everything-centered.** Centering is used *semantically* — only on success/empty/status states (`.statebox`, login wall, verification processing). Content screens (feed, activity detail, lists, chat, create form) are all left-aligned, top-down. Grep confirms 34 `text-align:center` occurrences and every one I traced sits on a status/empty/dialog/avatar-stack context, not on body content.
- **Icons are honored as a real system, not emoji-as-icons.** The markup uses Unicode glyphs as *placeholders* (`‹ › ✕ ↗ ≡ ➤ ↑`), but the UI Kit explicitly maps all 16 to a named icon set (Lucide, 1.75px stroke, `aria-label` on every icon-only button) — UI_Kit lines 504–523. SOS is deliberately a **text** token, not an emoji. That is a design decision, not a shortcut. (Caveat below: a handful of glyphs lack `aria-label` in the wireframe markup — that's an a11y gap, flagged in H-heuristics, not slop.)
- **Copy is written, not lorem.** Every string is real product Georgian — descriptions ("მარტივი ლაშქრობა მთაწმინდაზე, დაახლოებით 3 საათი… წამოიღე წყალი", line 197), neutral rejection text (line 632), the gentle solo nudge ("9 დაინტერესებულია · სტატუსი არასავალდებულოა", line 381). Placeholders are `.ph` skeleton fills clearly labeled "სურათი" — honest, not filler-pretending-to-be-content.
- **`text-transform:uppercase` is correctly ABSENT.** Grep returns zero hits — the Mtavruli/tofu trap is avoided as the locked decision requires.

### Deterministic scan (`detect.mjs`) — 2 warnings, both FALSE POSITIVES in this context
1. `single-font` (line 10): "only Noto Sans Georgian." — **False positive.** Single font is a *locked, correct* decision (DESIGN.md): Georgian requires a font with full Cyrillic+Latin+Georgian coverage; pairing a Latin display font would render Georgian as tofu. The detector cannot know the script constraint.
2. `em-dash-overuse` (115 hits): — **False positive.** These are overwhelmingly the Georgian middle-dot meta-separator `·` (e.g. `ხვალ · 10:00`, line 126) plus dashes in HTML comments/CSS. The product copy uses `·` as a legitimate date/distance/meta delimiter, not AI em-dash cadence in prose.

The detector is script-blind and structure-blind; it cannot evaluate the layout slop that matters for a grayscale wireframe. The structural LLM pass is the load-bearing verdict, and it says **PASS**.

### The honest caveat on the verdict
Almost all true visual-slop vectors (color, gradient, hero-glow, generic SaaS palette, decorative blur) are **DEFER TO HI-FI** — they literally cannot exist yet in grayscale. So PASS here means "the *structure* is not slop." The hi-fi build can still introduce slop (cream-bg, teal-gradient-everything, fake-depth shadows). Re-run slop detection after color lands.

---

## 2. NIELSEN HEURISTIC SCORES — Total **31 / 40** (Good)

| # | Heuristic | Score | One-line justification + cited screen |
|---|-----------|-------|----------------------------------------|
| 1 | Visibility of system status | **4** | Genuinely excellent. Step counters "ნაბიჯი 1/3" + `.vdots` progress (v1–v3, lines 390–425), explicit waiting/confirmed/rejected status screens (lines 615–652), "მოწმდება…" processing state (line 969), resend timer "ხელახლა გაგზავნა 25 წმ-ში" (line 939), tabbar active state everywhere. Status is a first-class citizen. |
| 2 | Match between system & real world | **4** | Plain everyday Georgian; domain terms kept ("Trust & Safety", "Solo", "SOS", "Share my plan", "ბეჯი") per spec. Money shown as informational only (₾, "ხარჯი: ჯგუფი ერთად აფასებს", line 540) — matches the no-payment reality. Natural reading order. |
| 3 | User control & freedom | **3** | Strong: back arrow on every detail/flow screen, ✕ on every modal, "მოთხოვნის გაუქმება" (line 620), explicit `დააბრუნე` (undo) on host approval (line 911), block is reversible ("შეცვლა მოგვიანებით პარამეტრებიდან", line 897). Gap: no global "clear all filters" affordance is reachable *from the feed before opening the filter sheet* except via the filtered-state chips; no visible escape from the multi-step verification wizard other than back. |
| 4 | Consistency & standards | **3** | Mostly consistent: one component vocabulary, sticky-CTA pattern repeats, status badges reused. Real divergences (see Priority Issue #4): the back-chevron alternates between a bordered `.ic` box and a bare glyph; two different divider colors (#eee vs #c4c4c4) for the same role (UI_Kit line 321 flags it); "ანგარიში" vs "აღმოაჩინე" label casing in the tabbar; `›` chevrons missing `aria-label` while `‹` has it. |
| 5 | Error prevention | **3** | Good for a wireframe: destructive actions gated by confirm dialogs (SOS line 877, block line 892), CTA disabled until required field filled (create-error line 1012, v1-error line 941), camera-only selfie ("შენახული ფოტოს ატვირთვა შეუძლებელია", line 413) prevents spoofing. Gap: no confirmation before "მოთხოვნის გაუქმება" (cancel a pending request) — a mild irreversible action with no guard. |
| 6 | Recognition rather than recall | **3** | Mostly recognition: recent searches surfaced (lines 178–180), context summary card carried into the join sheet (line 561), filter chips show active filters as removable tokens (line 1034), status repeated across "ჩემი" + dedicated screen + notifications. Deduction: tabbar + several topbar buttons are **icon-only with no text label** in the rendered frame (the labels live only in the UI Kit aria spec, not visibly on icon buttons like share/menu/back), forcing recognition of glyphs. |
| 7 | Flexibility & efficiency of use | **2** | The weak axis (expected for mobile wireframes). One rigid happy path; no batch actions where they'd clearly help — e.g. host "მოთხოვნების მართვა" (lines 740–748) approves/rejects one request at a time with no "approve all" or multi-select, which Nino-the-organizer will feel immediately. No shortcuts, no saved filters, no favorites. DEFER some to hi-fi, but the batch-approve gap is real now. |
| 8 | Aesthetic & minimalist design | **4** | Clean, flat, every element earns its place. One shadow in the entire system (the floating map pill — UI_Kit line 36); depth conveyed by contour, not decoration. Status screens strip to a single centered message + 1–2 actions. No clutter. Exemplary restraint. |
| 9 | Help users recognize/diagnose/recover from errors | **3** | Error copy is plain, specific, and recovery-oriented: "კოდი არ ემთხვევა. გადაამოწმე და სცადე ხელახლა" (line 938), "იმეილი ან პაროლი არასწორია" inline at the password field (line 992), "აღწერა სავალდებულოა — დაამატე მოკლე აღწერა გამოქვეყნებამდე" (line 1010), empty search offers "ფილტრების გასუფთავება" (line 1023). The whole rejection→alternatives pattern (lines 626–639) is best-in-class recovery design. Held at 3 because errors are signaled by **outline/⚠ only** (no color yet) — DEFER the color half to hi-fi, but a clear error *icon+text* is present. |
| 10 | Help & documentation | **2** | Thin. Inline microcopy does a lot of teaching ("საჭიროა მხოლოდ ჯგუფურ აქტივობებში გასაწევრიანებლად", line 500; the Share-my-plan note, line 664). But there is no contextual help affordance, no "?" / tooltip, no "community rules" content surface beyond a settings link (line 517), no first-run guidance. For a Trust & Safety product where users make safety decisions, the absence of accessible "how does verification/Share-my-plan/SOS actually work" help is a real gap. |
| **Total** | | **31/40** | **Good — solid foundation; address the weak axes (Flexibility, Help) and consistency nits before hi-fi.** |

Honest framing: most production interfaces land 20–32. **31 is genuinely strong** and reflects that the states/edge-cases/error work (the usual graveyard of wireframes) was actually done here.

---

## 3. COGNITIVE-LOAD FAILURE COUNT: **3 screens** overload one viewport

Evaluated against the working-memory rule (≤4 simultaneous choices/info chunks per decision point) and the 8-item checklist. The set is, on the whole, **low cognitive load** — most screens isolate a single decision. Only three exceed the threshold:

1. **`#rate` — "როგორ ჩაიარა?" (rating sheet, lines 788–809).** **Overloaded.** In one scrolling sheet the user must: rate the organizer (stars) + write an optional organizer comment + rate the activity (stars) + per-member toggle "კარგი კომპანიონი" + per-member mark "არ მოვიდა" — that's **5+ distinct decision types across 3 sections + N members** in a single modal. This is the classic "wall of options" inside a sheet. Fix: progressive disclosure — step it (organizer → activity → members), or make members a separate optional follow-up.

2. **`#create` — "ახალი აქტივობა" (create form, lines 709–721).** **Borderline-over.** Eight fields with no visual grouping break (title, date, place, description, seats, category, join-mode) presented as a flat stack. Miller's-law ceiling is ~4 fields before a break. The form is short by design (locked decision #9) but still needs ≥1 visual section divider (e.g. "ძირითადი" / "დეტალები") to chunk it. Mitigating: seats+category are paired on one row (line 717), which helps slightly.

3. **`#notifications` (full, lines 814–826).** **Overloaded by undifferentiated repetition.** Seven `.lrow` items of *identical* visual weight (same avatar circle, same two-line text), mixing four different semantic event types — request-confirmed, new-chat-message, new-request-on-your-activity, rejection, cancellation, rate-reminder. No grouping, no type icon, no unread emphasis, no date sectioning ("დღეს"/"ადრე"). The user must read every row's full text to parse what kind of thing it is = high extraneous load. This is also the one screen where "identical repeated rows" (a slop-adjacent tell) genuinely bites, though here it's a hierarchy problem, not slop. Fix: per-type leading icon + unread weight + day grouping.

**Screens explicitly checked and PASSING cognitive load** (single clear focus): feed/home (one scannable list + one map toggle), all activity-detail variants (linear read → one sticky CTA), all status screens (one message + ≤2 actions), filter sheet (grouped labels, one decision each), verification steps (one input per step — textbook chunking), login/signup, chat, empty states, SOS/block confirms (one yes/no).

Net: **3/52 fail; the architecture is otherwise low-load and well-chunked.**

---

## 4. PRIORITY ISSUES (3–5, ordered by impact)

### [P1] Issue 1 — The rating sheet (`#rate`) crams 5+ decision types into one modal
- **What:** `#rate` (lines 788–809) asks for organizer rating + organizer comment + activity rating + per-member "good companion" toggle + per-member "no-show" mark, all in one scrolling bottom-sheet.
- **Why it matters:** This is the **peak-end** moment of the whole journey — the last thing a user does after an activity. Overloading it depresses completion, and rating completion is what *feeds the entire Trust & Safety reputation system* (badges, no-show history, organizer scores). Low rating-completion starves the product's core differentiator. It's also where Tekla (cautious, trust-driven) most wants a calm, guided exit, not a form wall.
- **Fix:** Split into a 2–3 step flow or progressive disclosure: Step 1 organizer (stars + optional comment) → Step 2 activity (one tap) → Step 3 members as an *optional* "anyone you'd flag or praise?" with collapsed rows. Keep the "მოგვიანებით" escape on every step (already present, line 807 — good). This also lets you reorder so the lowest-friction taps come first (end on a high note).

### [P1] Issue 2 — Notifications list has zero hierarchy across 4+ event types
- **What:** `#notifications` (lines 814–826): seven identical-weight rows, same avatar+two-line layout, mixing confirmations, chat pings, incoming requests, rejections, cancellations, and rate reminders.
- **Why it matters:** Notifications are the app's **re-engagement engine** and the carrier of safety-relevant events (your request was rejected → see alternatives; an activity was cancelled). If a rejection (which should trigger the alternatives recovery flow) looks identical to a routine chat ping, users miss the events that matter and the no-dead-end promise quietly breaks. High extraneous cognitive load for a glanceable surface.
- **Fix:** Add a per-type leading icon (Lucide: check-circle / message-circle / user-plus / x-circle / calendar-x / star), unread weight (bold title + dot) on fresh items, and day-section headers ("დღეს" / "ამ კვირაში"). Make the rejection/cancellation rows visually carry their "ნახე ალტერნატივები" link as a clear secondary action, not muted body text (currently line 821–823).

### [P2] Issue 3 — Host request management is one-at-a-time with no batch path (Nino's red flag)
- **What:** `#manage` (lines 740–748) lists requests each with individual დადასტურება/უარყოფა buttons; no select-all, no "approve all verified", no bulk reject.
- **Why it matters:** Nino (the Initiator persona, the **supply side without whom there is no grassroots content**) is explicitly the user who does this *repeatedly*. A popular volleyball game with 15 requests = 15 separate two-tap decisions. This is exactly the efficiency gap that makes organizing feel like a chore and suppresses supply. Heuristic 7 scored 2 largely because of this.
- **Fix:** Add a lightweight batch affordance — at minimum "დაადასტურე ყველა" for requests with clean history, and let the seat counter (4/6) gate it. Keep per-row control for the judgment calls (the "2 გამოუცხადებლობა (!)" case, line 747, should *stay* manual). This is a v1.x add, not a blocker — hence P2.

### [P2] Issue 4 — Inconsistent chrome: back-button treatment, divider tokens, and missing aria-labels
- **What:** Three concrete inconsistencies. (a) The back affordance `‹` is sometimes a bordered `.ic` box and reads as a button, fine — but `›` forward chevrons in list rows are the same `.ic` styling yet several lack `aria-label` (UI_Kit line 508 admits "ნაწილს აკლია"; lines 512/518/519 flag ↺ ⚑ ⊘ missing labels too). (b) Two divider colors (#eee on list rows vs #c4c4c4 on section dividers) serve the *same* separation role (UI_Kit line 321 flags this explicitly). (c) Tabbar label is "აღმოაჩინე" (imperative) while the same destination is referred to as "აღმოჩენა" (noun) in headers/captions.
- **Why it matters:** Heuristic 4 (consistency) and accessibility (Sam persona). Icon-only buttons without labels are invisible to screen readers; inconsistent dividers and label casing erode the "predictable system" feel and make the eventual design-system tokens messier. None blocks a task, so P2 — but these compound at hi-fi if not fixed now.
- **Fix:** One back-button component; consolidate to 2 divider tokens with one assigned per role; add `aria-label` to every icon-only control (the UI Kit already prescribes this — apply it in the markup); pick one term for the discover destination and use it everywhere (recommend the noun "აღმოჩენა" for the screen title, keep a short verb only if space-constrained, but be consistent).

### [P2] Issue 5 — Touch targets are universally below 44×44px (a11y / Casey the one-handed mobile user)
- **What:** The UI Kit itself documents this (UI_Kit line 357): icon buttons are 26×24 and 30×30; the SOS button is `min-width:34px;height:24px` (wireframe line 32). Every tappable icon is under the 44px floor.
- **Why it matters:** This is a **mobile-first** app whose primary persona uses it one-handed, often at night deciding whether to go out. Sub-44px targets cause mis-taps; for the **SOS button specifically**, a mis-tap in an emergency is a safety failure, not just an annoyance. PRODUCT.md Accessibility section names this exact priority order (SOS → topbar → tabbar). It's grayscale-structural (size, not color), so it is in scope now, not deferrable.
- **Fix:** Expand hit-area via padding while keeping the visual glyph size (visual unchanged, tap area ≥44px). Apply in priority order: `.sos` first, then topbar back/close, then tabbar/chip/send. The kit already recommends this — it needs to be locked as a token rule before hi-fi so the Figma build inherits it.

---

## 5. OPEN QUESTIONS to resolve before ship

1. **Rating completion vs. depth:** Is a single-screen rating intentionally "all at once" to maximize data capture, or will completion-rate win? (Drives whether Issue 1's stepping is the right call.) Given rating feeds the entire reputation system, I'd test stepped vs. single.
2. **Notification grouping model:** Should notifications be type-grouped, time-grouped, or priority-grouped (safety events pinned)? The current flat list has no model at all — what's the intended one?
3. **"Share my plan" target flow is undefined.** The button exists (line 661) and the note explains it, but there is **no screen for choosing/confirming the trusted contact** — UI Kit gap #11–13 (line 565) confirms this safety flow is visually missing. For a Trust & Safety headline feature, what does the contact-selection → send → confirmation look like? Same question for the **SOS active flow** (post-confirm: is 112 actually dialing? what does the group see?) and **Report submit** (reason → confirm → "გაიგზავნა" toast — currently no toast exists anywhere, gap #3, line 553).
4. **No success/confirmation toasts anywhere.** "Share my plan გაიგზავნა", "მოთხოვნა გაუქმდა", "Report გაიგზავნა" have no feedback surface (UI Kit gap #3). For safety actions especially, silent success is dangerous — will the user trust that SOS actually fired? Decide the toast/snackbar pattern before hi-fi.
5. **Host batch-approval policy:** If batch-approve is added (Issue 3), should it auto-skip anyone with a no-show flag, or approve blindly? This intersects Trust & Safety — the policy needs a product decision, not just a UI one.
6. **Verification wizard escape:** Mid-verification (selfie step), the only exit is back through steps. If a user abandons, is partial verification saved, or lost? (Riley the stress-tester will refresh mid-flow.) No state-persistence story is shown.
7. **All color-dependent claims remain DEFERRED:** semantic status colors (pending/confirmed/rejected/SOS-red/women-only/verified), real WCAG contrast ratios, error-state color, rating amber. The grayscale set encodes these correctly *by form* (outline vs solid, ⚠ icon) — re-audit the moment Deep Teal + semantics land, because color is where slop and contrast failures will actually appear.

---

## Appendix — Method notes & isolation compliance
- **Isolation honored:** No Figma review/refactor/verification docs or `05_Wireframes/impeccable/` priors were opened. Audited blind from the two artifacts + PRODUCT.md + DESIGN.md only.
- **Locked decisions respected:** registration-free discovery, 5-layer Trust & Safety, hybrid feed, no driver/car role, no in-app payment (price informational), Georgian-default language, mobile-first, no-dead-ends, no Georgian uppercase — all treated as constraints; none flagged as faults. (Verified the rejection/cancel screens DO provide forward CTAs — no-dead-end honored, lines 626–639, 672–685.)
- **Assessment A** (LLM structural + heuristics + cognitive load) and **Assessment B** (`detect.mjs` deterministic scan, 2 findings both adjudicated false-positive for this script/convention context) were run independently and merged here, noting agreement/disagreement.
- **Grayscale caveat** applied: color/gradient/contrast slop and real WCAG ratios marked DEFER TO HI-FI, never silently passed.
- **Browser render** not used: artifacts are static grayscale HTML; source CSS/markup is the stronger primary evidence and was read in full (1047 lines wireframes, 607 lines UI Kit). No dev server assumed.
