# Gasvla — Interactive Figma Prototype · Build Prompt (run start-to-finish)

> **How to run:** open a fresh Claude Code session in this project and paste this whole file as the
> prompt (or say *"execute `08_Final_Working_on_Wireframes_&_Ui/Figma_Prototype_Workflow_Prompt.md`"*).
> It wires the **existing 72 hi-fi screens** into one clickable prototype using the **Figma MCP**
> (native prototyping). It does **not** redesign, move, or re-import any screen.

---

## 0. Role, objective, and grounding protocol (read first — non-negotiable)

You are wiring an **interactive Figma prototype** on top of an already-built, owner-approved
hi-fi screen set. Your job is the **prototyping layer only**: prototype reactions (connections),
overlays, transitions, interactive-component variants, and named flows.

Obey `CLAUDE.md §0` (hallucination prevention) at all times:
- **Grounding.** Every connection must be justified by what is actually on the source screen. Before
  wiring a frame, call `get_metadata` on it to get real child node IDs, and `get_screenshot` to see
  the real CTA/label. **If a trigger or destination isn't in the source, do not invent it** — log it
  as an open item instead.
- **Quote first, wire second.** Identify the exact trigger node (by name/label) before setting a
  reaction on it.
- **No verification → no claim.** Don't report a flow as "done" until you've read the reactions back
  and spot-checked with a screenshot.
- **Hard guardrails:** **NEVER** use `html.to.design`, `import-html`, `import-url`,
  `generate_figma_design`, browser capture, or any HTML→Figma import (CLAUDE.md html.to.design
  guardrail + prototype-to-figma skill Rule 0). Build natively with `use_figma` only.
- **Do not alter screen visuals**, delete frames, or move screens. Reactions are non-visual.
- **Do not create unrelated master components.** You MAY create *variants of existing components*
  (e.g. TabBar active states, a toggle on/off) where an interactive component is genuinely needed;
  list every one you add in the final report.

**Locked build decisions (owner-approved 2026-06-25):**
1. **Scope = all 72 screens** wired; no dead-ends (locked decision #1).
2. **State model = one connected story** — guest → unverified → verified, where signing up and
   verifying *actually advance state* as you tap. Duplicate only screens that must behave
   differently per state (see §3).
3. **Depth = full interactive components** — tab-bar nav, toggles/filters, input focus, segmented
   controls as interactive components; modals & sheets as overlays; smart-animate transitions.
4. **Location = in place** on page **UI · Screens**, with the few duplicates from §3.

---

## 1. Target file & page

- **File key:** `YD52gh0Ej1Vv3HZGwcbMZH` (file "Gasvla – Wireframes")
- **Page:** **UI · Screens** — node `239:954` (NOT the "Wireframes" page)
- **Frames:** 72, each `390×844`, component-built, named `[ქართული] English · PAGE|MODAL`
- Frame names ending `· MODAL` → open as **overlays**; `· PAGE` → **navigate**.

---

## 2. Screen inventory (node IDs — the wiring source of truth)

**F1 · Discovery & browse**
- `656:1641` Home `[აღმოჩენა]` · `665:1571` Home filtered · `665:1838` Home empty ·
  `665:1964` Home loading · `665:2047` Home offline
- `670:1571` Filter ·MODAL · `670:1662` Search overlay ·MODAL · `670:1727` Search results ·
  `670:1939` Search empty · `672:1571` Map · `671:1684` Map denied

**F2 · Activity detail (5 gating variants — already separate frames)**
- `673:1571` Activity **anon** `[ანონიმური]` (guest)
- `673:1685` Activity **open** `[ღია]` (open/solo event — "მაინტერესებს", no gate)
- `673:1765` Activity **group-gated** `[ჯგუფური, დაკეტილი]` (authed-unverified)
- `674:1571` Activity **verified** `[ვერიფიცირებული]` (authed-verified — join active)
- `674:1663` Activity **full** `[შეივსო]` (6/6 — notify-me)

**F3 · People & trust**
- `676:1571` Attendees `[ვინ მიდის]` · `676:1673` Member ·MODAL · `679:1571` Report ·MODAL ·
  `679:1627` Report reason · `679:1686` Report sent

**F4 · Authorization**
- `681:1571` Auth wall `[შესვლის კედელი]` · `681:1713` Login ·MODAL · `681:1764` Login error ·MODAL ·
  `681:1805` Signup ·MODAL · `681:1857` Signup success ·MODAL

**F5 · Verification**
- `682:1571` Verify phone · `682:1611` Verify SMS · `682:1653` Verify error
- `684:1571` Verify selfie · `684:1629` Verify processing · `684:1674` Verify selfie error
- `685:1571` Verify ID front · `685:1632` Verify ID back · `685:1687` Verify success · `685:1745` Verify fail

**F6 · Join → status → day-of → rate**
- `686:1571` Join letter ·MODAL · `686:1610` My activities (joining) · `686:1766` Waiting ·
  `686:1812` Rejected · `687:1571` Confirmed · `687:1618` Day-of · `687:1691` Cancelled
- `856:4771` Rate organizer · `857:4805` Rate activity · `857:4875` Rate companions · `857:4959` Rate success

**F7 · Organize**
- `689:1571` Create · `690:1571` My activities (host) · `690:1729` Create gate `[დაკეტილია]` ·
  `690:1765` Create close-out nudge · `690:1812` Create error · `691:1571` Published ·MODAL ·
  `691:1618` Manage · `691:1718` Manage after · `689:1651` Rate-host `[დახურვა]`

**F8 · Chats**
- `692:1571` Chats list · `692:1691` Chats empty · `692:1789` Chat · `692:1830` Chat closed

**F9 · Notifications**
- `692:1865` Notifications · `692:2032` Notifications lite

**F10 · Profile & settings**
- `694:1571` Profile (verified) · `694:1756` Profile unverified · `694:1872` Settings ·
  `694:1928` Signout confirm ·MODAL

**F11 · Safety**
- `696:1574` SOS confirm ·MODAL · `696:1626` SOS active ·MODAL · `696:1674` SOS fail ·MODAL ·
  `696:1723` Share plan ·MODAL · `696:1778` Share sent ·MODAL · `696:1836` Block confirm ·MODAL

---

## 3. State model & the one required duplicate

Three states, advanced by real interactions:
- **GUEST** → browse everything; social actions/tabs hit Auth wall.
- **AUTHORIZED-UNVERIFIED** (after signup) → can browse + join open events; group-join and create are gated.
- **AUTHORIZED-VERIFIED** (after verify) → join groups, create, organizer authority.

**Figma constraint:** a frame has ONE set of reactions, so a screen reached in *two* states with
*different* routing must be duplicated. After audit, the only such screen is **Home**:

- **`656:1641` Home (GUEST)** — keep as-is; tab-bar social slots + "ანგარიში" → **Auth wall `681:1571`**.
- **Home (AUTHED)** — **duplicate `656:1641`** beside it, name `[აღმოჩენა] Home · AUTHED`; tab-bar →
  real destinations (My activities `686:1610`, Chats `692:1571`, Notifications `692:1865`,
  Profile `694:1571`). This single duplicate serves both unverified & verified (Home itself doesn't
  gate; gating lives at activity-detail & create, which are already separate frames).

Everything else that diverges by state is **already a distinct frame** (5 activity variants;
Profile verified vs unverified; My-activities joining vs host; Create vs Create-gate). Do **not**
duplicate those. If you discover another genuine two-state routing conflict during build, duplicate
minimally and record it in the report.

---

## 4. The connected master journey (the spine)

Wire this continuous path first; it threads all three states end-to-end.

1. **Guest** lands on **Home (GUEST) `656:1641`**.
2. Tap a group EventCard → **Activity anon `673:1571`**. Sticky CTA "შემოერთების მოთხოვნა"
   → **Login `681:1713`** (overlay) *(or Auth wall `681:1571`)*.
   - *(Sandro fork: tap an open/external card → **Activity open `673:1685`**; "მაინტერესებს" works
     in place, no gate — he never hits a wall while browsing.)*
3. **Login `681:1713`** → "რეგისტრაცია" → **Signup `681:1805`** → submit → **Signup success `681:1857`**.
   User is now **UNVERIFIED**.
4. Signup success → "გაიარე ვერიფიკაცია" → **Verify phone `682:1571`**; "დახურვა"/✕ → **Home (AUTHED)**.
5. If the user instead returns to the group activity now → **Activity group-gated `673:1765`**
   (can see who's going + trust them, CTA gated) → tap CTA → **Verify phone `682:1571`**.
6. **Verify:** phone `682:1571` → SMS `682:1611` → selfie `684:1571` → processing `684:1629` →
   ID front `685:1571` → ID back `685:1632` → **Verify success `685:1687`**. User is now **VERIFIED**.
7. **Deep-link resume:** Verify success → return to the same activity, now **Activity verified `674:1571`**
   (CTA active). *(Generic entry → Home (AUTHED).)*
8. **Join:** Activity verified → CTA → **Join letter `686:1571`** (overlay) → "მოთხოვნის გაგზავნა"
   → **Waiting `686:1766`**.
9. **Status branches:** Waiting → (approved) **Confirmed `687:1571`** · (declined) **Rejected `686:1812`**
   → 2–3 alternative cards → **Activity detail** (no dead-end).
10. **Day-of:** Confirmed → **Day-of `687:1618`** → Share-my-plan / SOS / open Chat (see §5 F11/F8).
11. **Rate:** Day-of (or a notification) → **Rate organizer `856:4771`** → **Rate activity `857:4805`**
    → **Rate companions `857:4875`** → **Rate success `857:4959`** → Home (AUTHED) / Profile.

**Nino (organizer) branch**, reachable once verified: Home (AUTHED)/Profile → "+ შექმნა" →
**Create `689:1571`** → **Published `691:1571`** → "ნახვა" → **Activity verified `674:1571`** (own).
Manage: My-activities host `690:1571` → **Manage `691:1618`** → approve/reject → **Manage after `691:1718`**.
Close-out: → **Rate-host `689:1651`** (mark came/no-show/good). Gates: unverified create → **Create
gate `690:1729`**; unclosed past activity → **Create close-out nudge `690:1765`** (soft — "დახურე" →
Rate-host; "მოგვიანებით" → proceed, never hard-blocked).

---

## 5. Per-section wiring (every screen leads somewhere)

Format: `source (id) — trigger → destination (id) [navigate|overlay; transition]`. Find each
trigger node by reading the frame's `get_metadata` + `get_screenshot` first.

**F1 Discovery**
- Home (both) — searchrow → Search overlay `670:1662` [overlay] · filter IconButton → Filter `670:1571`
  [overlay] · category Chip → Home filtered `665:1571` [navigate] · "რუკა" mappill → Map `672:1571`
  [navigate] · EventCard → Activity variant by type/state [navigate, smart-animate] · "ჩატვირთე მეტი"
  → self.
- Home (GUEST) TabBar: ჩემი/ჩატები/შეტყობინებები/ანგარიში → **Auth wall `681:1571`**.
- Home (AUTHED) TabBar: → `686:1610` / `692:1571` / `692:1865` / `694:1571`.
- Home loading `665:1964` → (auto/after delay or click) Home. Home empty `665:1838` —
  "გაფართოება/გასუფთავება" → Home filtered/Home. Home offline `665:2047` — "ხელახლა"/"ქეშის ნახვა" → Home.
- Filter `670:1571` — toggles = interactive (CHANGE_TO); "ჩვენება"/apply → Home filtered `665:1571`
  [navigate]; ✕/back → close.
- Search overlay `670:1662` — recents/tags → Search results `670:1727`; no match → Search empty `670:1939`;
  ✕ → close. Search results — card → Activity. Search empty — "გასუფთავება" → Search overlay.
- Map `672:1571` — pin → Activity detail; "‹" back → Home; **search stays in-map** (overlay re-pin,
  not the list page). Map denied `671:1684` — "ჩართვა"/back → Map/Home.

**F2 Activity detail** (body identical; only sticky CTA differs)
- anon `673:1571` — "ვინ მიდის" → Attendees `676:1571`; CTA → Login `681:1713` [overlay].
- open `673:1685` — CTA "მაინტერესებს" → in-place confirmed state (CHANGE_TO) or toast; no gate.
- group-gated `673:1765` — "ვინ მიდის" → Attendees; CTA → Verify phone `682:1571`.
- verified `674:1571` — "ვინ მიდის" → Attendees; CTA → Join letter `686:1571` [overlay].
- full `674:1663` — CTA disabled; "შემატყობინე გათავისუფლებისას" → notify-queued state (CHANGE_TO/toast).
- All: organizer row → Member `676:1673` [overlay]; back → previous.

**F3 People**
- Attendees `676:1571` — member row → Member `676:1673` [overlay]; back → Activity.
- Member `676:1673` — "გასაჩივრება/დაბლოკვა" → Report `679:1571` [overlay]; ✕ → close.
- Report `679:1571` — "გასაჩივრება" → Report reason `679:1627`; "დაბლოკვა" → Block confirm `696:1836`.
- Report reason `679:1627` — reason chips = interactive; "გაგზავნა" → Report sent `679:1686` →
  "დახურვა" → back to Member/Chat.

**F4 Auth** (all overlays, bottom-sheet)
- Auth wall `681:1571` — "შესვლა" → Login `681:1713`; "რეგისტრაცია" → Signup `681:1805`; ✕ → back.
- Login `681:1713` — inputs focus (interactive); submit (valid) → Signup success `681:1857` *(or resume
  prior gate)*; submit (invalid) → Login error `681:1764`; "რეგისტრაცია" → Signup `681:1805`.
- Login error `681:1764` — "ხელახლა" → Login. Signup `681:1805` — submit → Signup success `681:1857`.
- Signup success `681:1857` — "გაიარე ვერიფიკაცია" → Verify phone `682:1571`; "დახურვა"/✕ → Home (AUTHED).

**F5 Verification** (linear; each step has an error sibling)
- phone `682:1571` — input focus; **"კოდის გაგზავნა"** (relabel per E2) → SMS `682:1611`; bad → Verify error `682:1653`.
- SMS `682:1611` — code entry → selfie `684:1571`. Verify error `682:1653` — "ხელახლა" → phone.
- selfie `684:1571` → processing `684:1629` → ID front `685:1571`; fail → selfie error `684:1674` → retry.
- ID front `685:1571` → ID back `685:1632` → Verify success `685:1687`; fail → Verify fail `685:1745`.
- Verify success `685:1687` — primary → **deep-link back to Activity verified `674:1571`** (if entered from
  a gate) else Home (AUTHED).
- Verify fail `685:1745` — "ხელახლა" → phone; "დახმარება" → Settings `694:1872` *(no help screen; default
  route to Settings / Community-Guidelines row, else BACK)*.

**F6 Join / status / rate**
- Join letter `686:1571` — textarea focus; "მოთხოვნის გაგზავნა" → Waiting `686:1766`; ✕ → back.
- My activities joining `686:1610` — activity card → its status screen (Waiting/Confirmed/Rejected).
- Waiting `686:1766` — (sim) → Confirmed `687:1571` / Rejected `686:1812`; "უკან" → My activities.
- Rejected `686:1812` — alternative cards → Activity detail; "უკან აღმოჩენაზე" → Home (AUTHED).
- Confirmed `687:1571` — → Day-of `687:1618`; "ჩატი" → Chat `692:1789`; cancel path → Cancelled `687:1691`.
- Day-of `687:1618` — "Share my plan" → Share plan `696:1723` [overlay]; "SOS" → SOS confirm `696:1574`
  [overlay]; "ჩატი" → Chat `692:1789`; post-event "შეფასება" → Rate organizer `856:4771`.
- Cancelled `687:1691` — alternative cards → Activity detail; chat → Chat closed `692:1830`.
- Rate organizer `856:4771` → Rate activity `857:4805` → Rate companions `857:4875` (stars/segments =
  interactive) → Rate success `857:4959` → Home (AUTHED)/Profile.

**F7 Organize**
- Create `689:1571` — fields focus; join-mode toggle interactive; "გამოქვეყნება" (valid) → Published
  `691:1571`; (invalid) → Create error `690:1812`.
- Create gate `690:1729` — "გაიარე ვერიფიკაცია" → Verify phone `682:1571`; back.
- Create close-out nudge `690:1765` — "დახურე აქტივობა" → Rate-host `689:1651`; "მოგვიანებით" → Create
  `689:1571` (soft — not blocked).
- Published `691:1571` — "ნახვა" → Activity verified `674:1571` (own); ✕ → My activities host `690:1571`.
- My activities host `690:1571` — activity card → Manage `691:1618`; unclosed card "დახურე ›" →
  Rate-host `689:1651`; "+ შექმნა" → Create / Create-gate / Close-out-nudge per state.
- Manage `691:1618` — ✓ approve → Manage after `691:1718`; ✕ reject → applicant's Rejected `686:1812`.
- Rate-host `689:1651` — per-member 3-state (👍/მოვიდა/არ მოვიდა) interactive; "დასრულება" → My activities host.

**F8 Chats**
- TabBar ჩატები → Chats list `692:1571` (or Chats empty `692:1691`). Chat row → Chat `692:1789`.
- Chat `692:1789` — input focus; "Share my plan"/"SOS" entry points → overlays; member avatar → Member.
- Chat closed `692:1830` — read-only banner; back → Chats list.

**F9 Notifications**
- TabBar/bell → Notifications `692:1865` (or lite `692:2032`). Items deep-link: confirmed → Confirmed
  `687:1571`; rate reminder → Rate organizer `856:4771`; seat freed → Activity detail; request → Manage `691:1618`.

**F10 Profile & settings**
- TabBar ანგარიში → Profile `694:1571` (verified) / `694:1756` (unverified).
- Profile unverified `694:1756` — "გაიარე ვერიფიკაცია" → Verify phone `682:1571`. Both → "პარამეტრები" →
  Settings `694:1872`; past-activity card → Rate organizer `856:4771` (re-entry, per E5).
- Settings `694:1872` — "ანგარიშიდან გასვლა" → Signout confirm `694:1928` [overlay].
- Signout confirm `694:1928` — "გასვლა" → **Home (GUEST) `656:1641`**; "გაუქმება" → back.

**F11 Safety** (all overlays)
- SOS confirm `696:1574` — "გააქტიურება" → SOS active `696:1626`; fail → SOS fail `696:1674`
  ("ხელახლა"/"დახურვა"); ✕ → back.
- Share plan `696:1723` — contact pick interactive; "გაგზავნა" → Share sent `696:1778` → "დახურვა" → back.
- Block confirm `696:1836` — "დაბლოკვა" → back to Member/Report with blocked state; "გაუქმება" → back.

---

## 6. Interactive components (the "with components" requirement)

Prefer adding reactions to the **existing** component instances; create variants of existing
components only where a real in-screen state change is needed. Build/use:

- **TabBar** — active-tab state per screen; items `ON_CLICK → NAVIGATE` to section homes (guest →
  Auth wall; authed → real). Keep one component; vary the active state + the per-instance reactions.
- **Search field** — `ON_CLICK → OVERLAY` Search overlay `670:1662` (focus look).
- **Filter / women-only toggles, reason chips, join-mode switch** — two variants (off/on),
  `ON_CLICK → CHANGE_TO` with smart-animate 200ms.
- **Rating stars / segmented controls** (Rate + Rate-host) — `CHANGE_TO` filled/selected variants.
- **Inputs** (Login, Signup, Verify, Join letter, Create, Chat) — default→focused variant on click
  (caret/active border), optional filled variant.

Document every variant/component you create in the final report (skill Rule 1 spirit).

---

## 7. Transition & overlay conventions

- **Page → page:** `NAVIGATE`, `SMART_ANIMATE` 300ms `EASE_OUT` when a shared element persists
  (list→detail, step→step); otherwise `DISSOLVE`/`MOVE_IN` 250–300ms.
- **`· MODAL` frames:** `OVERLAY`. On each modal destination frame set `overlayPositionType`
  (forms/sheets → `BOTTOM_CENTER`, `MOVE_IN` from `BOTTOM`; confirmations: SOS/Block/Signout →
  `CENTER`, `DISSOLVE`), `overlayBackground` = black ~40% opacity,
  `overlayBackgroundInteraction = 'CLOSE_ON_CLICK_OUTSIDE'`. Infer sheet vs dialog from the
  frame's screenshot.
- **✕ / cancel / backdrop:** `navigation: 'BACK'` (close overlay) or NAVIGATE back for pages.
- **Tab switches:** `INSTANT`/`DISSOLVE`, `preserveScrollPosition` where natural.

---

## 8. Named flows (Figma "Flow starting points")

Set `figma.currentPage.flowStartingPoints` (one entry per node — **node IDs must be unique**, so
each named flow starts at a distinct entry; the connected wiring still makes everything reachable
from Guest discovery):
- `656:1641` — "🚶 Guest discovery → join (full story)"
- `681:1571` — "🔑 Auth"
- `682:1571` — "🛡️ Verification"
- `690:1571` — "🧑‍🍳 Organize & manage (Nino)"
- `689:1651` — "✅ Close-out & ratings"
- `687:1618` — "🚨 Day-of & safety"
- `692:1571` — "💬 Chats" · `692:1865` — "🔔 Notifications"

---

## 9. Default resolutions for known doc gaps (don't get stuck — apply these)

A1 Join letter "გაგზავნა" → Waiting `686:1766`. · A2 Signup success "დახურვა" → Home (AUTHED). ·
A3 Verify-fail "დახმარება" → Settings `694:1872` (or BACK). · A4 Published "ნახვა" → Activity
verified `674:1571` (own). · A5 Report → Report reason `679:1627` → Report sent `679:1686`. ·
A6 Sign-out → Signout confirm `694:1928` → Home (GUEST). · A7 Map search stays in-map (overlay). ·
C1 Group-join requires verification (hard gate before send); invites out of v1 scope. ·
C2 Women-only = soft gate (anyone may request; organizer decides; rejection neutral). ·
C3 Verify-success deep-links back to the gated activity. ·
If a *new* gap appears, pick the no-dead-end option, wire it, and log it — don't block.

---

## 10. Build method & order

1. `whoami` → confirm access. `get_metadata 239:954` → confirm the 72 frames + IDs above.
2. **Create the one duplicate** (Home AUTHED) per §3.
3. Wire in **section batches** (one `use_figma` call per F-section, or per spine leg) to keep calls
   small. For each frame: `get_metadata` (child IDs) + `get_screenshot` (confirm the real trigger),
   find the trigger node, set `reactions`. Set overlay props on modal destinations.
4. Build the interactive-component variants (§6) and re-point instances.
5. Set `flowStartingPoints` (§8).

**Reaction API patterns** (use `use_figma`; `figma.getNodeByIdAsync`):
```javascript
// page → page
node.reactions = [{ trigger:{type:'ON_CLICK'}, actions:[{ type:'NODE',
  destinationId:'674:1571', navigation:'NAVIGATE',
  transition:{type:'SMART_ANIMATE', easing:{type:'EASE_OUT'}, duration:0.3},
  preserveScrollPosition:false }]}];

// open modal as overlay (set props on the destination frame, then the trigger)
const m = await figma.getNodeByIdAsync('681:1713');
m.overlayPositionType='BOTTOM_CENTER';
m.overlayBackground={type:'SOLID_COLOR', color:{r:0,g:0,b:0}, opacity:0.4};
m.overlayBackgroundInteraction='CLOSE_ON_CLICK_OUTSIDE';
cta.reactions=[{ trigger:{type:'ON_CLICK'}, actions:[{ type:'NODE',
  destinationId:'681:1713', navigation:'OVERLAY',
  transition:{type:'MOVE_IN', direction:'BOTTOM', easing:{type:'EASE_OUT'}, duration:0.3} }]}];

// close overlay / back
closeBtn.reactions=[{ trigger:{type:'ON_CLICK'}, actions:[{ type:'NODE', navigation:'BACK' }] }];

// interactive component: variant swap (toggle off → on)
off.reactions=[{ trigger:{type:'ON_CLICK'}, actions:[{ type:'NODE',
  destinationId: ON_VARIANT_ID, navigation:'CHANGE_TO',
  transition:{type:'SMART_ANIMATE', easing:{type:'EASE_IN_AND_OUT'}, duration:0.2} }]}];

// named flows
figma.currentPage.flowStartingPoints = [{ nodeId:'656:1641', name:'🚶 Guest discovery → join (full story)' }, /* … */];
```
`use_figma` gotchas (from prior project builds): expect no stdout — verify by reading back; do
writes **serially**; node IDs use colons (`656:1641`).

---

## 11. Verify & report (per §0 — no claim without verification)

- After each batch, read reactions back (`get_metadata`/`get_design_context`) and confirm the
  connection exists with the right destination + navigation type.
- Screenshot 3–4 spine frames (Home, Activity verified, Verify success, Day-of) to confirm triggers
  sit on real CTAs.
- **Coverage check:** every one of the 72 frames has ≥1 outgoing reaction (no dead-ends) and is
  reachable; list any frame that fails.
- **Final report:** total connections set · overlays vs navigations · the one duplicate + any extra
  you had to add · every interactive component/variant created · all §9 defaults you applied ·
  any unresolved gap (with frame id) · the Figma present-mode link
  (`https://www.figma.com/proto/YD52gh0Ej1Vv3HZGwcbMZH/...?node-id=656-1641`) for the owner to click
  through. Then tell the owner to test in **Present** mode from "🚶 Guest discovery".
```
```
