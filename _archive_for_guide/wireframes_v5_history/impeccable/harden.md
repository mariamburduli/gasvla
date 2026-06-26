# Impeccable · HARDEN audit — "Gasvla" (გასვლა)

**Auditor role:** independent, adversarial edge-case hardening. Run BLIND (no Figma review/comment files opened).
**Artifact under audit:** `05_Wireframes/Wireframes_All_Screens_v2.html` (52 grayscale wireframe screens, fixed 300×642 frames).
**Secondary:** `07_UI_Kit/UI_Kit.html` (not the source of breaks; component proxies live in the primary file).
**Date:** 2026-06-18. **Method ref:** `~/.claude/skills/impeccable/reference/harden.md` + product register.

> **Reading note on the artifact's nature.** These are *static layout proxies*. `.frame` is `overflow:hidden`; `.scroll` is **also `overflow:hidden`** (line 27) — so in the proxy nothing actually scrolls; content beyond 642px is silently clipped. That is fine for a wireframe, BUT it means the file cannot *demonstrate* overflow behavior — so every overflow finding below is reasoned from the CSS box model, not from a visible break in this file. The fix target is the **Figma build / hi-fi**, where these become real.

---

## 0. Root-cause CSS facts (these explain ~80% of findings)

Verified by grep across the file:

1. **Zero `@media` queries.** No responsive behavior. Acceptable for a fixed-device wireframe (the frame *is* the device), but stated so hi-fi doesn't inherit the assumption.
2. **Zero `min-width:0` anywhere** (grep count = 0). Every flex row that pairs flexible text with a sibling (tag, icon, badge, switch, count) is structurally unable to shrink the text below its content size — flex items default to `min-width:auto`. **This is the single mechanical root cause of nearly every i18n/overflow break in this report.** Without `min-width:0` on the text child, a long string pushes the sibling out of the frame (clipped, since the frame is `overflow:hidden`) instead of truncating.
3. **No `text-overflow:ellipsis` and no `-webkit-line-clamp` anywhere.** The only `white-space` rules are on `.chip` and `.ttab`, and both are `nowrap` — which makes overflow *worse*, not better (the string can't wrap to a second line and can't ellipsize, so it just runs off-edge).
4. `.scroll{overflow:hidden}` (line 27) — see reading note. In a real build this must be `overflow-y:auto`, and several "missing scroll" risks below depend on it.

**Recommendation that resolves the bulk of section 1–3:** in hi-fi, every text element that shares a flex row with a non-text sibling needs `min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap` (single-line: names, venues, status rows) or `min-width:0` + `-webkit-line-clamp:2` (titles). This is a design-system token decision, not 30 individual fixes.

---

## 1. i18n / bilingual stress  ← HIGHEST-VALUE AREA

**RTL: N/A.** Both supported languages (Georgian default, English secondary) are LTR. No RTL mirroring needed — stated explicitly so it's not silently skipped.

**The core risk is *language switch*, not a hypothetical.** Locked decision #11 + DESIGN.md require a GEO/ENG toggle (it exists: Settings → "ენა · ქართული ▾", line 513). So **every screen below renders in English too**, and the entire UI was laid out at Georgian string widths only. Georgian and English diverge in *both* directions — sometimes EN is longer (compound product phrases), sometimes a single Georgian word is far longer than its EN equivalent. The layout budgeted for neither.

> Worth noting up front: Georgian has **no uppercase**, and `text-transform:uppercase` is FORBIDDEN here (it triggers Mtavruli → tofu). Good news — grep confirms **no `text-transform` anywhere** in the artifact. ✔ That ban is currently respected. Carry it into hi-fi as a locked lint rule.

### P0 / P1 — where the layout actually breaks

| ID | Screen (visible title) | Element | Sev | The break |
|---|---|---|---|---|
| **I-1** | **Filter modal "ფილტრები"** (line 158) | Segmented control "ტიპი": `ყველა / ჯგუფური / ღია ღონისძიება` | **P0** | `.seg` gives each option `flex:1` with **no wrap, no min-width:0, no ellipsis** (line 83). Three options in a ~278px row; the third, "ღია ღონისძიება" (open event), is the longest. In English this becomes **"All / Group / Open event"** — "Open event" is two words that cannot wrap inside a `flex:1` cell, so it either clips mid-word or forces the segmented control to overflow the sheet. A 3-way segmented control with multi-word labels is the most overflow-prone component in the whole kit. **This is the single worst i18n break.** |
| **I-2** | **All home/discovery feeds** (`a-home` 124, `b-home` 339) | Category tabs `.ttabs`: ყველა · ლაშქრობა · სპორტი · მუსიკა · ღვინო | **P1** | `.ttabs` is `overflow:hidden` **without `flex-wrap` and without horizontal scroll** (line 55). The five Georgian category words already nearly fill 300px. "ლაშქრობა" (hiking) and any 6th+ category (the product implies many categories) will push the row past the edge and be **clipped, not scrollable**. In EN ("Hiking/Sports/Music/Wine") it's tighter, but the structural defect is: a horizontally growing tab strip with `overflow:hidden` and no scroll = silent truncation of categories. Must be `overflow-x:auto` + `flex-wrap:nowrap` with momentum scroll. |
| **I-3** | **Tab bar (every screen, 5 items)** | `.tabbar div` labels at **7.5px** (line 63): აღმოაჩინე · ჩემი · შეტყობინებები · ჩატები · ანგარიში | **P1** | "შეტყობინებები" (notifications) is a long Georgian compound; "აღმოაჩინე" (discover) is also long. At `flex:1` over 5 slots (~56px each) with `font-size:7.5px` and **no ellipsis**, these are already at the ragged edge in Georgian. The English equivalents "Notifications" / "Discover" are *also* long and will be the binding constraint. **7.5px is below any legible/accessible floor** (DESIGN.md sets tabbar at 11px — the wireframe's 7.5px is a proxy artifact, but the *label-length* problem is real at 11px too). Risk: wrap to 2 lines (misaligns the bar) or clip. Fix: reserve 2-line height, or switch to icon-only + short labels, and test the longest of {GE,EN} per slot. |
| **I-4** | **Activity detail — anonymous** (`a-activity`, line 194) | Title + tag-cluster flex row: `ლაშქრობა მთაწმინდაზე` next to `<span class="tag">ჯგუფური</span><span class="badge">მხოლოდ ქალებისთვის</span>` | **P0** | This `r2 justify-content:space-between` row puts a flexible title beside **two** chips, the second being **"მხოლოდ ქალებისთვის"** (women-only) — one of the longest semantic labels in the product. With **no `min-width:0` on the title**, the title cannot shrink; the two badges get pushed right and **off the 300px frame** (clipped). In English "Women only" is shorter, so GE is the worst case here. Any realistically long activity title (see T-1) makes this collapse immediately. **Two badges + a title on one line is not survivable at 300px without truncation + wrap.** Badges should wrap to their own line below the title. |
| **I-5** | **Login sheet "შედი სისტემაში, რომ შეუერთდე"** (line 273) | Sheet header `.topbar .t` | **P1** | The header is a full sentence ("Sign in to join") rendered as a 13px bold single line in a `.topbar` that also holds a close ✕. No `min-width:0`/ellipsis on `.t`. In English "Sign in to join the group" is longer and will collide with the ✕. Headers that are sentences (vs. one or two words) are a recurring overflow trap here — see also I-6. |
| **I-6** | **Signup-success** (line 315), **create-gate "აქტივობის შესაქმნელად, ჯერ ვერიფიკაცია უნდა გაიარო"** (line 460), **profile gate** (line 500) | `.statebox .big` long sentences | **P2** | These `.big` strings are full sentences. `.statebox` has fixed padding and the frame clips; long EN translations ("To create an activity, you'll need to verify first") will be taller than the GE and can collide with the buttons below in the no-scroll proxy. Lower severity because `.statebox` text *can* wrap (no nowrap) — the risk is vertical overflow, not horizontal. Validate with real scroll enabled. |
| **I-7** | **Settings "პარამეტრები"** (line 515) | Row "მხოლოდ ქალებისთვის" + helper "ჩანს მხოლოდ ქალის ანგარიშზე" + switch | **P2** | Label + sub-label on the left, `.swt` switch on the right, in a `space-between` row with no `min-width:0`. "მხოლოდ ქალებისთვის" is long; the switch can be pushed. Helper text is fine (it's block), the *label line* is the risk. |
| **I-8** | **Verification step headers** "ნაბიჯი 1/3" etc. + **day-of** "✓ შენ მიდიხარ" | `.statebox`, `.vdots b` | **P3** | "ცოცხალი შემოწმება" (live check, line 410) as a `.livetag` absolutely-positioned at 8px from edge — in EN "Live check" is similar length; low risk but verify the tag doesn't overrun the camera frame. |

**i18n verdict:** the layout is built to **one** language's string widths and pairs flexible text with rigid siblings everywhere without `min-width:0`. The 3-option segmented control (I-1) and the title+double-badge row (I-4) are the two that break first and hardest. Neither is a "long-string-someday" hypothetical — both break with the *shipped* Georgian strings the moment a real title or the EN locale is applied.

---

## 2. State coverage — missing error / empty / loading states (ties to "no dead-ends")

Section D added a solid set of non-happy-path states (verification error/loading, login error, create validation, empty search, filtered feed, SOS/block confirms). Credit where due. But significant gaps remain — each leaves a flow dangling:

### P0 / P1 missing states

| ID | Missing state | Flow it strands | Sev |
|---|---|---|---|
| **S-1** | **Feed/Discovery has NO empty state and NO offline/load-fail state.** `a-home`/`b-home`/`home-filtered` only ever show populated cards. | Discovery is THE lead function and works offline-of-account. If the location/network fails, or a niche filter returns 0 feed results (distinct from the *search* empty state, which exists), the user hits a blank or frozen feed with **no message and no recovery** = silent dead-end on the primary screen. There is a "search — no results" (`search-empty`, line 1022) but **no "feed — no results / can't load"**. | **P0** |
| **S-2** | **No global network-error / offline state for any data screen.** Method ref calls this out explicitly; the app aggregates an **external API (TKT.ge)** per PRODUCT.md. | When the external source is down or slow (a *stated* product dependency — see CLAUDE.md open-issue #5 "TKT.ge fallback plan"), every aggregated card vanishes with no explanation. No retry affordance anywhere in 52 screens. Open #5 is acknowledged in docs but **has no screen**. | **P0** |
| **S-3** | **No loading / skeleton state for the feed, activity detail, map, or chat.** Only verification step 2 has a loader (`v2-processing`, line 968). | First open of a network-fed feed shows… nothing, or a flash. Product register (`product.md`) explicitly wants **skeleton states, not spinners in content**. Missing for the highest-traffic surfaces. | **P1** |
| **S-4** | **Map has no empty / no-pins / location-denied state.** `map` (line 136) always renders 3 pins. | If the user denies location permission (very common on first map open) or pans to an area with 0 activities, there's no "no activities here / enable location" state. Map becomes a dead grid. The "მოძებნე ამ არეალში" pill implies re-query but there's no zero-result answer to it. | **P1** |
| **S-5** | **SOS has a confirm (`sos-confirm`) but NO post-trigger / in-progress / failure state.** | After "დარეკე 112-ს და შეატყობინე ჯგუფს", what does the user see? Did the location send succeed? This is the **highest-stakes T&S action** and its outcome screen is missing. If the share fails silently in an emergency, that's the worst possible dead-end. Needs: "calling… / location sent ✓ / couldn't send location, retry". | **P1** |
| **S-6** | **"Share my plan" has no states at all** — only the trigger button (`activity-joined`, line 661) and an explanatory note. | No contact-picker, no sent-confirmation, no failure. A T&S layer-4 feature reduced to a button. At minimum needs a success ("plan shared with [contact]") and a no-contact-selected empty state. | **P1** |

### P2 missing states

| ID | Missing state | Flow | Sev |
|---|---|---|---|
| **S-7** | **Group chat: no empty-thread, no "chat closed" (post-3-day) state.** `chat` (line 763) shows only an active thread; the note says it stays open 3 days but there's **no rendered read-only/expired state** after it closes. | Locked decision #6. A user returning on day 4 sees… unspecified. Dead-end. | P2 |
| **S-8** | **Signup / login: no loading state, no "email already registered", no field-level validation** (empty name, malformed email, password-mismatch). Only a generic `login-error`. | `signup` (line 289) has a "repeat password" field but **no mismatch error state**. Double-submit not guarded (see N-7). | P2 |
| **S-9** | **Verification step 3 (ID): no upload-in-progress, no OCR-fail / unreadable-document, no file-too-large state.** `v3` (line 421) only shows the empty upload slots. | ID upload can fail; no recovery shown. (It's optional/skippable, which softens it — hence P2 not P1.) | P2 |
| **S-10** | **"Create activity": no date-in-the-past validation, no "0 seats"/seat-bound validation, no submit-in-progress.** Only the "description required" rule is covered (`create-error`). | A user can (per the proxy) publish a past-dated or 0-seat activity. See N-6. | P2 |
| **S-11** | **Notifications & Chats lists: verified-state empty states missing.** B-state has empty chats (`b-chats`) and a thin notifications list, but the **verified** notifications/chats screens (`notifications` 814, `chats` 775) have no empty variant. | A brand-new verified user with no activity sees an undefined screen. | P2 |
| **S-12** | **Organizer "manage requests": no empty-requests state on the detail screen, no "activity full — auto-reject remaining" state, no "request withdrawn by user" state.** `manage` (line 741) only shows pending requests. | When seats hit 6/6 (see N-3), what happens to the remaining pending requests? Undefined. | P2 |

**Top 3 missing states (headline):**
1. **Feed empty / can't-load + global offline-retry** (S-1, S-2) — the lead function has no failure path, and the external-API dependency (TKT.ge) has no fallback screen.
2. **SOS post-trigger outcome** (S-5) — the highest-stakes safety action has no confirmation/failure state.
3. **Map location-denied / no-pins** (S-4) — a core discovery surface dead-ends on the most common first-run permission denial.

---

## 3. Text overflow — components lacking overflow handling

All of these stem from §0.2–0.3 (no `min-width:0`, no ellipsis/clamp). Listed by component so hi-fi can fix once per component.

| ID | Component (class) | Screens | Sev | Failure |
|---|---|---|---|---|
| **T-1** | **`.ecard .eti` (card title)** — line 59, `line-height:1.25`, no clamp | every feed, search, filtered, alternatives | **P1** | Long activity titles (e.g. "ღია მიკროფონის საღამო ჯაზ-კლუბ Crossroads-ში მელომანებისთვის") will run to 3–4 lines unbounded, shoving `ewhen`/`eorg`/`going` down and blowing the card height. Needs `-webkit-line-clamp:2`. Realistic, because aggregated TKT.ge titles are often very long. |
| **T-2** | **`.eorg` distance·org·rating line** — line 59 | every feed card | **P1** | "3.2 კმ · ლაშქრობის კლუბი · ★4.7" packs three data points on one line. A long organizer/club name ("საქართველოს მთამსვლელთა და ლაშქრობის ფედერაცია") with no truncation breaks the line or clips the rating. Needs the org name to be the `min-width:0` ellipsizing segment. |
| **T-3** | **`.member .nm` / `.lrow .nm` / `.req .nm` (person names)** — lines 46, 84 | attendees list, member modal, manage-requests, chats, notifications | **P1** | No truncation on names. A long full name or a non-Georgian name ("გიორგი ალექსანდრე-კონსტანტინე ჯავახიშვილი", or a foreign user "Wolfgang Schmidt-Müller") collides with the trailing badge/chevron/status. Especially in `manage` (line 746) the name shares a row with two action buttons (დადასტურება/უარყოფა) — zero shrink room. |
| **T-4** | **`.member .mt` meta row** — line 46 | attendees, member modal, manage | **P2** | "დადასტურებული · 4.8 · GEO/ENG", or "ახალი წევრი · 2 გამოუცხადებლობა (!)" — multiple tokens, no wrap/ellipsis. Long combinations overflow. The "(!)" no-show marker could get clipped — and that's a T&S-relevant signal. |
| **T-5** | **`.tag` / `.badge`** — lines 88, 44, no `white-space` set | activity detail, cards | **P2** | "მხოლოდ ქალებისთვის" as a `.badge` (line 194) can itself wrap awkwardly or, combined with `.tag` "ჯგუფური", overflow the title row (this is the I-4 break from the badge side). |
| **T-6** | **`.bubble` chat messages** — line 80, `max-width:78%`, no `word-break` | chat | **P2** | `max-width:78%` caps width (good) but there's **no `overflow-wrap:break-word`**. A long unbroken token — a pasted URL or "ффффффффффффффффффф" — will overflow the bubble horizontally and out of the frame. |
| **T-7** | **`.field` / `.ta` placeholder & value text** — lines 36–37 | login, signup, create, verification | **P2** | A long email or a long pasted address in a `.field` with no ellipsis/scroll will overflow the input box. `create` "ადგილი" (place) field is the most likely victim (real Tbilisi addresses are long). |
| **T-8** | **`.topbar .t` screen/sheet titles** — line 29 | manage ("ფრენბურთი ვაკეში" = activity name as title!), all sheets | **P1** | `manage` and `manage-after` use the **activity name** as the centered topbar title (line 744). A long activity name will collide with the back ‹ and the ghost slot, and has no truncation. This is dynamic content in a header built for a 1–2-word static label. |

---

## 4. Numeric / boundary conditions

| ID | Condition | Screen | Sev | Failure |
|---|---|---|---|---|
| **N-1** | **0 attendees** ("ვინ მიდის (0)") | activity detail (a/b/c), day-of | **P1** | Every activity detail hardcodes "ვინ მიდის (12)" + an avatar stack with "+8". A brand-new grassroots activity (Nino just created it) has **0 going**. There is no rendered 0-state for the avatar stack / "who's going" — and "ვინ მიდის (0)" with an empty stack undercuts the product's核心 trust signal ("who's going, free, before request"). Per PRODUCT.md this is the *differentiator*; its empty case is undefined. Also: the `.avmore` "+8" math has no rule for ≤4 attendees (when the stack shouldn't show "+N" at all). |
| **N-2** | **1 vs many (pluralization)** | feeds, attendees, manage, chats | **P1** | "12 მიდის", "9 დაინტერესებულია", "3 მოთხოვნა", "18 შეხვედრა", "ჯგუფური ჩატი (4)". Georgian pluralization differs from English, and the method ref flags hardcoded plurals as a defect. "1 მიდის" / "1 მოთხოვნა" must be handled (Georgian doesn't add a plural suffix the way EN does, but the EN locale needs "1 going" vs "12 going" / "1 request" vs "3 requests"). No evidence of a plural system — these read as concatenated `${n} + word`. EN locale will produce "1 people going". |
| **N-3** | **Activity FULL (no seats left)** | activity detail, manage, create | **P1** | `manage` shows "4/6", `c-myact-host` shows "4/6"/"2/4". **There is no full-state (6/6) anywhere**: no "no seats left" on the detail CTA (the "გაწევრიანების მოთხოვნა" button stays active), no auto-disable, no waitlist, and `manage` has no "activity full" handling for the still-pending requests (→ S-12). A user can request to join a full activity → guaranteed rejection → dead-end the product explicitly tries to avoid. |
| **N-4** | **Large counts (999+)** | feed "N მიდის", attendees "(12)", notifications | **P2** | A popular open event ("9 დაინტერესებულია") could be 2,400 interested. `.going b` and `.avmore` ("+8") have fixed small widths; "+1240" or "2.4k მიდის" will overflow the pill/stack. No "1.2k" abbreviation rule. The map `.pbadge` ("14") similarly has no cap — a cluster badge of "1240" overflows its 1px-bordered pill (line 68). |
| **N-5** | **Group with 1 member / organizer-only** | activity detail, attendees, chat | **P2** | Attendees list and avatar stack assume several people. A just-created group is **organizer-only (1 member)**. "ვინ მიდის (1)" with a single avatar and the chat "ჯგუფური ჩატი (1)" are undefined edge renders. |
| **N-6** | **Free vs priced + price source** | feed, detail, alternatives | **P2** | Cards mix "უფასო" (free) and "₾" (`rejected` line 635, `cancelled` line 681). Locked #10: price is **informational only**, two sources (external API vs group-estimated). The "₾" with **no amount** is ambiguous — is it "priced, see source" or a missing value? And the group "ხარჯი: ჯგუფი ერთად აფასებს" (cost: group estimates together) vs an external fixed price aren't visually distinguished on the *card* (only in detail). Boundary: an external event with a price *range* or "sold out at source" has no representation. |
| **N-7** | **Concurrent / double-submit** | login, signup, join-request (`cover`), create, manage approve | **P2** | No disabled/loading state on any submit button (`btn solid block`). Rapid double-tap on "მოთხოვნის გაგზავნა" (line 566) or "დადასტურება" (manage) → duplicate request / double-confirm / over-seat. Method ref explicitly: "disable button while loading." None do. |
| **N-8** | **Very long duration / multi-day** | detail "3 საათი", day-of | **P3** | Duration hardcoded "3 საათი". A multi-day hike ("2 დღე") or all-day event has no format; the meta line "ხვალ · 10:00 · 3 საათი · ხარჯი…" is already long (T-2-adjacent) and a longer duration string tips it over. |
| **N-9** | **No-show count boundary** | manage, member modal | **P3** | "2 გამოუცხადებლობა (!)" — fine; but "0 გამოუცხადებლობა" is shown verbosely too. A user with a very high no-show count, or the threshold at which "(!)" appears, is unspecified. Minor, but it's a T&S signal worth defining. |

---

## 5. Cross-cutting / accessibility-resilience notes (mark, don't silently pass)

- **DEFER TO HI-FI (color/contrast):** grayscale proxy — all semantic-color contrast (pending/confirmed/rejected/SOS/women-only/verified ≥3:1 non-text, body ≥4.5:1) is unverifiable here. DESIGN.md specifies the OKLCH values; must be re-checked at hi-fi against WCAG 2.1 AA. **Not passed — deferred.**
- **Touch targets:** wireframe `.ic` is 26×24px, `.sos` 24px tall, `.swt` 17px, tabbar dots 18px — all **below the 44px floor** PRODUCT.md mandates. Acknowledged in PRODUCT.md as a known wireframe gap ("hit-area გასაზრდელი, პრიორ.: SOS → topbar → tabbar"). Re-state as a hi-fi blocker: **SOS especially** must hit 44px — it's the emergency control. P1 at hi-fi.
- **Color-only status:** several status signals risk being color-only at hi-fi (the `.badge` "მოლოდინში/დადასტურებული/უარყოფილი" in `c-myact` are identical grayscale pills here — at hi-fi they must differ by **icon + shape**, not just color, per PRODUCT.md color-blind rule). DEFER but flag: confirm each status badge carries a non-color cue.
- **`prefers-reduced-motion`:** DESIGN.md requires motion alternatives; the spinner (`.spinner`) and any transitions need the reduced-motion fallback. Not testable in static proxy — DEFER, but ensure it's in the hi-fi component spec.
- **Reachability / no-scroll proxy caveat:** because `.scroll` is `overflow:hidden`, several screens with stacked content + a `.sticky` footer (e.g. `a-activity`, `activity-joined`, `rate`) may have content that's unreachable on a small device once real strings/translations expand. Verify `overflow-y:auto` is set and the sticky footer never occludes the last actionable row in hi-fi.

---

## Severity tally

| Severity | Count | IDs |
|---|---|---|
| **P0** | **4** | I-1, I-4, S-1, S-2 |
| **P1** | **17** | I-2, I-3, I-5, S-3, S-4, S-5, S-6, T-1, T-2, T-3, T-8, N-1, N-2, N-3 + (hi-fi escalations: touch-target SOS, feed-skeleton) |
| **P2** | **18** | I-6, I-7, S-7, S-8, S-9, S-10, S-11, S-12, T-4, T-5, T-6, T-7, N-4, N-5, N-6, N-7 |
| **P3** | **4** | I-8, N-8, N-9 + reduced-motion defer |

(Core P0/P1/P2/P3 distinct findings: **4 / 14 / 16 / 3**; the P1 line above folds in 3 hi-fi escalations.)

## Single most important fix

Add `min-width:0` + ellipsis/line-clamp to every text element sharing a flex row with a non-text sibling, as **design-system tokens** (one fix, system-wide). This alone neutralizes I-2/I-4/I-5/I-7/T-1..T-8. Then resolve the **3-option segmented control** (I-1) by allowing 2-line labels or switching "ღია ღონისძიება"/"Open event" to a shorter token — it is the worst single i18n break and won't survive either locale.

## What's genuinely solid (so it isn't lost)

Section D is a real strength: verification error + processing, login error, create-validation, empty-search, filtered-feed-with-removable-chips, SOS-confirm, block-confirm, and manage-after-undo all exist and respect "no dead-end" (rejected/cancelled both end in 2–3 alternatives — locked #3 honored). `text-transform:uppercase` is absent (Georgian-safe). The gaps are at the *system edges* (network/empty/full/0, post-action outcomes for SOS & Share-my-plan), not the happy path.
