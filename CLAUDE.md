# CLAUDE.md — "Gasvla" project master document

> This file is the project's **single source of truth**. Every new session takes its context from here. Before doing anything — read this. Detailed critique and the improvement list — `_archive_for_guide/reviews_audits/Project_Review.md`.
> _Documentation language: **English** (switched 2026-06-18). The product UI itself stays **Georgian** — see §8 and locked decision #11. "Gasvla" (გასვლა) means "going out / an outing"._

---

## ⚠️ 0. Hallucination prevention — mandatory protocol (every session, every task)

> Source: Anthropic — [Reduce hallucinations](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) + industry practice (grounding · chain-of-verification · citations).
> In this project, "hallucination" = **inventing something that is not in the source** — a made-up element/component/color/text, a placeholder instead of the real thing, or saying "done / correct" without verifying.

1. **Grounding — rule #1.** Everything comes from the source files (`05_Wireframes/Wireframes_All_Screens.html` · `07_UI_Kit/ui_screens.html` · `07_UI_Kit/UI_Kit.html` · `DESIGN.md`/`PRODUCT.md`) and the Figma file `YD52gh0…`. **If it's not in the source → it does not exist.** Filling gaps from general knowledge or "to make it look nicer" is **forbidden** (external-knowledge restriction).
2. **Quote first, build second.** For a complex/visual task, first **extract the exact fragment** from the source (hex / size / text / markup / CSS class), then build **on that fragment** — not from memory.
3. **"I don't know / it's not in the source" is allowed and encouraged.** If a detail is missing or ambiguous — **stop and ask the owner**; don't fill it with a guess. (Anthropic: "If you're unsure … say *I don't have enough information*".)
4. **Verify before claiming — "No verification → no claim".** Don't say "done / correct / 1:1 / pixel-perfect" until you **actually verify** — Figma: `get_screenshot(nodeId)` + a real look; file: read it; screen: **screenshot-diff against the source**.
5. **Fact vs assumption — separate them.** Clearly state what you **saw/read** (fact) vs what you **assumed**. Mark the assumption; don't present it as fact.
6. **Citation / traceability.** Every non-trivial claim — with a source reference (`file:line` / node-id / CSS class). If you can't back it with a quote — **remove the claim** (Anthropic: "if you can't find a supporting quote … remove that claim").
7. **Step-by-step + iterative refinement.** For complex work, reason step-by-step first (chain-of-thought); then verify your own output (chain-of-verification).
8. **High risk → double-check.** Before critical/irreversible actions, verify facts twice; when in doubt — ask. (These techniques **reduce, not eliminate** hallucination — always validate critical info.)

> This does **not** override §8's working style or the 95/5 rule — it **reinforces** them. Warning sign: if you can't show the source or a screenshot, it's probably a hallucination.

---

## 1. What is "Gasvla"

**In one sentence:** a local-activity discovery app for Georgia, with a built-in path so that loneliness never becomes a reason not to go out.

**Context:** This is a UI/UX design learning project (accelerator course). The goal is twofold: (a) building a realistic, coherent product, (b) mastering UX best practices step by step (brief → personas → Journey → sitemap → flow → wireframes).

**What the product solves:** the user faces two barriers and the app removes both —
- **Information barrier** — you can't discover activities (scattered on Facebook, TKT.ge; small, people-organized activities are nowhere to be seen).
- **Social barrier** — you discover them but still don't go (going alone feels awkward, you can't find a companion, you can't check who is trustworthy).

The lead function is **Discovery** — anyone can open the app and browse **without registration**. The social layer (groups, companions) solves the second barrier; it is not the product's identity.

**Main differentiator from Facebook groups:** a built-in **Trust & Safety** system — you can see and verify who is trustworthy.

---

## 2. Product essence (condensed)

> Full version: `01_Brief/Mariam_Burduli_Product_Design_Brief.md`

- **Target:** 18+, who love active leisure, culture, new experiences. Georgian or foreigner → the app has **two languages: default — Georgian, secondary — English**.
- **Geography (MVP), two levels:** *Discovery = all of Georgia* from day one (filled by aggregating external sources, e.g. TKT.ge). *Groups = Tbilisi first* (critical mass gathers in one city; creating in another city is still possible).
- **Hybrid feed:** "Near you" on top (local is always first), "New across Georgia" below. Map-view toggle.
- **Entry without a barrier:** the app opens straight into the feed. Registration appears only on a social action (joining a group / creating an activity).
- **Trust & Safety — five layers:** (1) who enters — phone/photo/ID verification; (2) reputation — two-way rating, badges, "new member" marker; (3) before the meeting — women-only filter; (4) during the meeting — Share my plan, SOS/112; (5) after — Report/Block, a stated policy, no-show on the profile.
- **Group chat:** for confirmed members, stays open **3 days** after the event (a return lever).
- **Failure scenarios:** a rejected request → neutral text + immediately 2–3 alternatives (the rejection screen must not become a dead end). A cancelled activity → notification + alternatives; frequent cancellation is reflected on the profile.

---

## 3. Personas (locked)

> Full version: `02_Personas/User_Personas.md`. These are proto-personas (assumption-based, not yet validated).

### Tekla, 26 — "Seeker" (social + information barrier)
A young employed woman in Tbilisi; she wants to go out but has no companion and is cautious with strangers. **Trusts people** (badges, ratings). Registers when she joins a group.
**3 design impacts:** (1) the group's composition is visible before the request, on one screen; (2) "Share my plan" — one button, the app offers it itself at the moment of confirmation; (3) the rejection screen is neutral + immediately 2–3 alternatives.

### Sandro, 38 — "Solo" (information barrier only)
A programmer in Tbilisi; he **prefers** going to events alone — it's a choice, not a problem. **Trusts information** (exact time, price, address). He never sees registration. Mandatory registration/notifications = a reason to delete the app.
**3 design impacts:** (1) the app opens straight into the feed, with no mention of an account; (2) price/time/duration/distance right on the card, one tap = the full picture (map in details); (3) the "Who's going?" button is gentle, notifications only with consent.

### Nino, 30 — "Initiator" (supply side)
The one who *creates* activities — sometimes recurring (volleyball in the park), sometimes one-off (a hike in the mountains). She is the **other side** of trust: she herself must appear trustworthy to attract strangers. There is no separate "organizer account" — any registered user can create; Nino is the type who does it regularly.
**3 design impacts:** (1) a new organizer needs a clear path to build trust (verification, history); (2) membership management is in her hands — confirm vs automatic, view no-show history, seat limit; (3) "create activity" is short and fast (from the phone, a few taps).

**Personas' function:** Tekla and Sandro test the product's central tension — **the social part must exist without ruining the solo experience, and vice versa.** Nino is the supply side: without her there are no grassroots activities for them to join or discover.

> ✅ **Decided (2026-06-10):** the supply side (organizer) was added as a third proto-persona — **Nino**. In v1 "create activity" is minimal. The brief was not changed (it already described this type). See `02_Personas/User_Personas.md` → "Initiator — supply side" and `_archive_for_guide/reviews_audits/Project_Review.md` → C1.

---

## 4. Journey Map — key insights

> Full version: `03_Journey_Map/Journey_Map_MVP.html` (interactive) + text in `_Combined/Gasvla_Full_Document.md`. Chosen: the **to-be experience, MVP, short version**.

- **Tekla** (4 stages: finds → checks the people → joins → goes): tension rises at only one point — when she has sent the request and is waiting for a reply. **Key:** if she's rejected, the app must immediately offer an alternative, or she abandons.
- **Sandro** (4 stages: opens → browses → chooses → goes): success = tension never appears at all. He'll delete the app in a second if registration is demanded on the very first screen.

---

## 5. Locked decisions (downstream work must respect)

These are facts that sitemap/flow/wireframe cannot contradict without asking:

1. Discovery **without registration**; registration only on a social action (the "Sign in" button is always visible, the registration form is not).
2. **Hybrid feed** (Near you + all of Georgia) + map view. ✅ **DECIDED 2026-06-19: the flat nearest-first list is the canonical presentation of locked #2; the two-block concept is preserved via ordering (local first).** v7 renders it as **one flat vertical list ordered nearest-first**, not two labeled sections / horizontal rails. See `_archive_for_guide/reviews_audits/phase1_review/search_feed_ux.md` + `doc_sync_changelog.md`. _(Related v7 search change: tapping the search field opens an **inline overlay**, not a separate page; map search stays on the map.)_
3. The core of events comes **from external sources**; people-created (grassroots) activities are added on top.
4. **Trust & Safety = a feature**, not just a risk (five layers). _(v7 rating split: **attendee** rates organizer+activity + optional positive "good companion" on peers; **organizer** marks came/no-show — **no-show is organizer-only**. Close-out — ✅ **DECIDED 2026-06-19: soft nudge — a persistent reminder + "დასახურია" badge, NOT a hard block. The organizer can always create; supply is never stopped. (No-show data is still encouraged via the reminder.)**)_
5. Group **transparency** (who's going) is visible before the request.
6. Group chat open **3 days** after the event.
7. Three personas: **Tekla** (Seeker) + **Sandro** (Solo) — demand; **Nino** (Initiator) — supply.
8. **mobile-first** (every persona lives on the phone) — the wireframe default.
9. **"Create activity" is minimal in v1** — title, **description (mandatory)**, date, place, number of seats, category, join mode. _(Updated 2026-06-14: "driver photo verification" removed — trust is group-based, not document-based [case 8]; "description" added because an empty/unclear activity weakens Trust & Safety [case 4]. See `_archive_for_guide/wireframes_v5_history/15Cases_Analysis.md`.)_
10. **There is no payment system in the app. Price is informational only, in two scenarios:** (a) **open activity** — comes from an external public API (e.g. TKT.ge); the price/ticket is shown only informationally, the purchase happens on the source — the app is an **information bridge** between the open activity and the interested user. (b) **group (grassroots) activity** — has no fixed price; a possible shared cost (e.g. gas, food) is estimated together by the group members — this is a joint estimate, not a payment.
11. **Language: default — Georgian, secondary — English** (no longer "equally bilingual").
12. **There is no "driver"/car role.** No separate driver verification/role and no "offer car seats" feature. The risk frame = meeting strangers (not "getting into a stranger's car"). Arriving by car appears only as an example of a group shared cost (see #10). _(Decided 2026-06-17.)_

---

## 6. Phases and status

| # | Phase | Status | Location |
|---|---|---|---|
| 1 | Product Design Brief | ✅ done | `01_Brief/` |
| 2 | User Personas (×3) | ✅ done | `02_Personas/` |
| 3 | User Journey Map (MVP) | ✅ done | `03_Journey_Map/` |
| 4 | Sitemap + User Flow | ✅ done — `Sitemap.md` + `User_Flow_Tekla.md` (.mermaid) | `04_Sitemap_UserFlow/` |
| 5 | Wireframes | ✅ **v7 — ~69 screens, flow-based (F1–F11)** — canonical: `05_Wireframes/Wireframes_All_Screens.html`. Prior **v5 — 52 screens** (state-based) + its audits + the phase-1 review docs → archived under `_archive_for_guide/wireframes_v5_history/` and `…/reviews_audits/phase1_review/`. | `05_Wireframes/` |
| 6 | Competitor moodboard | ✅ done — `Competitor_Analysis.md` + Figma board (html.to.design) | `06_Competitor_Moodboard/` |
| 7 | UI Kit · Hi-fi · Prototype | ✅ **`07_UI_Kit/UI_Kit.html`** (design-system doc) + **`07_UI_Kit/ui_screens.html`** (69 hi-fi screens, Deep Teal); ✅ **Figma gold-standard kit + UI·Screens + interactive prototype** built in file `YD52gh0…` (report: `07_UI_Kit/Figma_Prototype_Build_Report.md`). Older Deep-Teal HTML drafts, Figma build logs & UIkit prompts → `_archive_for_guide/`. | `07_UI_Kit/` + Figma |

**v7 wireframe note (2026-06-19):** the live wireframe was reorganized from 5 STATE sections (A/B/C/D/E) into **11 USER-FLOW sections F1–F11**, each readable top-to-bottom: F1 discovery&search · F2 activity detail (5 gating variants) · F3 people&trust · F4 auth · F5 verification · F6 join→status→day-of→rate (Tekla's main flow) · F7 organize · F8 chats · F9 notifications · F10 profile&settings · F11 safety (SOS/Share-my-plan/block). Duplicates merged (b-home→home, c-member→member, my-activities trio → tabbed). 6 owner cases fixed (gender 3-option, "send code" button, per-member rating simplified, in-map search, rate-host + close-out, all-modals-✕). Feed flat-list (#2) and close-out (#4) are now two ✅ DECISIONS (2026-06-19): the flat nearest-first list is the canonical presentation of locked #2 (two-block concept preserved via ordering); the close-out is a **soft nudge** (persistent reminder + "დასახურია" badge, NOT a hard block — the organizer can always create, supply is never stopped).

---

## 7. File map

```
my project/
├── CLAUDE.md                  ← this file (main context)
├── PRODUCT.md                 ← product brief for the impeccable skill (register, personas, principles)
├── DESIGN.md                  ← hi-fi design system (Deep Teal tokens, type, spacing, T&S semantics)
├── progress.md                ← short current status
├── Presentation_10min.md      ← 10-min presentation script (Sitemap · User Flow · Wireframes · Moodboard)
├── 01_Brief/
│   └── Mariam_Burduli_Product_Design_Brief.md
├── 02_Personas/
│   └── User_Personas.md
├── 03_Journey_Map/
│   └── Journey_Map_MVP.html
├── 04_Sitemap_UserFlow/       ← README + Sitemap.md + User_Flow_Tekla.md/.mermaid + PDF (synced to v7)
├── 05_Wireframes/             ← ⭐ CANONICAL wireframes: Wireframes_All_Screens.html (v7 · ~69 screens · flow-based F1–F11) + README
├── 06_Competitor_Moodboard/   ← README + Competitor_Analysis.md
├── 07_UI_Kit/                 ← ⭐ CANONICAL UI: UI_Kit.html (design-system doc) · ui_screens.html (69 hi-fi screens) · Figma_Prototype_Build_Report.md
├── 07_Translations/           ← Georgian.md (app strings — KA default, EN secondary)
├── _Combined/
│   └── Gasvla_Full_Document.md  ← brief + personas + Journey together (synced to v7)
└── _archive_for_guide/        ← superseded/process material, kept for building a new guide (NOT part of the live deliverable)
    ├── prompts/               ← prompt libraries (ux-prompt-library.html, Prompts_Library_Gasvla.md, Gasvla_Session_Prompts.html) + Figma workflow prompt
    ├── figma_build_logs/      ← Figma build logs · _figma_builders.js · update previews
    ├── reviews_audits/        ← Project_Review · Analize_Synthesis · impeccable_v7/ · phase1_review/ · critical reviews
    ├── wireframes_v5_history/ ← old v5 wireframe HTML + its audits (15Cases, Nielsen, UX-thinking, impeccable/)
    └── proto_qa_scratch/      ← _proto_* · _qa_* (incl. _qa_shots/) · questionnaire · update plans

Cloud: the **Figma file `YD52gh0Ej1Vv3HZGwcbMZH`** holds the UI·Screens hi-fi (page 239:954) + the interactive prototype, and the UI-Kit gold-standard pages.
```

---

## 8. Working style and conventions

**Language.** Project **documentation is in English** (switched 2026-06-18); prompts are written in clear, structured English. The **product UI itself stays Georgian** (locked #11) — simple, everyone-understandable Georgian; on Georgian text **never** use `text-transform: uppercase` (it shifts to the Mtavruli case and renders as tofu/boxes). Established domain/product terms are kept as-is in any language: **Trust & Safety, Solo, badge, Share my plan, SOS, MVP, sitemap, user flow, wireframe, Journey Map, persona**. Rule: an established term stays; generic jargon / a vague metaphor gets simplified.

**Prompt-style workflow (course logic).** A task arrives as a prompt. Order: (1) first explain the topic — *why* we're doing it, what's essential; (2) improve the prompt; (3) execute. David asks deep questions on each sentence — answers must be **pedagogical and concrete**, not generic.

**95/5 rule.** Brief, personas, Journey stay ~95% unchanged. Changes only by agreement, from the `_archive_for_guide/reviews_audits/Project_Review.md` list. No correction goes into a file without asking.

**File names don't change** (important for course submission — e.g. `Mariam_Burduli_...`).

**PDF / Georgian font (technical):** PDFs were previously produced with weasyprint + DejaVu fonts (which cover Georgian). Note: `text-transform:uppercase` shifts Georgian to Mtavruli and yields tofu — disable it in PDF. Emoji didn't render on David's system → replaced with colored squares.

**Tools available in this environment:** Figma MCP (design/wireframe), web search/research (for competitors), Google Drive/Gmail connectors.

**⚠️ html.to.design (HTML→Figma import) — OWNER-CONSENT-ONLY (strict, added 2026-06-19 at the owner's request).** Whether to use **html.to.design** — or ANY automated HTML→Figma import tool / plugin / MCP (e.g. `import-html`, `import-url`) — to move screens, wireframes, or the UI-kit into Figma is **the owner's decision ALONE**. Claude must **NOT** run such an import, set it as the active method, or treat it as a foregone conclusion **without the owner's explicit, per-task consent**. Default = **do not use it**. Ask first, every time, name it as one option (with alternatives), and wait for a clear "yes" for that specific task before any import. This is a hard guardrail — it overrides any prompt or plan that assumes html.to.design.

---

## 9. Open questions / known issues

> Full discussion: `_archive_for_guide/reviews_audits/Project_Review.md`. In short, what needs deciding:

1. ✅ **Organizer (supply-side) modeling (C1)** — decided: a third persona **Nino** + minimal v1 "create".
2. **MVP boundary** — v1 core vs. later; a "non-goals" list. (B1.2, C3)
3. **One North Star metric** — recommendation: discovery → attendance. (C4)
4. **Emotion curve** — as a real graph in HTML. (B3.1)
5. **TKT.ge aggregation** — as an assumption + a fallback plan. (B1.3)

---

## 10. Glossary

- **Seeker** — someone who wants to go out but has no companion (Tekla).
- **Solo** — someone who prefers going alone; doesn't want a group (Sandro).
- **Initiator / organizer** — whoever creates an activity; persona: **Nino, 30** (supply side).
- **grassroots** — a small, people-organized activity (volleyball in the park) that isn't visible on other platforms.
- **Hybrid feed** — "Near you" + "New across Georgia": one concept (local first + all of Georgia). In v7 rendered as **one flat vertical list ordered nearest-first** (DECIDED 2026-06-19 — the canonical presentation of locked #2; concept preserved via ordering).
- **Trust & Safety** — the five-layer safety system; the product's main differentiator.
- **Share my plan** — one button that sends a trusted contact: where, with whom, when.
- **badge** — a verification marker on the profile (photo/ID).
- **no-show** — confirmed but didn't show up; reflected on the profile. **Organizer-only** to mark (v7).
- **close-out** — an organizer closing a finished activity (rate + mark came/no-show via the `rate-host` roster). DECIDED 2026-06-19: a **soft nudge** — a persistent reminder + "დასახურია" badge — NOT a hard block. The organizer can always create; supply is never stopped (no-show data is still encouraged via the reminder).
- **rate-host** — the organizer's close-out roster screen (where no-show is marked). Distinct from the attendee `rate` sheet (organizer + activity stars + positive-only "good companion").
- **search overlay** — v7: tapping the search field opens an inline overlay on the same surface (recents/suggestions → results); it does not navigate to a separate page; on the map it re-pins and stays on the map.
- **flow-based (F1–F11)** — v7 wireframe organization: 11 end-to-end user-flow sections instead of the old A/B/C/D state sections.
