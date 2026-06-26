# Impeccable · HARDEN — Gasvla v7 wireframe (flag-only, adversarial)

Target: `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html` — v7, 68 screens, 11 flows (F1–F11).
Method: `~/.claude/skills/impeccable/reference/harden.md`. Ground: `PRODUCT.md`, `DESIGN.md`.
Mode: **FLAG-ONLY** — nothing edited. RTL = N/A (GEO/ENG only, both LTR).
Verification: layout measured live in-browser via `getBoundingClientRect` / `scrollWidth` (grounding rule #4); the file itself was not modified. Values cited below are measured, not assumed.

## Verdict & severity counts

State coverage and the "no dead end" principle are genuinely strong: every flow that can fail has an error/empty/loading/permission state, and numeric rows wrap instead of spilling. The residual risk is almost entirely **i18n + text-overflow in the few `white-space:nowrap` contexts**, plus a couple of genuinely-missing states.

| Severity | Count | What |
|---|---|---|
| P0 | 0 | — |
| P1 | 1 | Category tabs (`.ttabs`) clip text — the one place text is silently lost |
| P2 | 4 | Unbounded feed-card title height; filter `.field`/dropdowns fixed-string only; no "host roster too long" / large-roster state; offline state assumes empty (no cached-content variant shown) |
| P3 | 5 | 2-line header titles, 2-line roster names, tabbar EN labels, member-profile review text overflow, `.search` placeholder EN swing |

Single worst i18n risk: **the `.ttabs` category strip clips (`overflow:hidden`, `white-space:nowrap`) — 26px already lost the moment any label lengthens.**

---

## The structural root cause (read first)

The whole sheet has **zero** `text-overflow`, `-webkit-line-clamp`, or `min-width:0` declarations (grep-confirmed) and only **two** `white-space:nowrap` rules — `.chip` (L58) and `.ttab` (L61). Consequence:

- **Everywhere text can wrap, it wraps** instead of truncating or colliding. So long titles/names/addresses degrade by *growing vertically / going multi-line in single-line slots*, not by horizontal spill. Measured: a 55-char title → 3 lines / 45px; a 45-char roster name → 2 lines; both stay inside their box (`row_overflow_px = 0`).
- **The two `nowrap` contexts are the only places text is genuinely lost** — and one of them (`.ttabs`) also has `overflow:hidden` with no horizontal scroll, so the loss is silent.

This is acceptable for a *wireframe* (intent is legible). The carry-forward note (L118) already lists "overflow tokens, pluralization" as build-tier. The findings below are the spots where the wireframe should still *show the intended behavior* so the build doesn't guess.

---

## 1 · i18n / bilingual (GEO ↔ EN)

### P1 — Category tab strip clips; cannot wrap, cannot scroll · F1
`#home` `.ttabs` (L134), rule L60–62. Five tabs (`ყველა / ლაშქრობა / სპორტი / მუსიკა / ღვინო`) already consume ~274px of the 300px frame. **Measured: `scrollWidth − clientWidth = 26px` already clipped**, with `overflow:hidden` (no scrollbar) and `.ttab{white-space:nowrap}` (no wrap). Any lengthening loses text invisibly:
- Longer real Georgian categories — `საფეხმავლო ტურები`, `ფოტოგრაფია`, `კულტურა` — fall off the right edge.
- EN mode (`Hiking / Sports / Music / Wine / Photography`) is wider still.
- Longest single Georgian word stress: `ექსკურსიები`, `ღონისძიებები` overflow a single tab.

This is the **worst i18n risk in the file**: it is the only element that combines fixed-typeface `nowrap` *and* a clipping container *and* a count that realistically grows (categories are content, not chrome). Wireframe should show a horizontally-scrollable rail (fade/peek on the right edge) or a "+N / more" affordance, so the build doesn't ship a strip that eats categories.

### P2 — Filter sheet uses fixed-string `.field` rows that won't reflow · F1
`#filter` (L208–222): `მდებარეობა → თბილისი ▾`, `კატეგორია`-style dropdowns are single-line `.field`s. In EN ("Tbilisi", "Any distance", "This weekend") and for long Georgian place names (`ბაკურიანი-დიდველი`, `სტეფანწმინდა`) the value + `▾` has no truncation. Lower stakes than tabs (these are value displays, not lost navigation), but flag the long-value behavior. Same pattern: create-form `კატეგორია → სპორტი ▾` (L949) and settings `ენა → ქართული ▾` (L1189).

### P3 — String-length swings that wrap gracefully but should be shown
- **Header titles** (`.topbar .t`, L31): fixed-size 13px between flanking icons. Measured: a longer title (e.g. `ჯგუფური ჩატი — სამთო ლაშქრობა`) wraps to **2 lines** rather than colliding with `‹`/`SOS` (`title_overlaps_sos = 0`). Acceptable, but a 2-line title in a topbar reads as broken. Today all header strings are fixed labels (`აქტივობა`, `ვერიფიკაცია`, `მოთხოვნების მართვა`) so risk is low — *as long as the build never injects an activity name into a header.* Worth a one-line note to that effect.
- **Tabbar 5 labels** (L143 etc.): EN `Discover / Mine / Notifications / Chats / Account`. Measured: "Notifications" does **not** overflow its flex cell (7.5px font, cell h stable 29px) — fine.
- **SOS action button** `#sos-confirm` (L1232): GEO `დარეკე 112-ს და შეატყობინე ჯგუფს` and EN `Call 112 and notify the group` both wrap to a 2-line, 44px button — `.btn` is padding-sized with no `nowrap`, so it grows cleanly. Fine, no action.
- **`.search` placeholder** (L53): `მოძებნე აქტივობა` ↔ `Search activities` — single-line pill, no overflow guard, but slack is ample. P3.

---

## 2 · State coverage (68 screens / 11 flows) — genuinely-missing only

Coverage is strong. Existing: feed empty/offline/loading/skeleton, search empty/results/focus, map denied, login error, signup success, verify processing/error/fail/success, rejected/cancelled/full, report reason/sent, chat closed/empty, signout confirm, SOS confirm/active, share-plan sent, block confirm, create validation, close-out gate. The following are the real gaps:

### P2 — No "large roster" / "roster too long to confirm" state · F3 / F7
`#a-attendees` (L411) and `#rate-host` (L921) list 3–5 members. `.scroll{overflow:hidden}` (L29). **Measured: with 45 members, 1652px of content is clipped with no scrollbar** (`scroll_overflow_style = "hidden"`). For a wireframe the static frame is fine, but the *behavior* for a popular activity (a `★4.7` hiking club could have 30–60 attendees) is undefined: no pagination, no "ნახე ყველა → " roster page, no search-within-roster, no count-capped "+N more". The close-out roster (`#rate-host`) is the sharper case — an organizer must toggle "მოვიდა/არ მოვიდა" for *every* member to close the activity (Case-5 gate); with 40 members on a non-scrolling sheet that flow is unspecified. Add a long-roster variant (scroll affordance + sticky submit, or paginated roster).

### P2 — Offline state shows only the empty/error variant, not the cached-content path · F1
`#home-offline` (L194) is a full-screen error ("აქტივობები ვერ ჩაიტვირთა") with a `ბოლოს ნანახის ნახვა (ქეში)` link. The caption (L193) promises "ქეშირებული გზა ღიაა (ჩიხის გარეშე)", but there is **no screen showing the feed populated from cache with an offline banner** — i.e. the actual "you're offline but here's what we have" experience. Today offline = blank wall + a link. For a discovery-first product whose lead value is browsing, the degraded-but-usable offline feed is the state that matters and it isn't drawn. (Distinct from the error state, which is correctly present.)

### Considered and NOT flagged (coverage is adequate)
- Generic 500 / 401 / 403 / 429: a B/W wireframe needn't enumerate HTTP codes; the present "ვერ ჩაიტვირთა + ხელახლა" + "შესვლის კედელი" (401-equivalent) cover the user-visible buckets. Not material.
- SOS "112 connection failed" outcome: `#sos-active` shows the in-progress `112-თან დაკავშირება…`; a failure terminal state would be nice but SOS is a phone-dial handoff, so the wireframe boundary is defensible. Not flagged.
- Share-my-plan "no saved contacts yet" empty: `#share-plan` (L1255) has a `+ ახალი კონტაქტის დამატება` row, so the zero-contact path is implicitly covered. Borderline; not flagged.
- Map "0 pins but location granted" (vs. the denied state at `#map-denied`): the feed-empty state covers "nothing here"; map-empty-but-located is a minor duplicate. Not flagged.

---

## 3 · Text overflow (titles / names / addresses)

### P2 — Feed-card title has no clamp → unbounded card height · F1
`.ecard .eti` (L64) + sits in `.r2{justify-content:space-between}` with the `.tag` (L136). **Measured** with `ღამის ლაშქრობა მთაწმინდის ფერდობზე ვარსკვლავების ცქერით` (55 chars): title → **3 lines (45px)**, the `ჯგუფური` tag **wrapped below it** (`tag dropped 16px`), card height **ballooned to 225px** (vs ~150px baseline). No `line-clamp:2`. External TKT.ge titles are the realistic source of long strings (locked #3/#10 — the feed aggregates external events), so this is not hypothetical. Card stays usable but the feed rhythm breaks and the tag/title relationship inverts. Wireframe should show a 2-line clamp with `…` and keep the tag pinned top-right.

### P3 — Address / org line (`.eorg`) and roster names wrap silently
- `.eorg` (L64, e.g. `3.2 კმ · ლაშქრობის კლუბი · ★4.7`): long org names (`თბილისის ალპური და სამთო-სათხილამურო კლუბი`) wrap; combined with a long title the card grows further. P3.
- `.member .nm` (L49): measured a 45-char hyphenated name → 2 lines, no overlap with the `›` chevron (`flex:1` shrinks the text column). Graceful but multi-line in a single-line row. P3 — note "names need a 1-line ellipsis at build."

---

## 4 · Numeric / boundary — mostly solid (acknowledge)

Measured, no horizontal spill in any of these:
- **Large counts fit:** `1240 მიდის` on a feed card (`going_overflow = 0`) and `ვინ მიდის (1240)` in a header (`att_hdr_overflow = 0`) both wrap/fit. Good.
- **0 / 1 / full attendees:** `0` → open-event "N დაინტერესებულია" path and "ახალი წევრი" marker exist; **full (6/6)** has a dedicated screen `#activity-full` (L389) with a non-dead-end "შემატყობინე გათავისუფლებისას". Solid.
- **Pluralization** (`1 მიდის` vs `12 მიდის`, `1 შედეგი` vs `8 შედეგი`): Georgian plural is regular but the wireframe hard-codes plural-looking strings; already on the carry-forward list (L118). Not re-flagged — build-tier.

The one boundary gap is the **large-roster** case, captured under §2 (P2) because it's a missing *state*, not a row-overflow.

---

## Worst-case ranking (fix order for the build)
1. **P1** — `#home .ttabs` clipping (only place text is silently lost; categories are content and will grow). → scrollable rail + edge fade.
2. **P2** — large/long roster state for `#rate-host` + `#a-attendees` (Case-5 close-out is blocked if the roster doesn't scroll). → scroll affordance / paginated roster.
3. **P2** — feed-card title `line-clamp:2` + pinned tag (external titles are unbounded).
4. **P2** — true "offline with cached feed" screen (the lead value degraded, not blanked).
5. **P3 bundle** — `.eti`/`.nm`/`.eorg`/header 1-line ellipsis + `min-width:0` on flex text columns; bake into the build's overflow tokens.

No P0. The "no dead end" principle (PRODUCT.md §3) holds across every failure screen audited.
