# Gasvla — Interactive Figma Prototype · Build Report

> Built per `Figma_Prototype_Workflow_Prompt.md` (2026-06-25). Native Figma prototyping only — **no** html.to.design / import / generate_figma_design used (CLAUDE.md guardrail respected).

**File:** `YD52gh0Ej1Vv3HZGwcbMZH` · **Page:** UI · Screens `239:954`
**▶ Present link (start from Guest discovery):**
https://www.figma.com/proto/YD52gh0Ej1Vv3HZGwcbMZH/Gasvla?node-id=656-1641&starting-point-node-id=656-1641&scaling=scale-down

Open in **Present** mode and pick a flow from the top-left flow menu (16 named flows), or just play **🚶 Guest discovery → join (full story)** end-to-end.

---

## Coverage (verified by read-back, not asserted)
- **73 frames** wired (72 hi-fi screens + 1 required AUTHED-Home duplicate).
- **0 dead-ends** — every frame has ≥1 outgoing reaction.
- **0 unreachable** — every frame reachable from the 16 flow starts (BFS-verified).
- **Spine 19/19 ✓** — guest → activity → login → signup → verify(phone→SMS→selfie→processing→ID→success) → Activity verified → Join letter → Waiting →(auto)→ Confirmed → Day-of → Rate(org→activity→companions→success).
- **373 reactions** on **372 nodes**: 264 NAVIGATE · 63 BACK · 43 CHANGE_TO (interactive) · 3 AFTER_TIMEOUT (auto-advance).

## The one required duplicate (§3)
- **`983:4877` `[აღმოჩენა — ავტორიზებული] Home AUTHED · PAGE`** — clone of guest Home, placed below the grid (y≈10484). Guest Home `656:1641` routes social tabs → Auth wall; this AUTHED copy routes them → real destinations (My-activities/Notifications/Chats/Profile). Its cards open the gated/open/verified/full activity variants.
  > ⚠️ **Do not delete this frame.** It was deleted once mid-build (in the desktop app) and re-created; deleting it breaks authed tab-nav and makes Activity gated/full unreachable. No other duplicates were needed (all other state-divergent screens already exist as distinct frames).

## Transition & overlay convention (§7 — adapted, see §9)
- `overlayPositionType/Background/Interaction` are **read-only** via the Plugin API, so overlays can't be configured programmatically. The `· MODAL` frames are full opaque 390×844 screens, so they are opened with **NAVIGATE + DISSOLVE** and closed with **BACK** (✕/cancel/backdrop). Visually identical to an opaque sheet; behaviourally correct. **0 OVERLAY actions** by design.
- Page→page uses **SMART_ANIMATE** (list→detail, step→step) or **DISSOLVE**. (MOVE_IN/PUSH/SLIDE are not supported by this API build — only DISSOLVE/SMART_ANIMATE/SCROLL_ANIMATE.)

## Interactive components (§6) — 43 CHANGE_TO + TabBar/Segmented nav
Used **existing** component variants (no new master components created):
- **Inputs** (Input/Text·Textarea·Select) → CHANGE_TO `Focus` on tap — **21** fields across Login/Signup/Verify/Create/Join/Report/Filter.
- **Toggle** → CHANGE_TO `On` — **2** (Filter women-only → `On-women`; Settings → `On-brand`; one was already On).
- **Radio** (Report reason) → CHANGE_TO `On` — **4**.
- **Chip/Filter** (Filter / Signup gender / Rate-activity / others) → CHANGE_TO `Selected` — **16** (3 kept their navigation; 5 were already Selected).
- **TabBar** — 5 tab cells per bar wired as instance-child NAVIGATE reactions across all 16 tab-bearing frames (guest → Auth wall; authed → real homes).
- **Segmented** (My-activities) — cross-navigation joining↔host (2).
- **Not made interactive (logged):** Rating stars and Segmented selection — these components have no on/off swap variant, so a CHANGE_TO would be fabrication; the rate flow advances via its sticky buttons instead.

## §9 defaults / decisions applied
A1 Join "გაგზავნა"→Waiting · A3 Verify-fail "დახმარება"→Settings · A4 Published "ნახვა"→Activity verified · A5 Report→reason→sent · A6 Sign-out→Home (GUEST) · C1 group-join hard-gates to Verify · C3 Verify-success "დაბრუნდი..."→Activity verified (deep-link).
Reachability/realism choices (logged): **A2 changed** — Signup-success "დახურვა"→**Profile unverified** (gives that screen a natural inbound + a nice "see your unverified profile, then verify" flow; Home AUTHED still reached via Verify-success and tabs). Host "+ შექმნა"→**Create close-out nudge**→"მოგვიანებით"→Create (spine-correct, makes the nudge reachable). Login submit→Signup-success, **Apple**→Login error (makes Login error reachable). SMS **resend**→Verify error; **processing timeout**→selfie error; **ID-back "გამოტოვება"**→Verify fail (each error sibling reachable without breaking the happy path).

## Open items / honest gaps
- **Open-activity "მაინტერესებს"** (`673:1753`) and **Full-activity "შემატყობინე..."** (`674:1719`) → **BACK** (acknowledge & return). There is no in-place toast / "notify-queued" frame to CHANGE_TO, so no fabricated state was invented.
- **Map in-map search** (`672:1588`) left unwired — per A7 map search should re-pin in place, and there is no in-map-search frame; navigating to the list page would contradict the locked behaviour. Map still exits via back/filter/pin.
- **Create error `690:1812`** and **SOS fail `696:1674`** have no clean in-app inbound that wouldn't break a happy path, so they're reachable as **named flow starts** (📝 / 🆘). Their own buttons route onward (Create-error→Published; SOS-fail→SOS active).
- 6 pure state-screens (Home empty/offline, Map denied, Create gate, Chats empty, Notifications lite) are also exposed as **flow starts** (◽) so every screen is previewable in Present mode.

## 16 named flows (flow starting points)
🚶 Guest discovery → join (full story) · 🔑 Auth · 🛡️ Verification · 🧑‍🍳 Organize & manage (Nino) · ✅ Close-out & ratings · 🚨 Day-of & safety · 💬 Chats · 🔔 Notifications · 📝 Create — validation error · 🆘 SOS — failed · ◽ Home empty · ◽ Home offline · ◽ Map denied · ◽ Create gate · ◽ Chats empty · ◽ Notifications lite.

---
*Verification method (CLAUDE.md §0): every reaction grounded in the real trigger node's label/structure (read before wiring); every batch read back; coverage + reachability computed programmatically; spine + clone screenshot-confirmed.*
