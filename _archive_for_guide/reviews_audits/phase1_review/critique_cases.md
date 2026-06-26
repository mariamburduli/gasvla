# Phase-1 — Adversarial UX Critique & Case Adjudication

> Audit target: `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html` (Wireframes v6, 66 screens, grayscale low-fi).
> Grounded in `PRODUCT.md` (register, personas, principles) + `DESIGN.md` (Deep Teal tokens, T&S semantics) + locked decisions in `CLAUDE.md`.
> Method: impeccable `critique.md` (Nielsen heuristics, cognitive-load, persona red-flags). **PLAN/FLAG ONLY — no files were edited.**
> Date: 2026-06-19.

---

## PART 1 — The owner's 6 cases (adjudication + concrete fix)

### Case 1 — Registration gender helper text (`signup`, line 357–358)

**Current:** chips `ქალი / კაცი` followed by helper `საჭიროა მხოლოდ ქალებისთვის განკუთვნილი აქტივობებისთვის.`

**Verdict: owner is right — delete the helper line.** Framing gender as "only for the women-only filter" is misleading (gender is a base profile attribute used for differentiation and for the women-only *content* filter both), and it quietly pressures the reader to reason about the women-only feature at signup — a cognitive-load tax at the worst moment (Heuristic 8, aesthetic/minimalist). It also subtly contradicts the login modal (line 340), which already explains the women-only-on-first-use logic for OAuth; repeating a *different* justification on the email form is inconsistent (Heuristic 4).

**Recommended clean field:**
```
სქესი
[ ქალი ]  [ კაცი ]      ← chips, single-select (keep as is)
(no helper text)
```
- Remove line 358 entirely.
- Keep the chips exactly as built (single-select, `ქალი` pre-selected is fine or default to none — see note).
- If a privacy reassurance is wanted, the honest one-liner is *"სქესი არ ჩანს შენს საჯარო პროფილზე"* — but that is optional and belongs to copy polish, not required. Do **not** re-introduce the women-only justification.
- **Minor:** consider not pre-selecting `ქალი` (line 357 has `chip on` on `ქალი`) — a pre-checked gender is a mild dark-pattern / data-quality risk. Defaulting to unselected + requiring a tap is cleaner. Flag, owner's call.

---

### Case 2 — Phone verify: no "send code" control (`v1` → `v1-sms`)

**Current:** `v1` (line 465) shows phone field + caption *"გამოგიგზავნით 4-ნიშნა კოდს SMS-ით"* and a sticky button labeled **`გააგრძელე`** ("Continue"). `v1-sms` (line 1150) is the code-entry state. The transition button is unlabeled as a send action — exactly the owner's complaint: *"what do I click to send the code?"*

**Verdict: owner is right.** "Continue" hides the system action. The user can't tell the tap will dispatch an SMS (Heuristic 1, visibility of system status; Heuristic 2, match real world — the real-world verb is "send code"). The caption *promises* an SMS but no control *names* it.

**Recommended fix (number → SMS transition):**
- **`v1` sticky button: relabel `გააგრძელე` → `კოდის გაგზავნა`** ("Send code"). This is the single clearest fix.
- Keep the caption but make it a consequence statement: *"4-ნიშნა კოდს მივიღებ SMS-ით ნომერზე +995 …"*.
- On `v1-sms`, the existing *"არ მოგივიდა? ხელახლა გაგზავნე"* (line 1158) is correct as the resend affordance — keep it, and make `ხელახლა გაგზავნე` a visibly tappable link (currently muted text).
- **Bonus consistency:** `v1-sms` sticky is `გააგრძელე` — that one is fine ("continue" after entering the code = verify/proceed), but consider `დადასტურება` ("confirm") for symmetry. Optional.

So: **send happens on `v1`'s button (rename to "Send code"); verify happens on `v1-sms`'s button; resend lives as the link on `v1-sms`.** Three distinct, named actions.

---

### Case 3 — Rating "How did it go?" per-member block (`rate`, line 880–882)

**Current:** under `ჯგუფის წევრები (არასავალდებულო)` each member row has:
- an **underlined subtext `არ მოვიდა`** ("didn't show") that reads as static label, not a control;
- a muted text `კარგი კომპანიონი` + an **off toggle** to its right.

**Verdict: owner is right — the block is incoherent.** Three problems:
1. **`არ მოვიდა` is not a real control** — underlined caption, no affordance, ambiguous whether it's a state or a button.
2. **The two actions contradict** — a person marked "didn't show" logically cannot also be toggled "good companion." Nothing enforces mutual exclusivity → conflicting data.
3. **The scheme is senseless to scan** — two different interaction metaphors (link + toggle) on one row for one decision (Heuristic 4 consistency; Heuristic 6 recognition; cognitive load).

**Recommended clean per-member model (mutually-exclusive states, minimal controls):**

Per member row, **one segmented control of 3 mutually-exclusive states** (default = neutral/no opinion), nothing else:

```
[avatar]  ანა
          ( მოვიდა · კარგი 👍 )   ( მოვიდა )   ( ვერ შევაფასე ↓default )
```
Cleaner still — two decisions collapsed into one exclusive picker:

| State | Meaning | Effect |
|---|---|---|
| `კარგი კომპანიონი` 👍 (selected) | showed up + positive | +reputation signal |
| `მოვიდა` (neutral, default) | showed up, no opinion | nothing recorded |
| `არ მოვიდა` | no-show | no-show on their profile (locked T&S) |

- **Mutual exclusivity is structural** (it's a single-select segment / radio) → a no-show can never carry a "good companion" mark. Solves contradiction #2.
- Owner's own suggestion ("star + a single 'showed up?' checkbox") works too, but for *fellow members* a per-person 5-star scale is heavy and invites over-judgment of strangers (contradicts "warm, not clinical" brand, PRODUCT.md anti-references). **Reserve stars for organizer + activity (already done at lines 874, 878); keep members lightweight** — thumbs/no-show only. This matches DESIGN.md's `ecard`/member-row minimalism.
- All states optional; if untouched, nothing is submitted for that member.
- **Important permission caveat → see Case 5:** the **`არ მოვიდა` (no-show) state must only be available in the organizer's rate variant.** A plain attendee should get only `კარგი კომპანიონი / neutral` (positive-or-nothing), never the authority to brand a peer a no-show. So this 3-state control is the *organizer* row; the *attendee* row is a 2-state (👍 / neutral).

---

### Case 4 — Map search jumps to search page (`map`, line 197)

**Current:** `map` top bar = `‹ back` + `.search` ("მოძებნე აქტივობა") + filter funnel. The `.search` element is the same component used on `home`; tapping it routes to the standalone `search` page (line 233), abandoning the map.

**Verdict: owner is right — it's illogical.** In a map view, "search" should refine *what's pinned on the map*, not eject the user to a list-mode search screen (Heuristic 3, user control; Heuristic 4, consistency of mode; Heuristic 7, efficiency). The map also already has a `მოძებნე ამ არეალში` ("search this area") pill (line 199) — so there are **two competing search affordances** in one view, which is the real confusion.

**Recommended (cross-referencing the search-feed model — note: the search-feed agent has produced no sibling output in `phase1_review/` yet, so this aligns to the same search IA the feed uses):**
- **Searching from the map keeps you on the map.** The search field filters pins + the bottom `mcards` carousel in place; results update as map markers, not a new page.
- Concretely: tapping the map search field opens an **in-map search overlay** (recent + suggestions, same content as the `search` page's body) that, on submit, **returns to the map with filtered pins** — it does *not* navigate to `search-results` as a list. If the user wants the list, that's the existing `‹` "back to list" control.
- **Resolve the double affordance:** keep ONE. Recommend the top search field is the entry; the floating `მოძებნე ამ არეალში` pill becomes a *"redo search in this area"* button that only appears after the user pans the map (standard maps pattern), not a second generic search. If that's too much for wireframe tier, at minimum make the two visually distinct so they don't read as duplicates.
- Mirror whatever the search-feed agent settles for `home` search so the two entry points behave identically (Heuristic 4). When that agent's model lands, reconcile.

---

### Case 5 — Rating permissions, role variants & close-out gate

This is the largest gap. The file has **exactly one `rate` modal** (line 865) and **no organizer variant, no attendance authority split, no close-out gate.** All three sub-points require new screens.

**(a) Only the organizer marks attendance / no-show.**
**Verdict: correct and important.** If every attendee can toggle "didn't show" on every peer, you get conflicting marks and reputation chaos (and a harassment vector — directly against T&S intent). **No-show is an organizer-only authority.** The attendee's rate flow must have **zero attendance toggles**; it can only express *positive* peer signal.

**(b) Two role variants — design both:**

**Attendee variant** (`rate` — the existing modal, corrected): rate the **organizer** (stars + optional comment) · rate the **activity** (stars) · optionally flag **fellow members** as `კარგი კომპანიონი` only (2-state: 👍 / neutral — NO no-show, per 5a). Submit. This is the modal that already exists; just strip the no-show control out of the member rows (fixes Case 3 for the attendee).

**Organizer variant** (NEW screen, e.g. `rate-host`): a *close-out roster*. For **every confirmed member** one exclusive 3-state row (`კარგი კომპანიონი` / neutral / `არ მოვიდა`) — this is where no-show lives. Plus optionally rate the activity's own outcome. Title e.g. `აქტივობის დახურვა — როგორ ჩაიარა?`. The organizer does **not** rate "the organizer" (themselves); instead they rate/mark participants. This screen is reached from the organizer's finished activity and from the close-out gate (5c).

| | Rate organizer | Rate activity | Peer 👍 | Mark no-show | Mark attendance for all |
|---|---|---|---|---|---|
| **Attendee** (`rate`) | ✓ | ✓ | ✓ (positive only) | ✗ | ✗ |
| **Organizer** (`rate-host`, NEW) | ✗ (self) | ✓ (optional) | ✓ | ✓ | ✓ (per-member roster) |

**(c) Close-out gate before creating a new activity** — NEW screen + flow rule.
**Verdict: correct — make it a hard gate.** An organizer with a finished-but-not-closed activity should be **blocked from `+ შექმენი აქტივობა`** until they close out (mark attendance/no-shows + rate). Rationale: no-show data is the backbone of the T&S reputation layer (locked decision #4); if organizers skip close-out, the no-show ledger rots and trust signals across the app degrade.

Design the gate:
- New screen `create-gate-closeout` (parallel to the existing verification `b-create-gate`, line 532). When the organizer taps `+ შექმენი აქტივობა` (on `c-myact-host`, line 779) **and** an unclosed past activity exists →
  ```
  [statebox]  ჯერ დახურე წინა აქტივობა
  ვიდრე ახალს შექმნი, შეაფასე მონაწილეები და მონიშნე ვინ მოვიდა —
  „ფრენბურთი ვაკეში · გასულ ოთხშაბათს".
  [solid]  დახურე აქტივობა   → opens rate-host
  [back]   მოგვიანებით        → returns (does NOT bypass; create stays locked)
  ```
- On `c-myact-host`, surface the obligation proactively: a finished unclosed activity card should carry a `დასახურია ›` ("needs close-out") badge that also routes to `rate-host`. Don't rely on the gate alone — make the pending duty visible (Heuristic 1).
- **No dead-end (locked):** the gate's primary action goes forward to `rate-host`; `rate-host` on submit returns to `c-myact-host` with the activity marked closed and `+ შექმენი` now enabled.

**New screens needed for Case 5:** `rate-host` (organizer close-out roster) + `create-gate-closeout` (the gate). Plus an edit to `c-myact-host` to show the close-out-needed badge.

---

### Case 6 — Signup-success modal & the global modal-X rule (`signup-success`, line 370)

**(a) The `მოგვიანებით` button (line 378).**
**Verdict: relabel, don't delete.** On `signup-success` the choice is "verify now" vs "do it later" — *later* is a legitimate, locked path (verification is optional; solo never needs it, PRODUCT.md). But `მოგვიანებით` as a primary-sibling button reads as a vague snooze. **Two clean options:**
- **Preferred:** relabel `მოგვიანებით` → **`დახურვა`** ("Close") — it simply dismisses the celebratory modal; verification remains reachable from profile/notifications (it is, lines 578 & 550). This matches the owner's instinct and the same fix already applied to the create-gate (`C20`, line 538, where "მოგვიანებით" was removed).
- Acceptable: keep `მოგვიანებით` but make the modal honest — both buttons present, `გაიარე ვერიფიკაცია` primary, `დახურვა` secondary. Avoid the word "later" doing double duty as "close."

**(b) Global rule — every modal needs a top-right ✕. Full audit below.**
**Verdict: correct — adopt as a standard.** Two modals currently have **no top bar at all** (so no ✕): they are the celebratory `statebox` modals. They rely on a button to dismiss, which fails Heuristic 3 (user control / always-available escape) and is inconsistent with the other 13 modals that *do* have ✕.

#### Modal ✕-audit (all 15 modals)

| # | Modal id | Line | Has top-right ✕? | Action |
|---|---|---|---|---|
| 1 | `filter` | 211 | ✓ yes | ok |
| 2 | `login` | 328 | ✓ yes | ok |
| 3 | `signup` | 349 | ✓ yes | ok |
| 4 | **`signup-success`** | 370 | **✗ NO (no topbar)** | **ADD ✕** + relabel `მოგვიანებით`→`დახურვა` |
| 5 | `member` | 286 | ✓ yes | ok |
| 6 | `cover` | 632 | ✓ yes | ok |
| 7 | `c-member` | 650 | ✓ yes | ok |
| 8 | **`published`** | 803 | **✗ NO (no topbar)** | **ADD ✕** (e.g. `✕  გამოქვეყნდა`) |
| 9 | `rate` | 865 | ✓ yes | ok (+ fix member block, Case 3) |
| 10 | `report` | 931 | ✓ yes | ok |
| 11 | `sos-confirm` | 957 | ✓ yes (✕ left, ghost right) | ok |
| 12 | `block-confirm` | 973 | ✓ yes (✕ left) | ok |
| 13 | `login-error` | 1067 | ✓ yes | ok |
| 14 | `sos-active` | 1267 | ✓ yes (✕ left) | ok |
| 15 | `share-plan` | 1284 | ✓ yes (✕ left) | ok |

**Modals missing ✕: 2 → `signup-success` and `published`.** Add a standard topbar (`<div class="topbar">…<div class="ic" aria-label="დახურვა">✕</div></div>`) to both. Make "every modal has a ✕" an explicit Design Standard line.

> **Consistency nit (not a missing-✕):** in the success/confirm modals the ✕ sits **top-left** (`sos-confirm`, `block-confirm`, `sos-active`, `share-plan`) while in the sheet modals it's **top-right** (`filter`, `login`, etc.). The owner's stated rule is "top-right ✕". Recommend standardizing **all** to top-right for one mental model (Heuristic 4). Flag — low effort, do in hi-fi.

---

## PART 2 — Flow completeness & navigation (no dead-ends — locked)

Traced the three persona flows (Tekla join · Sandro discover · Nino organize) across all 66 screens. Most screens are clean (back `‹` + forward CTA). Gaps found:

### Nav gaps / dead-ends / actions leading nowhere

| # | Screen | Issue | Fix / missing screen |
|---|---|---|---|
| **N1** | `rate-host` + `create-gate-closeout` | **MISSING entirely** (Case 5). Organizer has no way to mark attendance/no-show; close-out gate doesn't exist. | Build both (see Case 5). This is the biggest completeness gap. |
| **N2** | `manage` (818) & `manage-after` (989) | **No tab-bar and no forward path after managing.** Only `‹` back. After confirming requests, organizer can't jump to chat or to the activity from here. | Confirming the last request should offer "ჯგუფური ჩატის გახსნა" / "აქტივობის ნახვა". At minimum keep `‹` → returns to `c-myact-host`. Verify the back target is the host list, not discovery. |
| **N3** | `activity-joined` (733) → "ჯგუფური ჩატის გახსნა" / "მისამართი/რუკა" | Buttons present but **no destination shown** in the set; `chat` exists (837) but `მისამართი/რუკა` has no dedicated screen (only the inline `ph` map block on detail pages). | Acceptable for wireframe if "მისამართი/რუკა" opens the OS map; otherwise flag a missing map-detail screen. Confirm intent. |
| **N4** | `rate` modal "მოგვიანებით" (884) | Dismisses to… the dimmed event behind. Fine, but the **notification "შეფასება →" chip (903) is the only re-entry** — if user dismisses and clears the notification, the rate flow is unreachable. | Ensure rate is also reachable from the past-activity card on `profile` (920) / `c-myact`. Add a "შეაფასე" affordance on finished joined-activities. |
| **N5** | `signup-success` / `published` | No ✕ (Case 6) → on these celebratory modals the *only* escape is a button; if a user expects ✕ they're momentarily stuck. | Add ✕ (Case 6a/b). |
| **N6** | `map` search field (197) | Routes to `search` page, ejecting map context (Case 4). Not a dead-end but a **mode-break / lost-state**. | Keep search in-map (Case 4). |
| **N7** | `c-myact-host` (771) | `+ შექმენი აქტივობა` always enabled — should be **gated** when an unclosed activity exists (Case 5c). Currently leads straight to `create`, bypassing close-out. | Wire to `create-gate-closeout` when an unclosed past activity exists. |
| **N8** | `verify-success` (1180) / `verify-fail` (1192) | `verify-success` → "აღმოჩენაზე გადასვლა" ✓ good. `verify-fail` → "ხელახლა ცდა" + "დახმარება" ✓. But **neither returns the user to the action they were gated on** (e.g. the group activity they wanted to join). | After verify-success, ideally return to the pending join (deep-link back), not just discovery. Flag — UX nicety, respects "no dead-end" spirit. |

**No hard dead-ends found** (every screen has at least a `‹` or a CTA) — the locked "no dead-end" rule holds. The real completeness hole is **N1 (organizer rate + close-out)**; N2/N7 are the next priority.

---

## PART 3 — Short adversarial extra-critique

Respecting locked decisions (no driver/car ✓ none present; no payment ✓ price is informational at lines 255/435/454/617; Georgian-default ✓; registration-free discovery ✓; T&S ✓). Beyond the 6 cases:

1. **`.filt` funnel still ships the 3 `<span>` lines underneath the CSS funnel** (line 93–94 hides them with `display:none` but the markup at lines 164, 398, 1116, 1211, etc. still emits `<span><span><span>`). Dead markup; the C2 fix is CSS-only over leftover hamburger spans. Clean up in build (already flagged D-tier, but worth noting it's *every* feed header).
2. **Two competing search affordances on the map** (`mtop` "მოძებნე ამ არეალში" pill + top search field) — see Case 4; reads as redundant (Heuristic 8).
3. **`activity-joined` (733) is doing too much** — status + Share-my-plan + address + chat + SOS + "who's going". It's the day-of hub, but 4 stacked full-width buttons + SOS in the bar is high visual load at a stressful moment. Consider grouping safety (Share plan / SOS) vs logistics (map / chat). Cognitive load.
4. **`ღია მიკროფონის საღამო` appears both as "open" event (b-activity-open) and as the thing that gets cancelled (`cancelled`, 755) and as a map pin** — fine for a wireframe, but the sample data reuse can confuse a reviewer about whether open events can be "joined." Open events use `მაინტერესებს` (459), group events use `შემოერთების მოთხოვნა` — that distinction is good and consistent; keep it sharp.
5. **`waiting` (692) "მოთხოვნის გაუქმება" is an outline button with no confirm** — cancelling a pending request is mildly destructive (you lose your place in the queue). A lightweight confirm (or undo toast) would prevent accidental taps (Heuristic 5, error prevention). Lower priority than SOS/block which already confirm.
6. **Star glyphs `★ ☆` and check `✓` are literal text** (rate-stars, badges) — DESIGN.md mandates Lucide SVG + color-blind-safe shape for status. Already in carry-forward [D40], but the rating stars specifically need the `--rating` token and a real icon in hi-fi, not text stars.
7. **`home-filtered` (1113) filter chips use `✕` inside the chip** to remove — good pattern, but it reuses the same `✕` glyph as the modal-close; ensure in hi-fi the chip-dismiss vs modal-close read differently (size/placement). Minor consistency.
8. **Empty-state buttons are strong everywhere** (chats, search-empty, home-empty, home-offline all have a forward CTA) — this is a genuine strength; the "no dead-end" principle is well-executed in the D/E sections. Keep it.

---

## Summary — what must change

**Required (correctness / completeness):**
- **Case 5 → build `rate-host` + `create-gate-closeout`; gate `+ შექმენი` on `c-myact-host`.** (biggest gap)
- **Case 3 → replace the member rate block with one mutually-exclusive 3-state (organizer) / 2-state (attendee) control.**
- **Case 6 → add ✕ to `signup-success` and `published`; relabel `მოგვიანებით`→`დახურვა`.** (2 modals missing ✕)
- **Case 2 → relabel `v1` button `გააგრძელე`→`კოდის გაგზავნა`.**
- **Case 1 → delete the gender helper line (358).**
- **Case 4 → keep map search in-map; resolve the double search affordance.**

**Recommended (consistency / safety):** standardize all modal ✕ to top-right · re-entry for rate from profile/host list (N4) · close-out badge on host cards · confirm/undo on pending-request cancel.

**Heuristic snapshot (post-fix these all rise):** the weakest today are **#3 User Control** (no ✕ on 2 modals; cancel-without-confirm), **#4 Consistency** (✕ left vs right; double map search; member-rate metaphor clash), and **#1 Visibility** ("Continue" hiding "send code"; no surfaced close-out duty). #5 Error Prevention and #9 Error Recovery are already strong (rich D/E error + empty states, alternatives on every rejection/cancel).
