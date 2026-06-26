# Doc-Sync Changelog — all project docs ⇄ v7 wireframes

> **Date:** 2026-06-19. **Trigger:** the wireframes were rebuilt into **v7** — `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html` (~68 screens, reorganized from 5 STATE sections A/B/C/D/E into **11 USER-FLOW sections F1–F11**). v7 is now the **single source of truth** for the wireframe layer; the older `05_Wireframes/Wireframes_All_Screens_v2.html` (v5, 52 screens, state-based) is the **frozen historical baseline**.
> **Method:** conservative, surgical edits. Foundational docs (brief/personas/journey) got **consistency edits only** — the human narrative was preserved; genuine product-direction changes were **FLAGGED, not silently rewritten**. Meta/system docs were refreshed. Historical audit docs were **marked HISTORICAL** (not deleted) and pointed at v7.
> **Grounding:** v7 HTML (read in full) + `phase1_review/ia_reorg_plan.md` · `search_feed_ux.md` · `critique_cases.md`.

---

## ✅ OWNER DECISIONS (2026-06-19) — the two product-direction changes, now resolved

1. **Feed presentation vs locked decision #2 (hybrid feed) — ✅ DECIDED 2026-06-19.** The hybrid *concept* is unchanged (local always first + all of Georgia). v7 renders it as **one flat vertical list ordered nearest-first** — NOT two labeled sections ("შენთან ახლოს" / "ახალი საქართველოში") and NOT horizontal rails. **Resolution:** the flat nearest-first list is the **canonical presentation** of locked #2; the two-block concept is preserved via **ordering** (local first). The brief/personas/journey keep the two-block *concept* wording (with a footnote). (Sources: `search_feed_ux.md`; v7 `#home` caption "ერთიანი ბრტყელი ლისტი, სექციების გარეშე".)

2. **Organizer close-out — ✅ DECIDED 2026-06-19: soft nudge, NOT a hard gate.** v7's `create-gate-closeout` is a **soft prompt**, not a block: "+ შექმენი აქტივობა" is **always enabled**, the unclosed activity carries a persistent reminder + "დასახურია" badge, and the close-out screen offers "დახურე ახლა" OR "მოგვიანებით — შექმნა გავაგრძელო" (proceeding is allowed). **Resolution:** a persistent reminder + "დასახურია" badge, NOT a hard block — the organizer can always create, supply is never stopped. (No-show data is still encouraged via the reminder.) (Source: `critique_cases.md` Case 5c; v7 `#c-myact-host` + `#create-gate-closeout`.)

**Secondary (already reconciled / owner-accepted, FYI):**
- **Full-activity behavior simplified — ✅ owner-accepted.** Old sitemap/User_Flow described a **time-limited waitlist queue** (მომლოდინეთა სია, R5). v7 ships a simpler **notify-me** ("შემატყობინე გათავისუფლებისას") on `activity-full`. The time-limited queue is now a v1 non-goal. Reconciled in the flow docs + progress.md (open item closed).
- **Rating split (no-show authority).** Attendee `rate` = organizer+activity stars + positive-only "good companion" on peers; organizer `rate-host` = the only place no-show is marked. This refines (doesn't contradict) locked #4.

---

## Per-file changes

### Level 4 — Sitemap & User Flow

**`04_Sitemap_UserFlow/Sitemap.md`**
- Added a **5-tab ↔ 11-flow (F1–F11) mapping table** + tagged each main section with its v7 flow(s); header now points to v7 as canonical.
- Feed section: rewrote to **flat vertical nearest-first list** + chips-global-filter + inline search overlay + in-map search (⚠️ flag #1 noted inline). Activity section: 5 gating variants, notify-me for full (6/6), and the **rating role-split** (attendee vs organizer no-show). My-activities: tabbed ვუერთდები/ვაორგანიზებ + **two gates (verification + close-out)** (⚠️ flag #2 noted inline). Auth: Google/Apple, gender 3-option, "კოდის გაგზავნა". Updated the ASCII sitemap tree accordingly.

**`04_Sitemap_UserFlow/User_Flow_Tekla.md` + `.mermaid`**
- Header maps Tekla's flow to v7 **F6** (crossing F1/F2/F4/F5/F8/F11). Removed the stale "მანქანა არ ჰყავს" (locked #12: no car role).
- Full-group branch: **waitlist queue → notify-me** (R5 relabeled in both the prose and both mermaid diagrams). Added **step 8 — post-event rating** (attendee scope; no-show = organizer-only), with a new `N` node in both diagrams.

**`04_Sitemap_UserFlow/README.md`** — status stub updated from "not yet started" to ✅ done + synced-to-v7 note.

### Level 3 — Journey Map

**`03_Journey_Map/Journey_Map_MVP.html`**
- **Removed `text-transform:uppercase` from `.kicker`** (the kicker text "გასვლა · MVP" is Georgian → Mtavruli/tofu risk; CLAUDE.md §8). Left an explanatory CSS comment.
- Sandro's action cell: "„შენთან ახლოს" ბლოკში" → "ფიდის თავში (ახლოს ჯერ)" — aligns with the v7 flat feed (no labeled block) while keeping "local first".
- Narrative, 4-stage structure and emotion curves left intact (consistent with v7).

### Level 2/1 — Personas & Brief (consistency only; narrative preserved)

**`01_Brief/Mariam_Burduli_Product_Design_Brief.md`**
- Added one footnote at §4.2 flagging the **flat-feed presentation change** (⚠️ flag #1). The locked two-block *concept* wording was deliberately **kept** (not rewritten). No other edits — brief is otherwise consistent with v7 (registration-free discovery, no payment, no car, GEO-default, T&S 5 layers, minimal create with mandatory description).

**`02_Personas/User_Personas.md`** — **no edits.** Reviewed end-to-end; the human narrative (Tekla/Sandro/Nino, women-only, Share my plan, organizer needs no-show history + minimal create) is fully consistent with v7 and contains no stale structural references. Left untouched per the "keep the narrative" rule.

### `_Combined/Gasvla_Full_Document.md`
- Added a top-of-file v7-sync note; mirrored the brief's §4.2 flat-feed footnote (⚠️ flag #1); fixed the same Sandro "ბლოკში" journey cell to "ფიდის თავში (ახლოს ჯერ)". Kept verbatim-concatenation intent.

### Meta / system docs

**`CLAUDE.md`**
- §5 locked decisions: **#2** annotated with the flat-feed FLAG (+ inline-search note); **#4** annotated with the rating split + **close-out gate FLAG**.
- §6 phases table: wireframes row → **v7 (~68 screens, flow-based F1–F11)** canonical, v5 = historical; replaced the stale "Phase 5 entry note" with a **v7 wireframe note** (F1–F11 summary + 6 owner cases + the two flags).
- §7 file map: added the **`08_Final_…/` canonical block** (Wireframes_All_Screens.html, phase1_review/, impeccable_v7/); relabeled `05_Wireframes/` and `Analize_Synthesis.md` as HISTORICAL.
- §10 glossary: hybrid-feed entry now notes the flat-list rendering; **new terms** added — close-out, rate-host, search overlay, flow-based (F1–F11); no-show marked organizer-only.

**`PRODUCT.md`**
- Product Purpose: feed line notes the flat-list presentation (concept unchanged, ⚠️ flag #1). Added a **rating-roles paragraph** (attendee vs organizer no-show + close-out gate ⚠️ flag #2). Personas/principles/anti-refs unchanged.

**`DESIGN.md`**
- Header now points to **v7 as canonical wireframe source** (v5 = frozen baseline).
- Components section: added a **v7 patterns block** — flat feed, chips-only filtering, inline search overlay, kv strip, `rate-host` close-out roster, attendee `rate`, dual create-gate (incl. close-out), all-modals-full-page-with-✕, map "≣ სია" opt-in. Tokens/type/color untouched.

**`progress.md`**
- "Where we are" rewritten: **v5→v7** with the two FLAGS surfaced; phases table + Phase-5 section now lead with v7 canonical and keep v5 as a HISTORICAL subsection. **Waitlist open item closed** (resolved as notify-me).

**`Analize_Synthesis.md`** — added a prominent **HISTORICAL banner** (it documents the v5 52-screen Figma rebuild). Pointed to v7; noted that Design Standard / usability findings / use_figma gotchas remain live for hi-fi. The 52-screen tables and Figma IDs are explicitly framed as the v5 record.

### `05_Wireframes/*` — marked HISTORICAL (not deleted), pointed at v7

Added a HISTORICAL banner (canonical = v7 `08_Final_…/Wireframes_All_Screens.html`) to:
- `Final_Audit_PreFigma.md` · `Impeccable_Design_Audit.md` · `Audit_Nielsen_2Screens_v2.md` · `Figma_Lead_Review_Audit.md` · `Figma_Review_and_Refactor_Plan.md` · `Figma_Comments_Verification.md` · `15Cases_Analysis.md` · `README.md`.
- `15Cases_Analysis.md` additionally notes which of its conclusions shifted in v7 (notify-me; organizer-only no-show), while confirming "description mandatory" still holds.
- Left as-is (already forward-pointing / not v5-stale): `Figma_Comments_Reverify_Prompt.md` (its Track C produced v7), `Gasvla_UX_Thinking_Process.html`, the `impeccable/` sub-reports.

---

## Stale-reference sweep (verification)

- No live doc presents "52 screens" / "v5" / "A/B/C/D states" as the **current** wireframe — every such mention is now framed as HISTORICAL with a v7 pointer.
- No `text-transform:uppercase` remains active on Georgian text (Journey Map fixed; only an explanatory comment remains).
- No doc still describes the feed as two labeled blocks / horizontal rails as the current structure without the flat-feed flag.
- Full-activity waitlist queue → notify-me reconciled everywhere it appeared (Sitemap, User_Flow ×2 diagrams, progress.md).

**Files touched: 21.** **Owner FLAGS: both now ✅ DECIDED (2026-06-19) — flat feed #2 = canonical presentation of locked #2 (concept preserved via ordering); close-out #4 = soft nudge (persistent reminder + "დასახურია" badge, NOT a hard block — organizer can always create). + 1 secondary owner-accepted (waitlist→notify-me).** _(The per-file entries above record the original 2026-06-19 doc-sync pass, when these were still open flags; the OWNER DECISIONS section at the top now carries the resolutions.)_
