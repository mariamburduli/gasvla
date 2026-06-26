# IA Reorg Plan — Wireframes_All_Screens.html (66 screens)

> **FLAG / PLAN ONLY.** This document specifies a flow-based reorganization. It does **not** edit the wireframe file. Source of truth: `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html` (read in full, 66 `div.frame` ids) + `PRODUCT.md` + `DESIGN.md`. Every screen id below is quoted from the source; nothing is invented.
> Locked decisions respected (CLAUDE.md §5 / PRODUCT.md): registration-free discovery · Trust & Safety · hybrid feed · no driver/car · no in-app payment · Georgian-default · **no dead-ends**.

---

## 0. The problem, restated

The current file is grouped by **user STATE** — A (anonymous) · B (authed-unverified) · C (verified) · D (states/errors) · E (phase-1 additions). One user journey is therefore split across 3–5 sections. Example: the **join-a-group** journey touches `b-activity-group` (section B), `c-activity` → `cover` → `c-myact` → `waiting`/`rejected`/`confirmed` → `activity-joined` (section C), `activity-full` (section E), and `cancelled` (section C). A reader following that single flow must scroll up and down the document repeatedly.

**Fix:** reorganize top-to-bottom by **canonical end-to-end flow**. Collapse the state dimension by placing each screen's state-variants adjacent (anonymous vs authed home next to each other, with a one-line gating note) instead of in separate state sections. Then verify each flow forward (every screen has a CTA to the next step) and backward (every screen has a back/return path).

---

## 1. Canonical end-to-end flows (the new top-level sections)

Adjusted to what the 66 screens actually support:

| # | Flow (new section) | What it covers | Screen count |
|---|---|---|---|
| **F1** | **Discovery & Browse** | Home feed (all states) · feed load/empty/offline · filter · map (+denied) · search (active/results/empty) | 16 |
| **F2** | **Activity detail** | The activity page in every variant (anon · open/solo · group-gated · group-verified · full 6/6) | 5 |
| **F3** | **People & Trust (read-only)** | Who's-going list · member profile modal · report/block + block confirm | 4 |
| **F4** | **Auth (sign-in / sign-up)** | Sign-in wall · login (+error) · signup (+success) | 5 |
| **F5** | **Verification (3 steps + results)** | Phone (+sms +error) · selfie (+processing +error) · ID (front/back) · success/fail result | 11 |
| **F6** | **Join a group → status → day-of → rate** | Join letter · my-activities(joining) · waiting/rejected/confirmed · day-of · cancelled · rate | 9 |
| **F7** | **Organize (create & manage)** | My-activities(organizing) · create (+validation) · published · manage (+after) · create-gate | 7 |
| **F8** | **Chats** | Chats list · group chat · chat closed (empty chats state lives in F8) | 3 |
| **F9** | **Notifications** | Notifications full + unverified-lite | 2 |
| **F10** | **Profile & Settings** | Profile (verified) · profile (unverified) · settings | 3 |
| **F11** | **Safety / SOS · Share my plan** | SOS confirm · SOS active · share-plan modal · share-plan sent | 4 |

Total = 16+5+4+5+11+9+7+3+2+3+4 = **66** ✓ (every screen assigned to exactly one flow).

Reading rationale (why this order): a user **discovers** (F1) → opens an **activity** (F2) → checks **people** (F3) → hits the **auth** wall (F4) → does **verification** (F5) → **joins & goes** (F6). F7 (organize) is the supply side. F8–F11 are the standing tabs and the cross-cutting safety layer, placed after the main demand journey because they are entered *from* it.

---

## 2. Full new screen order (flow → ordered ids)

Format: `id` — one-line purpose — **state/variant note**.
"Adjacent variants" means: keep these frames side-by-side in one `.row`, captioned as variants of one screen, instead of in separate state sections.

### F1 · Discovery & Browse  (entry point — opens with no registration)

1. `a-home` — Home feed, anonymous. — **STATE-VARIANT of Home (anon).** Tab-bar last slot "ანგარიში" → sign-in wall. Social action → `login`.
2. `b-home` — Home feed, authed. — **STATE-VARIANT of Home (authed).** Identical feed; tab-bar "ანგარიში" → `profile`. **→ MERGE candidate with `a-home` (see §3).**
3. `home-loading` — Home skeleton while feed loads. — load state of Home.
4. `home-offline` — Feed failed / offline + TKT.ge fallback + "ბოლოს ნანახის ნახვა". — error state of Home (no dead-end ✓).
5. `home-empty` — Area/filter returned 0 + expand-distance + clear-filters. — empty state of Home (no dead-end ✓).
6. `home-filtered` — Feed with active filter chips + result count + clear. — applied-filter state of Home.
7. `filter` — Filter sheet (type/location/distance/price/time/women-only). — full-page modal; opens from any Home/search/map filter funnel. Identical across A/B/C.
8. `search` — Search active: recent + popular (pre-results). — Identical across A/B/C.
9. `search-results` — Search results list + sort + filter. — results state of `search`.
10. `search-empty` — No results + clear-filters. — empty state of `search` (no dead-end ✓).
11. `map` — Map view: pins + counts + cards. — Identical across A/B/C. Top-left back → list.
12. `map-denied` — Map, location permission denied + enable / view-as-list. — error state of `map` (no dead-end ✓).

> F1 also conceptually owns the **anonymous activity detail** as the next tap, but the activity-detail family is grouped in F2 for cohesion. Cross-link in §4.

### F2 · Activity detail  (one screen, five gating variants — keep adjacent)

13. `a-activity` — Activity detail, anonymous. "ვინ მიდის" visible pre-request; join → `login`. — **STATE-VARIANT (anon).**
14. `b-activity-open` — Open/solo event; no verification, "მაინტერესებს". — **VARIANT (open event).** Sandro/solo path.
15. `b-activity-group` — Group activity, unverified: everything visible, join gated → `v1`. — **VARIANT (group, gated).**
16. `c-activity` — Group activity, verified: "შემოერთების მოთხოვნა" works → `cover`. — **VARIANT (group, verified).** **→ near-duplicate of `b-activity-group` minus the gate note (see §3).**
17. `activity-full` — Group activity, seats full 6/6: join disabled + "შემატყობინე გათავისუფლებისას". — **VARIANT (full)** (no dead-end ✓).

### F3 · People & Trust (read-only views off an activity)

18. `a-attendees` — "ვინ მიდის" list; row → member modal. — shared by anon & authed (one screen).
19. `member` — Member profile modal (trust signals; private history hidden). — **the only other-person view.** Anon entry.
20. `c-member` — Member profile modal, verified context (organizer badge). — **→ DUPLICATE of `member` (see §3).**
21. `report` — Report / block sheet (flag · block). — opens from `member`/`c-member` or chat.

> `block-confirm` is the destructive confirmation for the Block action here, but it is grouped with the other confirm/safety dialogs in **F11**. Cross-link in §4.

### F4 · Auth (sign-in / sign-up — appears only on a social action)

22. `a-wall` — Sign-in wall (Tab "ჩემი/შეტყობინებები/ჩატები" or join, anonymous). — gate; → `login` / `signup`.
23. `login` — Login sheet (contextual). — full-page modal.
24. `login-error` — Login, wrong credentials + inline error + forgot-password. — error state of `login`.
25. `signup` — Sign-up sheet (+ gender for women-only, + confirm password). — full-page modal.
26. `signup-success` — Registration success pop-up → nudge to verification ("მოგვიანებით" visible). — → `v1` or skip.

### F5 · Verification (3 steps + results — gated entry from many places)

27. `v1` — Step 1/3 Phone: enter number → SMS. — step 1.
28. `v1-sms` — Step 1.2 Phone: SMS code entry. — sub-state of `v1`.
29. `v1-error` — Step 1 Phone: wrong SMS code + resend timer + disabled continue. — error of `v1`.
30. `v2` — Step 2/3 Selfie: liveness capture. — step 2.
31. `v2-processing` — Step 2: selfie verifying (loading). — sub-state of `v2`.
32. `v2-error` — Step 2: liveness failed + retake. — error of `v2`.
33. `v3` — Step 3/3 ID front (optional). — step 3.
34. `v3-back` — Step 3.2 ID back side. — sub-state of `v3`.
35. `verify-success` — Verification passed ✓ → "აღმოჩენაზე გადასვლა". — result (success).
36. `verify-fail` — Verification failed + retry / help. — result (fail, no dead-end ✓).

### F6 · Join a group → request status → day-of → rate

37. `cover` — Join: short letter to organizer → "მოთხოვნის გაგზავნა". — modal off `c-activity`.
38. `c-myact` — My activities · "ვუერთდები": all sent requests with status badges. — hub of this flow.
39. `waiting` — Status: pending (spinner) + cancel request. — from a "მოლოდინში" card.
40. `rejected` — Status: rejected, neutral reason + 2–3 alternatives (primary) + back-to-discovery. — no dead-end ✓.
41. `confirmed` — Status: confirmed ✓ → open group chat / view activity. — from a "დადასტურებული" card.
42. `activity-joined` — Day-of (confirmed member): Share my plan + address/map + chat + SOS. — the day-of home.
43. `cancelled` — Event cancelled by organizer + alternatives + back-to-discovery. — no dead-end ✓.
44. `rate` — Rate sheet (organizer · activity · members; "არ მოვიდა"). — appears day-2 post-event; group only.

### F7 · Organize (create & manage — supply side, Nino)

45. `b-myact` — My activities, unverified: no requests yet; "შექმენი აქტივობა" → gate. — **STATE-VARIANT of My-activities (unverified).** **→ overlaps `c-myact` empty + `c-myact-host` (see §3).**
46. `b-create-gate` — Create blocked → "გაიარე ვერიფიკაცია". — gate; Back returns.
47. `c-myact-host` — My activities · "ვაორგანიზებ": each activity → "N მოთხოვნა ›". — organizer hub.
48. `create` — Create activity form (+ mandatory description). — → `published`.
49. `create-error` — Create form validation: description required, publish disabled. — error state of `create`.
50. `published` — Published ✓ dialog → share / view. — modal.
51. `manage` — Manage requests (per-activity): approve/reject + no-show history. — from `c-myact-host`.
52. `manage-after` — Manage after approve: confirmed row + "დააბრუნე" undo + counter 5/6. — post-action state of `manage`.

### F8 · Chats

53. `b-chats` — Chats empty (not in any group yet) + "დაათვალიერე აღმოჩენა". — **empty STATE of Chats** (no dead-end ✓). **→ same screen as `chats` empty (see §3).**
54. `chats` — Chats list (has chats). — populated state.
55. `chat` — Group chat: messages only; SOS top-right; open 3 days. — from `chats`/`confirmed`.
56. `chat-closed` — Group chat closed after 3 days (read-only). — closed state of `chat` (locked #6).

### F9 · Notifications

57. `b-notifications` — Notifications, unverified (few; welcome + verify nudge). — **STATE-VARIANT (lite).** **→ subset of `notifications` (see §3).**
58. `notifications` — Notifications full: status / cancel (→ alternatives) / rate reminder, grouped by day. — populated state.

### F10 · Profile & Settings

59. `b-profile` — Profile, unverified: prominent "გაიარე ვერიფიკაცია". — **STATE-VARIANT (unverified).**
60. `profile` — Profile, verified: badges + dual history + my private participation history. — **VARIANT (verified).** Gear → `settings`.
61. `settings` — Settings (language · women-only conditional · notifications · rules · sign-out). — identical across B/C; gear from either profile.

### F11 · Safety / SOS · Share my plan (cross-cutting T&S layer + destructive confirms)

62. `sos-confirm` — SOS confirm dialog → "დარეკე 112-ს და შეატყობინე ჯგუფს". — from `chat`/`activity-joined`.
63. `sos-active` — SOS activated: calling 112 + location sent + "გაუქმება — ცრუ განგაში". — result of `sos-confirm` (no dead-end ✓).
64. `share-plan` — Share my plan: pick trusted contact → send. — modal from `activity-joined`.
65. `share-plan-sent` — Share my plan sent (toast on day-of screen). — result of `share-plan`.
66. `block-confirm` — Block confirmation (destructive, from `report`). — confirm dialog for F3's block action.

---

## 3. Dedupe list — which ids to MERGE and how

The state-split forced near-identical screens to be duplicated. Recommended consolidations (collapse the STATE dimension → one screen + a gating annotation, OR keep variants adjacent under one caption):

| Keep (canonical) | Merge / fold in | How |
|---|---|---|
| **`a-home`** (Home) | **`b-home`** | **Near-identical** (feed body byte-for-byte same; only tab-bar "ანგარიში" target differs: anon → sign-in wall, authed → profile). Collapse to **one "Home"** with a note: *"ანონიმური: ანგარიში→შესვლა; ავტორიზებული: ანგარიში→პროფილი."* Saves 1 full duplicate. |
| **`member`** (member modal) | **`c-member`** | **Duplicate** — same component, different sample data (Ana vs Nino+organizer badge). Keep **one** "წევრის პროფილი" modal; show the organizer-badge as a content variant, not a second screen. Saves 1. |
| **`c-activity`** (group, verified) | fold gate-note into **`b-activity-group`** | `b-activity-group` and `c-activity` are the **same group-activity page**; the only delta is the sticky CTA ("გაიარე ვერიფიკაცია" + gate note vs "შემოერთების მოთხოვნა"). Keep both **adjacent** as gating-variants of one "Group activity" screen, annotated; do **not** scatter them across B and C. (Merge optional — at minimum co-locate.) |
| **`chats`** (Chats list) | **`b-chats`** | `b-chats` is the **empty state** of the same Chats screen. Keep one Chats screen with populated + empty states adjacent. The unverified/verified distinction is irrelevant here — both can be empty. Saves the artificial B-vs-C split. |
| **`notifications`** (full) | **`b-notifications`** | `b-notifications` is a **lighter early-state** of the same screen (welcome + verify nudge). Keep one Notifications screen; show "few items" as an early state adjacent to the full list. |
| **`b-myact`** (My-activities unverified) | reconcile with **`c-myact`** (joining-empty) + **`c-myact-host`** | All three are the **same "ჩემი აქტივობები" screen** with the `ვუერთდები / ვაორგანიზებ` tabs. `b-myact` = unverified empty; `c-myact` = joining with requests; `c-myact-host` = organizing. Collapse to **one screen with two tabs and per-tab states** (empty / populated / unverified-gated create button). Currently it is duplicated 3× across B and C. Biggest single dedupe win. |

**Net:** at least **5 hard duplicates to merge** (`b-home`, `c-member`, `b-chats`, `b-notifications`, and one of the `b-myact`/`c-myact`/`c-myact-host` trio), plus **2 co-locate-as-variants** pairs (`b-activity-group`↔`c-activity`; the My-activities trio collapses further). After merge the document drops from 66 frames to roughly **59–60 frames** while covering identical functionality, organized by flow.

---

## 4. Navigation completeness pass (forward CTA + back path)

Traced every screen for: forward CTA to next step, back/return path, and actions that lead nowhere. The wireframe is unusually complete on no-dead-ends (rejection/cancel/full/offline all carry alternatives — locked #3 honored). Remaining gaps:

### Nav gaps — forward (screen with a CTA that has no destination screen, or no forward action)

| Screen id | Gap | Fix (missing link / screen) |
|---|---|---|
| `a-attendees` | Topbar back `‹` present, but **no explicit return target named**; rows → `member` (OK). The list is reachable from `a-activity` "ნახე ყველა →" but the *authed/day-of* "ნახე ყველა →" (`activity-joined`, `c-activity`) also point here with no separate authed attendees screen. | Acceptable (one shared screen). Just annotate that `a-attendees` is the single "ვინ მიდის" target for all activity variants. No new screen needed. |
| `report` | Lists "გასაჩივრება" and "დაბლოკვა" as rows. **"გასაჩივრება" (flag) has no destination** — only "დაბლოკვა" wires to `block-confirm`. Selecting "report/flag" currently leads nowhere. | **Missing screen:** a *report-reason* sheet + a *report-submitted* confirmation (flag flow). Add `report-reason` → `report-sent`. (Block flow is complete via `block-confirm`.) |
| `share-plan-sent` | Toast on day-of, but it is a **separate static frame** of `activity-joined`; fine as an illustration, but there is **no "manage/stop sharing" path** once a plan is shared. | Minor. Optional: a "stop sharing" affordance on `activity-joined` after a plan is active. Not blocking for v1. |
| `published` | "გაზიარება" (share) and "ნახვა" (view). "ნახვა" should open the just-created activity — **no organizer-view-of-own-open-activity screen exists** (only group/open *attendee* detail). | Reuse `c-activity` as the view target; annotate. Or add `activity-mine` (organizer's own detail). Low priority — reuse is acceptable. |
| `verify-fail` | "ხელახლა ცდა" (retry) and "დახმარება" (help). **"დახმარება" (help) has no destination screen.** | **Missing screen (low priority):** a help/contact screen, or wire "დახმარება" to an existing rules/support entry in `settings`. |
| `sos-active` | "გაუქმება — ცრუ განგაში" (cancel false alarm). **No post-cancel confirmation/return** — where does it land? | Annotate: returns to `chat`/`activity-joined`. No new screen, but add the return note (currently ambiguous). |

### Nav gaps — backward (no back button / unclear return)

| Screen id | Gap | Fix |
|---|---|---|
| `signup-success` | Pop-up with "გაიარე ვერიფიკაცია" / "მოგვიანებით". **No close/back `✕`** in the success statebox; "მოგვიანებით" is the only escape. | Acceptable (modal dismiss = "მოგვიანებით"). Confirm "მოგვიანებით" lands on Home (`b-home`). Annotate target. |
| `verify-success` | Only "აღმოჩენაზე გადასვლა". No back — **correct** (terminal success → Home). | No fix. (Listed for completeness.) |
| `home-loading` / `home-offline` / `home-empty` | These are Home states; tab-bar present (good). `home-loading` has **no back** — correct (it's the tab root). | No fix. |
| `map` / `map-denied` | Top-left `‹` = "სიაში დაბრუნება" (back to list/Home). OK. | No fix — verify the `‹` consistently returns to the Home that launched the map. |
| `settings` | Topbar `‹` back. "ანგარიშიდან გასვლა" (sign-out) row — **no confirm dialog and no destination** (sign-out → which screen?). | **Missing:** a sign-out confirmation + landing on anonymous `a-home`. Add `signout-confirm` (or at least annotate the landing). |
| `chat` / `chat-closed` | `‹` back to `chats`. OK. | No fix. |
| `cover` | Modal `✕` closes to `c-activity`; "მოთხოვნის გაგზავნა" → should land on `waiting` (or `c-myact`). **The success destination is not drawn** — `cover` "send" has no explicit next frame. | Annotate/wire: `cover` send → `waiting`. (Both screens exist; the link is the gap.) |

### Flow-link gaps (a flow step exists but the entry/exit edge is missing)

| Edge | Status | Fix |
|---|---|---|
| `c-activity` → `cover` → `waiting` | `cover` exists; `waiting` exists; **`cover` → `waiting` edge not shown.** | Wire send → `waiting`. |
| `signup-success` → `v1` | "გაიარე ვერიფიკაცია" should start verification at `v1`. | Annotate target = `v1`. |
| `b-create-gate` / `b-activity-group` → `v1` … → `verify-success` → back to the gated action | After verification, user should **return to the action they were blocked on** (join / create), not just generic Home. `verify-success` only offers "აღმოჩენაზე გადასვლა". | Note the deep-link-back intent (post-verify resume). For wireframe: at least state it; full resume is a build concern. |
| `confirmed` / `activity-joined` → `chat` | "ჯგუფური ჩატის გახსნა" appears on both; target = `chat`. Edge fine. | Confirm both buttons target `chat`. |

---

## 5. Summary of what changes

- **From 5 STATE sections → 11 FLOW sections**, top-to-bottom in the order a user lives them (Discovery → Activity → People → Auth → Verify → Join/Status/Day-of/Rate → Organize → Chats → Notifications → Profile → Safety).
- **State collapsed:** anon/unverified/verified copies of Home, Activity, My-activities, Chats, Notifications, Profile, Member-modal now sit **adjacent as variants with a gating note**, not in separate sections.
- **≥5 hard duplicates merged** (down to ~59–60 frames) + 2 co-locate pairs.
- **No locked decision touched.** No-dead-end principle is already strong; the few real gaps are the **report/flag flow (no destination)**, **sign-out (no confirm/landing)**, **`cover`→`waiting` edge**, and **`verify-fail` help link**.
