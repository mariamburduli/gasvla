# Phase-1 UX Redesign — Search interaction & Feed structure

> Scope: two interaction problems the owner flagged on `Wireframes_All_Screens.html`. PLAN ONLY — no files edited. Grounded in the current wireframe (`08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html`), `PRODUCT.md`, `DESIGN.md`, and locked decision #2 (hybrid feed = "ახლოს შენთან" + "ახალი საქართველოში" + map toggle — two-block concept LOCKED, visual presentation flexible).
>
> Georgian copy below reuses strings already in the wireframe. No `text-transform:uppercase` anywhere (Mtavruli/tofu rule).

---

## Current state (what exists today — facts from source)

**Search.** Tapping the search field on `#a-home`/`#b-home` (lines 164/398) navigates to a separate full **PAGE** `#search` (line 233) with a back `‹`. From there, typing leads to two more full pages: `#search-results` (1137) and `#search-empty` (1101). The map view `#map` (197) carries the *same* search field — tapping it (per owner) yanks the user off the map onto the list. So search today = **page → page → page**, and from the map it **destroys map context**.

**Feed.** `#a-home`/`#b-home` stack, top to bottom: category chips `.ttabs` (ყველა/ლაშქრობა/სპორტი/მუსიკა/ღვინო) → horizontal rail **"ამ კვირაში"** → horizontal rail **"ცოტა ადგილია დარჩენილი"** → vertical block label **"ახლოს შენთან"** (2 full cards) → horizontal rail **"ახალი საქართველოში"**. Three horizontal rails + one vertical block on one screen. The chips have **no defined filter relationship** to any of these sections, and there is no rule for an empty section.

**Already-correct reference patterns** (reuse, don't reinvent):
- `#home-filtered` (1113): removable filter chips (`ჯგუფური ✕`) + count "**8 შედეგი**" + a **flat vertical list** + "გასუფთავება". This already proves the plain vertical list works — it is the target model for Problem B.
- `#home-empty` (1236): `statebox` + forward CTAs "მანძილის გაფართოება — 10 კმ" / "ფილტრების გასუფთავება" (no dead-end).
- `#search-empty` (1101): "ვერაფერი მოიძებნა „...“-ზე" + "ფილტრების გასუფთავება".

---

# PROBLEM A — Search interaction

## Recommended model: inline search **overlay**, never a route change

Tapping the search field must **never navigate**. It expands an overlay **in place**, anchored to the same search bar, over the current context. Results **replace the list inline** on the feed; on the map they **re-pin the map** and keep map context. The dedicated `#search`, `#search-results`, `#search-empty` PAGES are **demoted to states of the overlay**, not destinations.

This directly satisfies the three Design Principles in `PRODUCT.md`: §1 "აღმოჩენა ბარიერის გარეშე" (no jarring jump), §3 "ჩიხი არ არსებობს" (no-results forwards), §4 "ინფორმაცია ჯერ" (stay in context).

### A.1 — Search states (one component, five states)

```
S0 idle field        → "მოძებნე აქტივობა"  (resting bar in topbar; current look)
S1 focused overlay   → bar lifts to top, ✕ appears; below: ბოლოდროინდელი + ხშირად ეძებენ
S2 typing/suggest    → live suggestions (query completions + matching titles) under the bar
S3 results (inline)  → overlay collapses to a thin active-search bar; list/map updates in place
S4 no-results        → inline statebox in the SAME surface + forward CTAs (never a new page)
```

State transitions:
- **S0 → S1**: tap field → overlay fades/slides in (150–250ms, `DESIGN.md` Motion; `prefers-reduced-motion` → instant). Keyboard opens. Background context (feed or map) stays mounted underneath, dimmed slightly — it is **not** unmounted/replaced.
- **S1 → S2**: first keystroke → recents/popular **collapse**, replaced by live suggestions. (This is the existing C7 intent — "ძებნა დაიწყო → ბოლოდროინდელი აღარ ჩანს" — but expressed as an overlay swap, not a page nav.)
- **S2 → S3**: submit (return) OR tap a suggestion → overlay dismisses, keyboard closes, the **underlying surface filters in place** (feed list re-renders / map re-pins). A persistent thin bar shows the active query + ✕.
- **S3 → S4**: 0 matches → the same surface shows an inline `statebox` (reuse `#search-empty` copy) + forward CTAs.
- **Any → S0**: ✕ or Back clears the query and restores the unfiltered surface (see A.4).

### A.2 — From the FEED (idle → focused → results)

```
S1 focused overlay (over feed)        S3 results inline (feed filtered)
┌─────────────────────────┐          ┌─────────────────────────┐
│ [‹/✕]  ლაშქრობა|       │ ← bar up │ [‹] „ლაშქრობა" ✕  [⏷]│ ← thin active bar
├─────────────────────────┤          ├─────────────────────────┤
│ ბოლოდროინდელი ძიებები  │          │ 6 შედეგი      დახ. ▾  │
│  ↺ ლაშქრობა            │          │ ┌─────────────────────┐ │
│  ↺ ღვინის დეგუსტაცია   │          │ │ [img] ლაშქრობა მთა… │ │
│ ხშირად ეძებენ          │          │ │ ხვალ·10:00 3.2კმ ★4.7│ │
│ [ლაშქრობა][იოგა][კონც.]│          │ └─────────────────────┘ │
│ ────────────────────── │  typing  │ ┌─────────────────────┐ │
│ (S2) წინადადებები:     │  ──────► │ │ [img] სამთო ლაშქრობა│ │
│  🔍 ლაშქრობა მთაწმინდა │          │ └─────────────────────┘ │
│  🔍 ლაშქრობა გუდაური   │          │   (feed replaced in place│
└─────────────────────────┘          │    — NO page swap)       │
      [keyboard]                      └─────────────────────────┘
```

- The overlay reuses `#search`'s existing content verbatim — "ბოლოდროინდელი ძიებები" rows (`.lrow` + `↺`) and "ხშირად ეძებენ" chips. Nothing new to design; it just renders **as an overlay layer over the feed**, not as a routed page.
- On submit, the **home feed list itself** updates to the result set. Visually this is the same as `#home-filtered` / `#search-results` cards, but the user never left the home surface. The thin active bar (query + ✕) sits where the resting search bar was; `⏷ დახარისხება`/`ფილტრი` stays reachable.

### A.3 — From the MAP (keep map context — the owner's core complaint)

Search on the map **must not dump to a list.** The overlay opens over the map; on submit, the **map stays the surface** and re-pins to matches.

```
S1 overlay over map                   S3 results ON the map (context kept)
┌─────────────────────────┐          ┌─────────────────────────┐
│ [✕]  ჯაზი|             │          │ [‹] „ჯაზი" ✕     [≣ სია]│ ← toggle to list, opt-in
├─────────────────────────┤          │        • (re-pinned)    │
│ ბოლოდროინდელი / ხშირი  │          │   •        •            │
│ (same recents/popular)  │          │      •  ← only matches  │
│   (map dimmed behind)   │          │ ┌──────────────────────┐│
└─────────────────────────┘          │ │[img] ჯაზის საღამო… ││ ← map result card
   [keyboard]                         │ │ ხუთ·20:00            ││   (existing .mcard)
                                      │ └──────────────────────┘│
                                      │   "მოძებნე ამ არეალში"  │ ← existing .mtop chip
                                      └─────────────────────────┘
```

- Submit on map → keyboard closes, overlay dismisses, **map pins filter to matches**, the existing `.mcards` carousel (line 203) shows matching cards. The existing `.mtop` "მოძებნე ამ არეალში" chip re-runs search within the current viewport.
- A **`≣ სია`** affordance lets the user switch to the list **only if they choose** — it is opt-in, not forced. (Today the map's `‹` "სიაში დაბრუნება", line 197, is the *only* path and it is involuntary on search; this fixes exactly that.)
- If 0 pins match → small inline note over the map ("ამ არეალში ვერაფერი მოიძებნა · გააფართოვე არეალი / გაასუფთავე"), map stays put. No forced list page.

### A.4 — Back / cancel semantics (precise)

| User is in | Taps ✕ (in bar) | Taps Back `‹` / hardware back |
|---|---|---|
| **S1 focused** (no query yet) | restore S0 idle, close overlay, **stay on same surface** | same — close overlay, stay on surface |
| **S2 typing** | clear text → back to S1 (recents/popular) | clear text → back to S1 |
| **S3 results** (feed) | clear query → unfiltered feed (S0) | clear query → unfiltered feed |
| **S3 results** (map) | clear query → all pins return, stay on map | clear query → all pins return, stay on map |

Rule: **Back never leaves the current surface** while a search is active — it peels one layer (results → query → overlay → idle). This removes the "new page" feeling entirely. Leaving home/map happens only via the tab bar or opening an activity card — never as a side effect of search.

### A.5 — What changes in the wireframe (build notes)

- Keep `#search` markup, but relabel it conceptually as **"search overlay (focused)"** rendered over the feed/map, not a standalone page. Add a `✕` (close) in addition to `‹`.
- `#search-results` → **"feed/map in results state"**, not a route. Same cards.
- `#search-empty` → inline state within that surface (it already has the right copy).
- Map (`#map`): on search submit, do **not** route to list; re-pin + show map result cards; add an opt-in `≣ სია` control.
- Carry-forward (Phase 2/3): real overlay transition + focus trap + `Esc`/back handling belong with the semantic-HTML and focus-state items already flagged in the v6 carry-forward (D1/D3).

---

# PROBLEM B — Feed structure

## Recommended model: one vertical scroll; hybrid blocks as light vertical subsections; at most ONE curated strip

Collapse the three horizontal rails + one vertical block into a **single, primarily vertical scrollable list**. The two LOCKED hybrid blocks — **"ახლოს შენთან"** and **"ახალი საქართველოში"** — become **light labeled sections, both vertical** (the same `.ecard` stacked, exactly like the existing "ახლოს შენთან" block at line 180 and like `#home-filtered`). This honors locked #2 (two blocks stay) while fixing the owner's complaint (no rail/vertical mix).

**Horizontal rails: keep at most ONE, optional, and only as a small curated "გამორჩეული" strip at the very top.** The two content rails ("ამ კვირაში", "ცოტა ადგილია დარჩენილი") are **demoted** — their value (timeliness, scarcity) is preserved as **inline badges on the cards** inside the vertical list (e.g. "ხვალ", "4/6 ადგილი"), not as separate horizontal sections. If the owner wants zero rails, drop the strip too — the design works either way; default recommendation is **one optional strip, off by default**.

### B.1 — Feed layout (default, unfiltered)

```
┌───────────────────────────────────┐
│ [მოძებნე აქტივობა        ] [⛛]   │  search + filter (funnel)
│ (ყველა)(ლაშქრობა)(სპორტი)(მუსიკ.) │  category chips — sticky
├───────────────────────────────────┤
│ ★ გამორჩეული   (OPTIONAL 1 strip) │  ← only curated rail that may survive
│ [▢ card][▢ card][▢ card] →        │     (small; off by default)
├───────────────────────────────────┤
│ ახლოს შენთან                      │  ← LOCKED block 1, VERTICAL
│ ┌───────────────────────────────┐ │
│ │ [img] ლაშქრობა მთაწმინდაზე ჯგ.│ │
│ │ ხვალ·10:00 · 3.2კმ · ★4.7     │ │
│ │ ◉◉ 12 მიდის                   │ │
│ └───────────────────────────────┘ │
│ ┌───────────────────────────────┐ │
│ │ [img] ღია მიკროფონი      ღია  │ │
│ │ ხუთ·21:00 · 5.1კმ · ★4.5      │ │
│ │ 9 დაინტერესებულია             │ │
│ └───────────────────────────────┘ │
│            ნახე ყველა →            │  (only if block is truncated)
├───────────────────────────────────┤
│ ახალი საქართველოში                │  ← LOCKED block 2, VERTICAL
│ ┌───────────────────────────────┐ │
│ │ [img] ჯაზის საღამო — ბათუმი   │ │
│ │ პარ·21:00                     │ │
│ └───────────────────────────────┘ │
│ ┌───────────────────────────────┐ │
│ │ [img] ფოტო-გასეირნება — ქუთაისი│ │
│ └───────────────────────────────┘ │
│              … scroll …            │
├───────────────────────────────────┤
│            🗺  რუკა                │  map toggle (existing .mappill)
└───────────────────────────────────┘
  [აღმოაჩინე][ჩემი][შეტყ.][ჩატ.][ანგ.]
```

- Both blocks use the **same vertical `.ecard`** that already renders in "ახლოს შენთან" (line 180). "ახალი საქართველოში" simply switches from a rail to the same stacked cards.
- Section labels are light (`.blocklabel`, line 105) — a quiet text header, not a heavy band. The whole screen reads as **one column** the user thumbs through; the labels are wayfinding, not walls.
- "ნახე ყველა →" appears **only when a block is truncated** (e.g. show 3, link to the rest) — it is not a rail header.

### B.2 — How the category chips filter (the explicit rule the owner asked for)

The chips (ყველა/ლაშქრობა/...) are a **global filter over the entire feed**, applied uniformly to every block. One source of truth.

- **ყველა** = no category filter → both blocks render normally (+ optional strip).
- **Any category** (e.g. ლაშქრობა) → filters **every** section to that category simultaneously:
  - "ახლოს შენთან" shows only nearby ლაშქრობა.
  - "ახალი საქართველოში" shows only ლაშქრობა across Georgia.
  - the curated "გამორჩეული" strip either filters to the category **or hides** (simpler: hide it when a category is active — curation is editorial, not filterable). **Recommendation: hide the strip on any active category.**
- Chips and the filter sheet (`#filter`) **compose** (AND): chip narrows category, sheet narrows type/distance/price/time/women-only. The active-filter chip row (from `#home-filtered`, line 1117) shows the combined active filters with `✕` to remove each.
- When **any** category ≠ ყველა or any sheet filter is active, the feed may collapse the two-block framing into a **single flat ranked list** with a count — exactly `#home-filtered`'s "**8 შედეგი**" pattern (line 1118). Rationale: once the user is filtering, the near/Georgia split adds noise; a ranked list (near-first, per locked #2's "local is always first") is cleaner. **Blocks for browsing; flat list for filtering.**

```
ყველა (browse)            ლაშქრობა (filtered)
┌───────────────────┐     ┌───────────────────┐
│ ★ გამორჩეული →   │     │ (ლაშქრობა ✕)(10კმ✕)│ active chips
│ ახლოს შენთან      │     │ 8 შედეგი    გასუფ. │ count + clear
│  ▢ card           │     │  ▢ ლაშქრობა მთაწ.  │
│  ▢ card           │     │  ▢ სამთო ლაშქრობა  │ flat ranked,
│ ახალი საქართველოში│ ──► │  ▢ ლაშქრობა გუდაური│ near-first
│  ▢ card           │     │  ▢ …               │
└───────────────────┘     └───────────────────┘
 two LOCKED blocks         one flat list (#home-filtered)
```

### B.3 — Empty subsection (one block has 0, the other has data)

**Collapse the empty block entirely — do not show an empty shell.** If "ახლოს შენთან" has 0 (e.g. user is in a quiet area) but "ახალი საქართველოში" has results, hide the near label+block and render only the Georgia block, with **one quiet inline line** at the top so the absence is explained, not silent:

```
┌───────────────────────────────────┐
│ ℹ ახლომახლო ჯერ ცარიელია — აჩვენე │  one quiet inline strip
│   მთელი საქართველო. [გააფართოვე]  │  (forward, not dead-end)
├───────────────────────────────────┤
│ ახალი საქართველოში                │  ← the block that HAS data
│  ▢ card  ▢ card  …                │
└───────────────────────────────────┘
```

Rule: **a labeled section never renders with zero cards under it.** Either it has content, or it is replaced by a one-line "this area is empty → broaden / see Georgia" affordance. (Same philosophy as `#home-empty`, line 1236, but scoped to a single block instead of the whole feed.)

### B.4 — Fully-empty feed (every block + filter returns 0) — no dead-end

Reuse `#home-empty` (1236) and `#home-offline` (1222) — they already get this right. Distinguish **filter-empty** from **area-empty** from **offline**:

```
FILTER-EMPTY (filters too tight)        AREA-EMPTY (genuinely nothing nearby)
┌───────────────────────────┐           ┌───────────────────────────┐
│ (ჯგუფური✕)(2კმ✕)        │           │ [მოძებნე…]          [⛛]  │
│ ┌───────────────────────┐ │           │ ┌───────────────────────┐ │
│ │ ამ არეალში ჯერ        │ │           │ │ ამ არეალში ჯერ        │ │
│ │ აქტივობა არ არის       │ │           │ │ აქტივობა არ არის       │ │
│ │ გააფართოვე / მოაშორე  │ │           │ │ სცადე მთელი საქართველო│ │
│ └───────────────────────┘ │           │ └───────────────────────┘ │
│ [მანძილის გაფართ.—10კმ]  │           │ [მთელი საქართველოს ჩვენ.] │
│ [ფილტრების გასუფთავება]   │           │ [რუკაზე ნახვა]            │
└───────────────────────────┘           └───────────────────────────┘
   (existing #home-empty)                 (forward to broader scope)
```

CTA priority is **forward, never dead-end** (`PRODUCT.md` §3 "ჩიხი არ არსებობს"):
1. Broaden scope (distance → "მთელი საქართველო") — the cheapest recovery.
2. Clear filters (`ფილტრების გასუფთავება`).
3. Switch to map / see Georgia.

If the cause is loading/network (not filters), route to `#home-offline` ("აქტივობები ვერ ჩაიტვირთა" + TKT.ge fallback note + "ბოლოს ნანახის ნახვა (ქეში)") — already built, line 1222.

### B.5 — Does ANY horizontal rail survive? Decision.

**Default: NO horizontal content rails. Optionally ONE small curated "გამორჩეული" strip at the very top — off by default.**

- **Remove** "ამ კვირაში" and "ცოტა ადგილია დარჩენილი" as rails. Their signal moves onto cards as inline meta (date proximity, "4/6 ადგილი") and/or sort order within the vertical blocks. This is the owner's stated preference ("the previous simple vertically-scrollable list").
- **"ახალი საქართველოში"** stops being a rail → becomes the second **vertical** block (locked #2 requires the block; nothing requires it to be horizontal).
- The single optional **"გამორჩეული"** strip is the one place a horizontal scroll can earn its place — a short, hand-picked, editorial set, visually distinct from the browse list. It **hides whenever a category chip or filter is active** (B.2). If the owner wants a strictly single-axis screen, drop it; the layout is complete without it.

Net: the screen is **one vertical scroll** with two quiet labeled sections; mixing of axes is eliminated; the hybrid (locked #2) is preserved; rails go from three to zero-or-one.

---

## Summary of build deltas (for whoever implements in the wireframe)

**Search (Problem A)**
1. Search field never navigates → opens an inline overlay over the current surface.
2. `#search` → "focused overlay" layer (add `✕`); `#search-results` → "surface in results state"; `#search-empty` → inline state. None are routes.
3. Map search re-pins the map and keeps context; list is opt-in via `≣ სია`; never auto-dumps to list.
4. Back/✕ peels one layer (results → query → overlay → idle) and **never leaves the surface**.

**Feed (Problem B)**
1. Three horizontal rails + one vertical block → **one vertical scroll**; both LOCKED hybrid blocks rendered as **vertical** stacked `.ecard` sections with light labels.
2. Category chips = global filter applied to **every** block; chips + filter sheet compose (AND). Browsing = two blocks; filtering = one flat ranked "N შედეგი" list (`#home-filtered`).
3. Empty block → **collapse**, replaced by a one-line "broaden / see Georgia" affordance; a labeled section never shows zero cards.
4. Fully empty → `#home-empty` (filter/area) or `#home-offline` (network); CTAs always forward (broaden → clear → map).
5. Horizontal rails: **zero by default**, optionally **one** small curated "გამორჩეული" strip that hides under any active filter.
