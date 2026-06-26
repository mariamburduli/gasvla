# PROMPT — Re-verify the Figma comment review (no gemini) + Independent Impeccable design audit

> გამოიყენე ეს პრომტი ახალ სესიაში. სამი track აქვს, ამ თანმიმდევრობით:
> - **TRACK A** — გადაამოწმოს `05_Wireframes/Figma_Review_and_Refactor_Plan.md`: თავიდან წამოიღოს Figma კომენტარები, თითო მიაბას **ზუსტ UI ელემენტს / ფეიჯს / სქრინს**, **თავად თარგმნოს (gemini-ის გარეშე)**, და შეადაროს დოკუმენტს.
> - **TRACK B** — სრულიად ცალკე: გაუშვას **Impeccable**-ის მეთოდები მკაცრი/ადვერსარული აუდიტისთვის, **ცალკე აგენტებად**, რომლებიც **ცალკე რეპორტებს** ქმნიან.
> - **TRACK C** — A+B-ის შემდეგ: რეალური hands-on დახვეწა `08_Final_Working_on_Wireframes_&_Ui/`-ში (wireframe 100% → UI screens → UI-kit + Figma გეგმა).
> A და B ერთმანეთის შედეგს არ უზიარებს (იზოლაცია განზრახ — „two independent assessments"); **C იყენებს A+B-ის გასწორებულ findings-ს, როგორც სამუშაო input-ს.**

---

## ROLE & GOAL
You are independently **re-verifying** an existing review document. Do NOT trust the prior translations (they were made with gemini and the owner wants them re-checked). Re-fetch the Figma comments from scratch, re-map each to the exact UI element it is pinned to, **translate each comment yourself directly from Georgian to English** (you read Georgian — do NOT call gemini or any external translator), then **diff your fresh results against the document** and report every discrepancy.

## INPUTS
- **Figma file key:** `YD52gh0Ej1Vv3HZGwcbMZH` (Gasvla — Wireframes).
- **Document under review:** `05_Wireframes/Figma_Review_and_Refactor_Plan.md` (the canonical ledger; it has 28 comments, each mapped to a screen + element, with gemini translations, priorities, and a refactor backlog).
- **Comments source:** Figma REST API `GET https://api.figma.com/v1/files/YD52gh0Ej1Vv3HZGwcbMZH/comments` with header `X-Figma-Token: <PAT>`. **The Figma MCP cannot read comments and the Plugin API can't either — REST is the only way.** Ask the owner for a fresh Personal Access Token (the previous one was revoked); tell them to revoke it again after. Use it only for the read; never write it to any file.

## STEPS
**1. Read the document.** Read `05_Wireframes/Figma_Review_and_Refactor_Plan.md` fully so you know exactly what you are verifying (its §4 ledger and §8 raw pin table are the key parts).

**2. Re-fetch the comments.** Call the REST endpoint above. Confirm the count and that the fetch is HTTP 200. Capture, per comment: `id`, `user.handle`, `created_at`, `resolved_at`, `parent_id`, `message` (verbatim Georgian), and `client_meta` (`node_id` + `node_offset`). Note any comment that is **new, resolved, edited, or has replies** since the document was written.

**3. Map each comment to its exact element / page / screen.** Get the file structure with the Figma MCP `get_metadata` (nodeId `0:1`). Build a node tree with **absolute** coordinates, then for each comment compute the pin's absolute point (`node_abs(node_id) + node_offset`) and find the **nearest named element** (instance/text/frame). For each comment report: the **state section** (A/B/C/D), the **screen** (the `PAGE ·` / `MODAL ·` frame), and the **specific element** — plus a confidence flag (`inside` = pin on the element; `Npx away` = pinned in a gutter, lower confidence). Skip generic containers (Content, scroll, Sheet, msheet, Status Bar) when naming the element.

**4. Translate each comment YOURSELF (no gemini).** Translate the verbatim Georgian to clear, faithful English. Keep established UI/UX terms in English (segment control, chips, state, modal, full-page modal, action sheet, primary button, empty state, step, indicator, icon, burger menu, back, view all, viewport, radio, disable, check/X icon buttons, result). Do not soften or embellish critique. Preserve the original Georgian alongside your translation.

**5. Diff against the document.** For every comment, compare your fresh result with the document's row on four axes:
   - **Translation** — does the doc's English match your meaning? Flag mistranslations, drift, or softening.
   - **Element mapping** — does the doc's element/page/screen match yours? Flag wrong or low-confidence mappings.
   - **Coverage** — any comment missing from the doc, or any doc row with no live comment (stale)?
   - **Interpretation & priority** — do you agree with the doc's read and 🔴/🟡/🟢/❓ priority? Flag disagreements with a reason.

**6. Output a verification report.** Write `05_Wireframes/Figma_Comments_Verification.md` containing:
   - A header: fetch result (count, HTTP, date), translator = "self (no gemini)", and how mapping was done.
   - A **full table**: `# · state · screen · element (confidence) · 🇬🇪 original · 🇬🇧 your translation · doc's translation · match? (✅/⚠️/❌)`.
   - A **discrepancy list**: only the rows where translation, mapping, coverage, or priority differ — each with what the doc says, what you found, and the correction.
   - A **verdict**: is the document accurate as-is, accurate with minor fixes, or does it need a re-issue? List the exact edits needed in `Figma_Review_and_Refactor_Plan.md` (do NOT apply them unless the owner says so).
   - Anything you could not verify (e.g. a pin you couldn't resolve) stated explicitly.

## TECHNICAL NOTES / KNOWN GOTCHAS (save time)
- `get_metadata` on `0:1` is large and will be saved to a results file — extract the XML and **wrap it in a single synthetic root** (`<root>…</root>`) before parsing: it has trailing content after `</canvas>` and otherwise throws `ParseError: junk after document element`.
- Node `x`/`y` in the metadata are **relative to the parent**; accumulate down the ancestor chain to get absolute coordinates. `node_offset` is relative to the comment's `node_id`.
- Some comments are pinned to **section nodes** (e.g. `57:2` = state A, `57:3` = state B) or in gutters — resolve those by **nearest** screen/element, not containment, and mark them low-confidence.
- `python3` is available for the coordinate math. `timeout` is NOT on macOS (use `gtimeout` or omit).
- **Do not use gemini** for translation in this task — that is the entire point of the re-verification.

## QUALITY BAR — Track A (comment re-verification)
- [ ] Comment count re-confirmed live; new/resolved/edited comments noted.
- [ ] Every comment independently translated by you (no gemini), original Georgian preserved.
- [ ] Every comment mapped to state · screen · element with a confidence flag.
- [ ] Every discrepancy vs the document listed with a concrete correction.
- [ ] Clear verdict + exact edit list; nothing changed in the source doc without approval.

---

# TRACK B — Independent Impeccable design audit (separate agents, separate reports)

> **This track is INDEPENDENT of Track A.** Different goal, different agents, different output. Do **NOT** merge its findings into `Figma_Comments_Verification.md` or into the comment ledger. Run it as a **fan-out of separate, individually-scoped subagents** — each runs **ONE** Impeccable method and writes its **OWN standalone report**. Keep them isolated (no shared context): this mirrors Impeccable's own "two independent assessments so one doesn't bias the other" principle and produces harsher, less-anchored critique.

### Prerequisites & what to audit
- `PRODUCT.md` + `DESIGN.md` exist at the repo root (Impeccable `init` already done) — every Impeccable method reads them. If missing, run `/impeccable init` first.
- Impeccable audits code / live pages, not Figma directly. The **reviewable artifacts (proxies for the screens — Figma was imported from these)**:
  - **Primary:** `05_Wireframes/Wireframes_All_Screens_v2.html` (52 screens) — serve it (`file://` or a tiny static server) for the browser-automation passes.
  - **Secondary:** `07_UI_Kit/UI_Kit.html`.
  - *(Once hi-fi exists, re-run the whole track on the hi-fi artifacts — many color/theming/slop rules only become meaningful then.)*
- **Strict mode:** every agent audits **adversarially** — score harshly, assume nothing, list every issue, give no benefit of the doubt. Cite the screen + element for each finding.
- **Respect locked decisions** (`CLAUDE.md §5`): never propose re-adding a driver/car role, in-app payment, or "equal bilingual"; Georgian is default. **Flag, don't fix** — no design changes in this track.

### Spawn these as SEPARATE agents (one Impeccable method each)
Each writes a standalone report to `05_Wireframes/impeccable/<name>.md`.

- **Agent B1 — `/impeccable critique`** (design-quality review). Run its two independent assessments (LLM design review + the detector) and merge into a prioritized list. Output per the command's structure: **AI-slop verdict PASS/FAIL** (with concrete tells), **Nielsen heuristic scores** (10 dimensions, 0–4), **cognitive-load failure count**, **3–5 priority issues** (what / why / fix), and **open questions to resolve before ship**. → `impeccable/critique.md`.
- **Agent B2 — `/impeccable audit`** (technical quality, 5 dimensions: Accessibility [WCAG contrast, ARIA, keyboard nav, semantic HTML], Performance, Theming, Responsive, Anti-patterns), each finding tagged **P0–P3**. **Georgian-specific checks:** confirm **no `text-transform:uppercase` on Georgian** (Mtavruli → tofu, per `CLAUDE.md §8`), the font fully covers Georgian, and both GEO + EN render without clipping. → `impeccable/audit.md`.
- **Agent B3 — Slop detector** — run `npx impeccable detect` on the HTML artifacts (41 deterministic rules + flag the 5 that need LLM review). Emit JSON + a human summary. Note that many color/gradient/theming rules **won't fire on grayscale wireframes** — mark those **"defer to hi-fi"** rather than passing them silently. → `impeccable/detect.md`.
- **Agent B4 — `/impeccable harden`** (edge cases). Focus on **i18n** (GEO↔EN string-length differences, longest-word overflow, RTL N/A), error/empty/loading states, text overflow, long names/titles. Highly relevant given the bilingual + Georgian requirement. → `impeccable/harden.md`.
- **Agent B5 — `/impeccable distill`** (ruthless subtraction) — what to remove to cut clutter; pairs with the lead's density notes (attendee row, feed). → `impeccable/distill.md`.
- **Agent B6 — `/impeccable clarify`** (UX copy) — review the Georgian microcopy (labels, empty states, errors, CTAs) for clarity and tone per `DESIGN.md`/`PRODUCT.md`. → `impeccable/clarify.md`.

### Then ONE synthesis agent (separate from B1–B6 and from Track A)
- Write `05_Wireframes/Impeccable_Design_Audit.md`: merge the six reports into a single **prioritized backlog (P0–P3)**, de-duplicate, and **cross-reference against the lead's 28 comments** — mark each Impeccable finding as **CONFIRMS** a lead comment (cite C#), **NEW** (lead didn't raise it), or **CONTRADICTS** (with reasoning). Keep this file **strictly separate** from Track A's outputs.

### QUALITY BAR — Track B
- [ ] Each Impeccable method ran as its own isolated agent with its own report under `05_Wireframes/impeccable/`.
- [ ] Strict/adversarial scoring; every finding cites screen + element and a P0–P3 (or 0–4) rating.
- [ ] Grayscale-only / hi-fi-only checks explicitly marked "defer to hi-fi", not silently passed.
- [ ] Georgian checks done (no uppercase-transform, font coverage, GEO/EN no clipping).
- [ ] Synthesis cross-references the lead's comments (CONFIRMS / NEW / CONTRADICTS) and stays separate from Track A.
- [ ] Flag-only — no design changes applied; locked decisions respected.

---

# TRACK C — Hands-on refinement in `08_Final_Working_on_Wireframes_&_Ui/`

> **Run this AFTER Tracks A + B** — their corrected comment ledger and the Impeccable audit are the inputs that drive the edits. This is where the real design iteration happens, **in HTML, before anything is touched in Figma.** Work **only inside `08_Final_Working_on_Wireframes_&_Ui/`**; treat `05_Wireframes/` and `07_UI_Kit/` as the frozen clean baseline (do not edit them). No Figma changes until Phase 3's plan is approved.

### Files in the folder (each = one phase target)
- `Wireframes_All_Screens.html` — the 52-screen v5 wireframe (low-fi). → **Phase 1**
- `potential_real_UI_screens.html` — Deep Teal hi-fi, 10 screens (`oklch` tokens). → **Phase 2**
- `UI_Kit.html` — Foundations / Atoms / Molecules / Organisms (already has Segmented + Chips). → **Phase 3**

> Work strictly **one phase at a time** — finish each before starting the next; each feeds the next.

### Phase 1 — Perfect the wireframes (100%)
Edit `Wireframes_All_Screens.html` only. Apply every confirmed finding from Track A's corrected ledger + Track B's audit + the owner's locked directives. Keep it low-fi (grayscale, structure-first). **"100% ideal" = ALL of:**
1. **No missing states/screens:** add verification result (success + fail); split phone verify into enter-number → SMS-code; ID front → back capture; search active vs results. (C7, C13, C16, C17)
2. **Segmented → chips everywhere** — the 5 controls (Signup, Filters ×2, Profile-Verified, Create); define the select model (filter "Type" group/open = single-select). (C5, C11, C24)
3. **Modals reframed** per directive: all modals → full-page; results & heavy/keyboard forms → full page; SOS / Block / Login-Error confirm dialogs flagged for the owner (likely stay compact). (C10, C25)
4. **Filter + Search flow** fully refactored: filters as a full page; chips not segments; Clear + Apply grouped at the bottom; search states (active = recent/frequent → results hides recent → no-results). (C5, C6, C7)
5. **Home feed IA:** curated horizontal rails + "View all"; label the hybrid blocks ("Near you" / "New across Georgia"); cap full cards (~2). (C1)
6. **Per-screen hygiene:** one primary button per screen; remove the duplicate step indicator; settings = gear (not burger); map "Return to list" → top Back; Manage accept/decline → colored check/X icon buttons; create-gate action-first + empty state, remove "Later"; structured activity metadata (Date / Start / Duration / Fee); lighter attendee row + star on rating; clarify the Day-of `Note`. (C2, C3, C8, C9, C12, C15, C18, C19, C20, C21, C26)
7. **Re-check locked decisions** (`CLAUDE.md §5`): registration-free discovery; Trust & Safety 5 layers; hybrid feed; **no driver/car role**; **no in-app payment** (price informational only — open = external API, group = shared cost estimate); **GEO-default language**; and **NO dead-ends** (every terminal/error/empty screen has a forward CTA).
8. **Resolve the 4 open clarifications** (C10 scope, C19 target, C27 chat bubbles, C28 rate selector) — or apply a sensible default and mark it clearly.
- **Exit check:** still ≥52 screens, every screen reachable, no dead-ends, every change traceable to a comment ID / directive.

### Phase 2 — Update the real UI screens (Deep Teal)
Edit `potential_real_UI_screens.html`. Re-flow the hi-fi screens to match the perfected Phase-1 wireframe and the UI-kit components, applying Deep Teal tokens (`oklch`). Expand beyond the current 10 to cover the core flows (discover → activity → who's-going → join → verify → create → manage → chat → rate, plus the key error/empty states). This is the **"potentially real result"** preview — what Figma should look like.

### Phase 3 — UI-kit changes + Figma transfer plan
Edit `UI_Kit.html` to match what Phases 1–2 actually use: segmented→chips usage + guidance, the full-page-modal pattern, the activity-card metadata block, rating-with-star, correct Lucide icons (filter / settings / back), empty-state-with-CTA, and all component states. **Then write a Figma transfer plan** (still no Figma edits): variables/styles + component mapping following the owner's Figma variable convention (Primitive `Role/Step`, Semantic `Role/State`), the screen build order, and which UI-kit component maps to which Figma component.

### Track C constraints
- Edit **only** inside `08_Final_Working_on_Wireframes_&_Ui/`; `05_` and `07_` stay frozen as the baseline.
- **Flag-only** on anything that contradicts a locked decision — surface it, don't silently apply.
- One phase fully done before the next: wireframe → 100% → then UI screens → then UI kit + Figma plan.
