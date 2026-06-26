---
target: Gasvla v7 wireframe (68 screens, F1–F11)
total_score: 32
p0_count: 0
p1_count: 2
timestamp: 2026-06-18T22-48-23Z
slug: wireframes-all-screens-html
---
---
target: Gasvla v7 wireframe (68 screens, F1–F11) — Wireframes_All_Screens.html
method: impeccable / critique (flag-only)
date: 2026-06-19
fidelity: grayscale low-fi (color/theming/contrast → DEFER TO HI-FI)
total_score: 32/40
verdict: Ready for hi-fi — YES, with 2 structural conditions
---

# გასვლა — v7 wireframe critique (flag-only, pre-sign-off)

Single Impeccable method run: **critique**. Target = `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html` (v7, 68 screens, organized by 11 user flows F1–F11, grayscale low-fi, GEO-default). This is a near-final wireframe heading for sign-off, so the lens is **"what still blocks a confident 'wireframes are done' verdict"** — not re-litigating resolved decisions. Flag-only: no edits made.

Two independent assessments were run and synthesized: **A** = design-director review (read every line of all 68 frames + PRODUCT.md + DESIGN.md); **B** = deterministic detector (`detect.mjs`) on the markup. Browser-overlay injection was not run (the deliverable is a static multi-frame catalog file, not a single live surface) — fallback signal noted under Anti-Patterns.

---

## Anti-Patterns Verdict (AI-slop)

**STRUCTURAL: PASS.** Color/aesthetics → **DEFER TO HI-FI** (DESIGN.md tokens not yet applied; this is intentionally grayscale).

**LLM assessment.** This does not read as machine-generated boilerplate at the structure tier. Three concrete tells *against* slop:
- **Domain-specific IA a generic template never produces.** The member profile (`#member`) deliberately *hides* personal attendance history from others ("პირადი მონაწილეობის ისტორია სხვას არ უჩანს", line 439); the no-show counter is surfaced exactly at the organizer's decision point (`#manage`, `#rate-host`); the **close-out gate** (`#create-gate-closeout`) blocks creating activity #2 until activity #1 is rated. That is real product logic, the opposite of filler.
- **The two-persona tension is visible in layout.** Sandro's open page (`#b-activity-open`) ends in a low-commitment outline CTA "მაინტერესებს" + "სტატუსი არასავალდებულოა"; Tekla's group page (`#c-activity`) ends in a solid "შემოერთების მოთხოვნა". Same template, deliberately different terminal CTA — slop reuses one CTA everywhere.
- **No-dead-end is honored systematically** (see Emotional Journey).

**One reservation (not a fail):** F2 has *five near-identical frames* (`#a-activity`, `#b-activity-open`, `#b-activity-group`, `#c-activity`, `#activity-full`) differing only in sticky CTA + gate note — the caption admits it ("სხვაობა მხოლოდ sticky CTA-ში და gate-შენიშვნაში", line 306). Defensible for a *wireframe* (it documents gating states). It is the one place a reviewer could call "same screen ×5". Watch-item for hi-fi: build one Figma component with a CTA variant, not five frames.

**Deterministic scan** (`detect.mjs --json`, exit=findings): **2 warnings**, both substantially **false positives at this tier**:
1. `single-font` (line 10) — "only Noto Sans Georgian used". This is a **locked decision**, not a defect: DESIGN.md §Typography mandates one family ("ერთი ოჯახი: Noto Sans Georgian"); pairing a Latin display font is wrong for a Georgian-default product, and the detector's "pair a display font" advice doesn't apply. **Dismiss.**
2. `em-dash-overuse` (186 em-dashes) — the detector counts the **whole file**, but the overwhelming majority are in (a) the grayscale wireframe's own annotation/caption layer (`.cap`, `.statesub`, changelog) and (b) Georgian "·"-style separators in meta rows — not shipped UI prose. A handful *do* sit in UI copy (e.g. "ნინო — და" contact label, "არ მოვიდა — შეფასება გამოირთო"), which is idiomatic Georgian dash use, not AI cadence. **Mostly false positive**; the only real-world action is a light copy pass at hi-fi to confirm no body-microcopy string overuses dashes. Not a wireframe blocker.

**Visual overlays:** not available. Target is a static catalog of 68 stacked frames rather than one navigable surface, so live-server + `detect.js` injection was skipped; no user-visible overlay exists for this run. Fallback = the CLI scan above. This does not weaken the structural verdict (the markup was read in full, line by line).

---

## Design Health Score — Nielsen 10 heuristics

| # | Heuristic | Score | Key issue (cited) |
|---|-----------|-------|-------------------|
| 1 | Visibility of System Status | **4** | n/a — solid. `#waiting` spinner; `#v2-processing` "მოწმდება…"; status badges in `#c-myact`; `#sos-active` two-line progress (მდებარეობა გაეგზავნა ✓ / 112-თან დაკავშირება ⟳). Exemplary. |
| 2 | Match System / Real World | **4** | n/a — solid. Plain Georgian throughout, zero jargon ("ვინ მიდის", "როგორ ჩაიარა?", "ჯერ დახურე წინა აქტივობა"). |
| 3 | User Control & Freedom | **3** | Good: every modal has ✕; `#manage-after` "↩ დააბრუნე" undo; SOS "ცრუ განგაში". **Gap:** `#rate-host` "დახურვა და გაგზავნა" writes no-show strikes onto real profiles + gates the next action — irreversible — with **no confirm and no undo**. |
| 4 | Consistency & Standards | **3** | Mostly consistent. Dismiss icon drifts: `✕` on most modals but `#report-reason` (line 467) shows **both `‹` and `✕`** in one topbar with no stated behavioral difference; status pages use `‹`. v7 changelog claims "ყველა modal-ს ✕" but it isn't uniform. |
| 5 | Error Prevention | **3** | Strong: `#create-error` blocks publish on empty აღწერა; `#v1-error` disables confirm + timer; close-out gate prevents orphaned activities. **Gap:** the destructive `#rate-host` toggle has no guard; `#signup` shows no inline password-match rule. |
| 6 | Recognition Rather Than Recall | **3** | Good: `#cover` re-shows the activity card inside the join sheet; `#create-gate-closeout` names the exact blocker ("ფრენბურთი ვაკეში · გასულ ოთხშაბათს"). **Gap:** after `#share-plan-sent` toast, `#activity-joined` shows the same "Share my plan" button — no persistent "plan is live" marker, so a returning user must recall whether they sent it. |
| 7 | Flexibility & Efficiency | **3** | Reasonable for MVP. Search has recents + frequent + suggestions (`#search`). No "remember trusted contact", no bulk "confirm all" for the organizer. Acceptable at v1; flagged. |
| 8 | Aesthetic & Minimalist | **3** | `#filter` exposes **6 control groups** at once; `#rate` stacks 4 distinct rating blocks on one scroll. Dense but chunked by dividers. |
| 9 | Error Recovery | **4** | n/a — solid. Every error is plain-language, blame-free, actionable: `#login-error`, `#v2-error` ("სცადე უკეთეს განათებაში"), `#verify-fail` ("გამოტოვე ID და მოგვიანებით დაასრულე"). Best-in-class for this tier. |
| 10 | Help & Documentation | **2** | Thin. "საზოგადოების წესები" appears in `#settings`/`#verify-fail`, but there is **no pre-verification explainer** ("რას მოიცავს ვერიფიკაცია / რატომ ID") before `#v1`, and no help entry from the feed. Trust & Safety is the product's differentiator yet has near-zero in-context help. Weakest heuristic. |
| **Total** | | **32/40** | **Good** (top of the realistic 20–32 band) |

Honest read: earns the 32 on status-visibility, error-recovery copy, and no-dead-end discipline. Held back by one unguarded destructive action (H3/H5), minor dismiss-icon inconsistency (H4), the share-plan recall gap (H6), and almost no contextual help around the very feature the product is differentiated on (H10).

---

## Cognitive Load — 8-item checklist

**Failures: 2 hard + 1 soft.** (0–1 = low / 2–3 = moderate / 4+ = critical → this sits at **moderate**.)

| Item | Pass? | Evidence |
|---|---|---|
| Single focus | **SOFT FAIL** | `#activity-joined` day-of presents 3 co-equal CTAs (Share my plan / მისამართი-რუკა / ჯგუფური ჩატი) + SOS + attendee stack + note — no single primary. |
| Chunking ≤4 | **FAIL** | `#filter` = 6 groups; `#rate` = 4 rating blocks in one submit. |
| Grouping | **PASS** | Good `.divider` / `.kv` / section-label use; `#create` explicitly sectioned (D28). |
| Visual hierarchy | **DEFER TO HI-FI (partial)** | At grayscale tier, solid-vs-outline CTA (`#confirmed`: solid chat vs outline "აქტივობის ნახვა") establishes primary/secondary structurally — adequate for wireframe; full hierarchy is a hi-fi concern. |
| One thing at a time | **PASS** | Verification correctly split `#v1`→`#v1-sms`→`#v2`→`#v3`→`#v3-back`; join chain sequential. Strong. |
| Minimal choices ≤4 | **FAIL** (decision points) | see below |
| Working memory | **PASS** | `#cover` reshows activity; `#create-gate-closeout` names the blocker; status carries into "ჩემი აქტივობები". (One miss = share-plan state, H6.) |
| Progressive disclosure | **PASS** | "მეტის ნახვა" on description; "ნახე ყველა →" on attendees/reviews; ID step optional/skippable; women-only gender prompt deferred to first use. Genuinely well done. |

**Decision points with >4 visible options:**
1. **`#filter` — 6 control groups** (ტიპი / მდებარეობა / მანძილი / ფასი / დრო / მხოლოდ ქალებისთვის) visible at once. Worst offender; it is Sandro's most-used non-feed surface.
2. **`#home` feed header** — search + filter + 5 category tabs (ყველა / ლაშქრობა / სპორტი / მუსიკა / ღვინო) + map pill ≈ 8 controls before the first card. Soft flag (tabs are scannable) but above the ≤4 guideline.
3. **`#rate`** — 5-star organizer + comment + 5-star activity + N member toggles = 4+ independent decisions in one submit (dividers mitigate).

---

## Emotional Journey

**The "no dead-end" principle is the wireframe's signature achievement** and it holds systematically: `#rejected`, `#cancelled`, `#home-empty`, `#search-empty`, `#map-denied`, `#activity-full`, `#home-offline` all terminate in alternatives or a recovery path — never a wall. Directly satisfies locked principle #3.

**Peak-end:**
- **Tekla's valley** (request sent → waiting → maybe rejected) is the designed high-tension point, and `#rejected` nails it: neutral, de-personalized ("ეს შენზე არ არის") + immediate "მსგავსი ლაშქრობები". Exactly the brief's requirement.
- **The "end"** of Tekla's journey is `#rate` — competent but **flat**: no warmth, no forward hook, no sense of having *belonged*. The brand's "მოწვევითი / warm" voice is least present exactly where peak-end says it matters most. Also: the per-member "👍 კარგი კომპანიონი" chip defaults to **on** for Ana (`chip sm on`, line 862) — pre-checking a social judgment is a subtle dark-pattern; should default off.

**Reassurance at high-stakes moments — strong:**
- `#sos-confirm` / `#sos-active` — **excellent.** Clear consequence statement, one unambiguous action, discrete progress so a frightened user knows it's working, humane "ცრუ განგაში" exit. Matches PRODUCT.md's "Trust & Safety = მშვიდი ნდობა, არა შიში."
- `#verify-fail` — blame-free, offers retry + skip-ID + help.
- `#block-confirm` — states reversibility ("ამის შეცვლა მოგვიანებით პარამეტრებიდან შეგიძლია"), reducing fear of a permanent mistake.

**Valleys NOT yet handled:**
- **The accused member has no cushion or recourse.** When Dato's "⚠ გამოუცხადებლობა: 2" follows him into every join request (`#manage`), there is no path to understand or contest it — a reputational scarlet letter with no appeal. This is both an emotional landmine *and* a fairness gap in a trust product.
- **First-time organizer (Nino) post-publish with 0 joiners** has no reassuring screen — the supply-side's loneliness (the inverse of the very problem the app exists to solve) is under-served.

---

## What's Working

1. **Systematic no-dead-end discipline.** Every terminal state has an exit: `#rejected` (neutral + alternatives), `#cancelled`, `#home-empty` (expand / clear / map — 3 routes), `#activity-full` ("შემატყობინე გათავისუფლებისას"), `#search-empty`. The emotional backbone, and it satisfies locked principle #3.
2. **Trust & Safety is structural, not decorative.** Member profile hides private history by design; no-show flag lives at the organizer's decision point; `#sos-confirm`/`#sos-active`/`#share-plan` form a coherent layer-4 surface; verification gating is consistent (`#b-activity-group`, `#b-create-gate`). The differentiator is visible in the bones.
3. **Correct one-thing-at-a-time sequencing on the two hardest flows**, with unusually complete edge/error coverage (Riley's domain): SMS error, liveness error, login error, create validation, offline, location-denied, full, empty, cancelled, chats-empty, notifications-lite.

---

## Priority Issues

### [P1] No-show marking is destructive with no guard or undo
- **What:** `#rate-host` "დახურვა და გაგზავნა" (F7, lines 921–935) permanently writes "არ მოვიდა" onto real members' profiles — it feeds the "⚠ გამოუცხადებლობა: N" badge seen in `#manage` (line 1003) — **and** closes the gate that re-enables activity creation. No confirmation step; no post-submit undo. One mis-toggle silently damages a reputation.
- **Why it matters:** Hurts **Nino** (can't fix an honest mistake) and the **wronged member** (permanent strike, no recourse — the §Emotional fairness valley). Undermines the *fairness* half of Trust & Safety, which is the entire product thesis.
- **Fix:** Insert one confirm frame between `#rate-host` and close ("მონიშნე: 1 ვერ მოვიდა — ანა, დათო მოვიდნენ. დახურვა?") + a post-submit grace window with undo, reusing the existing `#manage-after` "↩ დააბრუნე" pattern. Structural — must be fixed in the flow, not painted over in hi-fi.
- **Suggested command:** `/impeccable harden`

### [P1] Filter sheet violates chunking and degrades the Solo core loop
- **What:** `#filter` (F1, lines 208–223) presents **6 control groups at once**. Sandro — whose whole value proposition is fast, friction-free info — must parse all six for the common "free / this weekend / nearby" filter.
- **Why it matters:** **Sandro** is explicitly the persona who deletes apps over friction (PRODUCT.md), and the filter is his most-used non-feed surface. This is the single densest decision point in the app.
- **Fix:** Surface the 3 highest-value groups (მანძილი / ფასი / დრო) and collapse მდებარეობა + women-only + advanced behind "მეტი ფილტრი ▾". Keep the sticky Clear/Apply (already good). Pure IA, no color needed.
- **Suggested command:** `/impeccable distill`

### [P2] Modal dismiss icon is inconsistent (✕ vs ‹ vs both)
- **What:** Across the full-page-modal pattern the dismiss control varies: `✕` on `#filter`/`#member`/`#login`/`#sos-confirm`; `#report-reason` (line 467) shows **both `‹` and `✕`** in one topbar with no stated difference; status pages use `‹`.
- **Why it matters:** All personas; **Casey** (one-handed, distracted) especially — inconsistent dismiss placement forces re-orientation every screen, eroding the "მარტივი" brand value.
- **Fix:** One rule — modals dismiss with `✕` top-right; multi-step *pages* use `‹` back top-left; never both unless back and close genuinely differ (then label them). Audit `#report` / `#report-reason`.
- **Suggested command:** `/impeccable clarify`

### [P2] No persistent "plan shared" state + thin verification help
- **What:** (a) After `#share-plan-sent` toast (F11), `#activity-joined` shows the identical "Share my plan" button — no persistent marker a plan is live, so a returning user can't tell and may re-send or worry. (b) No pre-verification explainer before `#v1` — ID upload with no rationale (this is most of why H10 = 2).
- **Why it matters:** (a) **Tekla** (safety-conscious — needs to *know* her contact has the plan). (b) all users at the verification wall; unexplained ID requests are exactly where trust-product drop-off happens.
- **Fix:** (a) After sending, swap the button to a status row "✓ გეგმა გაზიარებულია — დედა · შეცვლა". (b) Add a one-screen "ვერიფიკაცია 3 ნაბიჯად — რატომ" intro before `#v1` (or an expandable note on `#signup-success`).
- **Suggested command:** `/impeccable onboard`

### [P3] Emotional "end" of Tekla's journey is flat; new-organizer reassurance missing
- **What:** `#rate` (Tekla's closing screen) and the post-publish organize view are transactional; the warm/inviting voice is absent at the peak-end moment, and a first-time Nino with 0 joiners has no reassuring screen. Also: `#rate`'s "კარგი კომპანიონი" chip defaults **on** (line 862) — should default off.
- **Why it matters:** **Tekla** (emotional goal = feeling included; last impression is a form) and **Nino** (supply-side loneliness).
- **Fix:** Add one warm line + forward hook to `#rate` ("მადლობა! შემდეგი გასვლა გელის →"); add a 0-joiners reassurance to the organize view ("ჯერ არავინ — გააზიარე, რომ ხალხმა დაგინახოს"); default the companion chip off. Copy-tier, low cost.
- **Suggested command:** `/impeccable delight`

---

## Persona Red Flags

**Tekla (Seeker) — F6 join→status→day-of→rate** (`#c-activity`→`#cover`→`#waiting`→`#confirmed`→`#activity-joined`→`#rate`): mostly clean; rejection branch handled. Broken/weak: `#activity-joined` 3 co-equal CTAs with no "what now" ordering; `#share-plan-sent` returns to a screen that doesn't show the plan is shared (P2a); `#rate` emotionally flat (P3) + companion chip pre-checked on.

**Sandro (Solo) — F1→F2 open** (`#home`→`#b-activity-open`): **well served.** Opens straight to feed, no account mention; `#b-activity-open` requires no verification, low-commitment "მაინტერესებს", reassures "სტატუსი არასავალდებულოა". Friction wall = `#filter` six-group density (P1). Minor: anon bottom-nav tab labeled "ანგარიში" routes to a sign-in wall (`#a-wall`) — within locked decision #1, but the label promises an account he's told he doesn't need; consider a softer wall/label (flag, not blocker).

**Nino (Initiator) — F7** (`#c-myact-host`→gate→`#create`→`#published`→`#manage`→`#rate-host`): most logic-rich flow, mostly coherent; close-out gate is a genuinely thoughtful constraint. Broken/weak: `#rate-host` destructive-no-undo (P1) lands on her; the close-out gate is **strict to the point of risk** — forget to close last week's volleyball and she is *fully blocked* from creating anything ("+ შექმენი დაბლოკილია", line 889); a regular organizer hits this often and may feel her supply is held hostage. Consider a one-tap "close & rate now" inline vs a hard block. No 0-joiners reassurance (P3).

**Casey (distracted, one-handed) — thumb zone:** sticky bottom CTAs correct on most action screens (good). Red flags: `#manage` confirm/reject buttons sit *inside scrolling cards* mid-screen, not in the thumb zone — repeated reach-up while triaging; `#rate-host` per-member toggles are far-right, top-to-mid screen *and* destructive; top-corner `‹`/`✕` unreachable one-handed on a 642-tall frame (every multi-step flow relies on top-left back). DESIGN.md already lists 44px hit-areas as carry-forward — but the *placement* of `#manage` actions is a structural thumb-zone issue, not just a tap-target one.

**Riley (edge-case) — empty/error:** excellent coverage; hard to find an unhandled mainline state. Gaps Riley would still catch: (1) **no "request already pending" state** on the activity page — re-opening `#c-activity` after sending, does the CTA still say "შემოერთების მოთხოვნა"? Only the separate `#waiting` page exists. (2) **No SOS *failure* state** — `#sos-active` assumes 112 connects; for a safety feature this is the one error that matters most and it's absent. (3) No network-failure handling on the *destructive* submits (rate-host / block / report), though `#create` handles offline.

---

## Minor Observations
- F2's five near-identical activity frames: collapse to one component + CTA variant at hi-fi (don't ship 5 Figma frames).
- `#home` header control density (~8) is borderline; the 5 category tabs are the soft part — fine if they stay scannable.
- `em-dash` detector hit is ~95% annotation/separator layer; do a light copy pass at hi-fi only to confirm no shipped microcopy string overuses dashes.
- `single-font` detector hit is a locked decision (Noto Sans Georgian) — dismiss permanently for this project.

## Questions to Consider
- Should the close-out gate be a hard block or a strong nudge? A regular organizer (Nino's defining trait) will hit it constantly — is "supply held hostage" the intended feel?
- Does a no-show strike deserve an appeal path, or is one-sided organizer marking acceptable for v1? (Fairness vs simplicity.)
- What's the one thing a just-confirmed Tekla should do first on `#activity-joined` — and should the layout say so instead of offering three equal buttons?
- For a *safety* feature, can SOS ship without a failure/no-signal state?

---

## Ready for hi-fi? — JUDGMENT

**YES, WITH CONDITIONS.**

The structural spine is sound: IA, the no-dead-end principle, persona-differentiated CTAs, verification/join/organize sequencing, and edge-state coverage are all at or above the bar for wireframe sign-off. 32/40 with strong status-visibility and error-recovery is a legitimately good low-fi; AI-slop passes. This is *close*.

Not an unconditional yes because two issues are **structural, not visual**, and would propagate into hi-fi as real product flaws:

**Blocking conditions (fix at wireframe tier, before hi-fi):**
1. **(P1) Guard + undo on `#rate-host` no-show submission** — irreversible reputation damage with no confirmation is a fairness defect in a trust product. Insert a confirm frame; reuse the existing undo pattern.
2. **(P1) Restructure `#filter` to ≤4 visible groups** (progressive disclosure) — protects the Solo core loop, fixes the worst chunking violation. Pure IA.

**Strongly recommended (cheap, before hi-fi):** (P2) normalize the modal dismiss icon; (P2) persist the "plan shared" state + add a pre-verification "why/what" explainer (lifts H10); add the two missing safety/edge states Riley flagged (SOS-failure, post-request activity-page).

**Defer to hi-fi (do NOT block):** all color/contrast/elevation/type (DESIGN.md not yet applied); F2 five-frame duplication (→ one component + CTA variant in Figma); emotional-warmth copy on `#rate` (P3).

**Bottom line:** fix the two P1 structural issues and this is a confident "wireframes are done." Everything else is hi-fi-tier or low-cost polish.
