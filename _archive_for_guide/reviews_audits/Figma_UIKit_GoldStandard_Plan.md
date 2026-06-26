# Figma UI-Kit — Gold-Standard Architecture Plan (Phase 1 of 2 · PLAN ONLY)

> **Status:** plan for owner sign-off. **No Figma edits were made** — this audit was 100 % read-only
> (`whoami`, `get_metadata`, `get_variable_defs`, `get_design_context`, `get_screenshot`). No `use_figma`
> calls (so the `/figma-use` write-precondition never triggered). Phase 2 builds nothing until you approve this.
>
> **Audit basis (2026-06-22):** file `YD52gh0Ej1Vv3HZGwcbMZH` ("Gasvla – Wireframes"), account
> burdulimariami4@gmail.com. Component truth = `08_Final_…/UI_Kit.html` (the v7 kit) + `ui_screens.html`
> (the 69 hi-fi screens). Tokens = `DESIGN.md`. Variable convention = owner's (Primitive `Role/Step`,
> Semantic `Role/State`).

---

## 0. Two input flags (read before the plan)

1. **`potential_real_UI_screens.html` does not exist** in `08_Final_…/` (it was the superseded JS-generated
   attempt and was removed). The canonical hi-fi screens are **`ui_screens.html`** — that is what `UI_Kit.html`
   was spliced from byte-for-byte, so it is the correct "where components live" reference. This plan uses it.
2. **The live Figma kit was built from the *older* `07_UI_Kit/UI_Kit_DeepTeal.html`**, not the current v7
   `08_Final/UI_Kit.html`. It is ~85 % aligned but has measurable drift (exact values in §6) and is missing the
   v7 additions (close-out badge, the full v7 icon set, Rating/Radio/Toast/OTP/Stepper, etc.). The gold-standard
   target is **the v7 `UI_Kit.html`**.

---

## 1. What exists today (live inventory, page `200:954` "UI Kit · Components")

One master frame **`309:1222` "UI Kit — Components"** (1352 × 3866), four auto-layout sections:

| Section | Items | Components found (node id) |
|---|---|---|
| **ატომები** `309:1223` | 16 | Button/Primary `248:964` (Default·Hover·Pressed·Disabled) · Button/Secondary `248:975` (×4) · Button/SOS `248:980` (Default·Pressed) · IconButton `279:1286` (9 symbols) · Field `259:1035` (Type Text·Select·Textarea × State Default·Filled·Focus·Error·Disabled = 15) · Search `260:1012` (Default·Focus) · Tag `260:1029` (group·open) · StatusBadge `260:1039` (pending·confirmed·rejected) · Badge/Women `260:1040` · Badge/Verified `260:1046` · Chip/Category `260:1067` (Default·Selected·Disabled) · Chip/Filter `260:1074` (×3) · Toggle `261:1036` (Off·On-brand·On-women·Disabled) · Segmented `262:1067` (Options 2·3) · Avatar `261:1080` (Size 26·40·46 × Ring Off·On) · AvatarStack `261:1081` |
| **მოლეკულები** `309:1226` | 10 | EventCard `268:1228` (Variant group·open × State Default·Hover·Loading = 6) · ListCard `267:1094` (pending·confirmed·rejected) · Note `265:1069` (brand·safe·center) · Statebox `265:1083` (success·neutral) · Tabs `265:1090` (Default·Selected) · SectionHeader `265:1091` · PersonRow `267:1095` · ChatBubble `265:1102` (them·me) · MapPin `265:1111` (brand·alt) · MapCard `265:1112` |
| **ორგანიზმები** `309:1229` | 5 | TabBar `269:1312` (Active 1–5) · TopNav `269:1337` (back-title-sos·plain-menu·back-title) · FooterCTA `270:1231` · ChatBar `270:1235` · BottomSheet `270:1242` |
| **იკონები** `309:1232` | 30 | `Icon/*` `252:954`–`252:1078` |

**Strengths to keep:** real auto-layout sections; `Field` already consolidated (Type × State); paints are
**variable-bound** (codegen shows `var(--surface/card)`, `var(--text/primary)`, `var(--radius-18)` — not raw
hex); truncation already handled on text rows (per build log).

**Defects / non-gold-standard (confirmed this session):**
- **Buttons split into 3 sets** (Primary / Secondary / SOS) instead of one `Button` with properties; they carry a
  web-only **Hover** state and **lack Dashed, Danger(non-SOS), sizes (lg/sm), and a leading-icon boolean**.
- **IconButton variant props are broken** — all 9 symbols report `Property 1=Default` (the Style/State axes
  collapsed) and all render the *same* chevron (no icon-swap property; this file is unpublished so instance-swap
  was blocked — see §9).
- **EventCard not consolidated** — only `group|open` (no **Full**), has a **Hover** state, **no boolean props**
  (women-only, avatar-stack, rating), and is **fixed 358 px** (not responsive). Cover is a flat grey frame (no
  image slot). Meta row reordered vs HTML (dropped the pin icon).
- **Drifted variants:** `StatusBadge` missing **closeout** (the v7 "დასახურია" badge); `Note` is brand·safe·center
  vs HTML brand·**neutral**·**warn** (+ errnote); `Statebox` only success·neutral vs HTML empty·success·waiting·error
  (icwrap ok/warn/neutral + spinner).
- **Spacing is not tokenized** — auto-layout padding/gap are raw px (`gap-[8px]`, `px-[15px]`); **no `Space N`
  variables** are bound.
- **Radius partly raw** — `radius 12/14/18/24` exist, but pills use raw `rounded-[999px]`, avatars raw
  `rounded-[13px]`, skeletons raw `6px`; **no `radius full`**.
- **Variables drifted from v7 OKLCH** (Text/Muted, Surface/Page, Negative/danger, Rating — see §6) and **no
  Primitive `Role/Step` ramp** (only semantics exist; convention wants semantics aliased to primitives).
- **Icon set is 30, v7 needs 51** (sprite in `UI_Kit.html`); ~25 missing, a few legacy extras.
- **Missing components** vs v7 kit: Rating (stars), Radio/selection, OTP, Stepper/Counter, Toast, Skeleton (atom),
  StepDots (vdots), KV strip, MapPreview strip, UploadBox, Toast, ReqCard, StatCards, SettingRow, Review,
  Status bar (exists only as an **orphan symbol `546:2522`** outside the master frame), good-companion chip (gchip),
  text controls (link/sort/load-more).
- **Stray nodes:** `PROBE_PG …` rectangles `325:954`–`325:958` (leftover markers) and orphan `546:2522` to clean.

---

## 2. Gap analysis — per component (keep / polish / add / delete)

> "Polish" = exists but needs property/auto-layout/variable/responsive rework. "Add" = build new. Values in §6/§7.

### Foundations (variables) — **POLISH + ADD** (see §6)
Re-derive colour values from v7 OKLCH; build the **Primitive `Role/Step` ramp** and alias semantics to it; add
**Space** scale, **radius full**, missing type tokens.

### Atoms
| Component | Verdict | Action |
|---|---|---|
| Button (Primary/Secondary/SOS, 3 sets) | **POLISH → merge** | One `Button` set: `Style` (Primary·Secondary·Dashed·Danger) × `Size` (md·lg·sm) × `State` (Default·Pressed·Disabled) + boolean `Icon-leading`, `Full-width`; **drop Hover** (mobile). |
| IconButton | **POLISH (fix)** | Re-author variant props `Style` (Plain·Bordered·Solid·Danger) × `State` (Default·Pressed·Disabled); expose named **`Icon`** instance-swap (see §9 publish note); sizes 40·44·48. |
| Field (Text/Select/Textarea) | **KEEP + POLISH** | Keep Type×State; **make width FILL**; bind radius/space/colour vars; **note:** HTML has no disabled-field style — keep Figma's Disabled but flag as an addition. |
| Search | **KEEP + POLISH** | Keep Default·Focus; add **Active/Results** (query + ✕) state; FILL width. |
| OTP | **ADD** | 4-cell code input: `State` Empty·Filled·Error. |
| Tag (group/open) | **KEEP** | Bind pill radius var; FILL-safe. |
| StatusBadge | **POLISH** | Add **closeout** variant (warn + alert icon, "დასახურია"); icon = instance. |
| Badge/Women, Badge/Verified | **KEEP** | Bind women/verified vars; keep icon+shape. |
| Mini badge | **ADD** | `minibadge` + `minibadge.warn` (request meta / no-show count). |
| Chip (Category + Filter, 2 sets) | **POLISH → merge** | One `Chip`: `Kind` (Category·Filter) × `State` (Default·Selected·Disabled) + boolean `Icon`, `Removable` (✕); single vs multi is usage, not a variant. |
| Good-companion chip (gchip) | **ADD** | Toggle chip Off·On (thumbs icon). |
| Toggle (switch) | **KEEP + POLISH** | Keep Off·On-brand·On-women·Disabled; **add came/no-show labelling note** (default = came/On). |
| Segmented | **KEEP** | Keep Options 2·3; FILL width; items FILL equally. |
| Stepper / Counter | **ADD (optional)** | −/value/＋ for "ადგილები"; `State` Default·Min·Max·Disabled. (HTML uses a plain number field — see Open Decision D4.) |
| Avatar + AvatarStack | **KEEP** | Keep sizes/ring; AvatarStack add `Count` (+N) + `Size` prop. |
| Rating (stars) | **ADD** | `Rating` interactive (value 0–5) + inline `.rating` + review variant. (Figma only has `Icon/star`.) |
| Radio / selection | **ADD** | Off·On (report-reason rows). |
| Live dot | **ADD (minor)** | `.livetag .dot` for the selfie capture. |
| Text controls | **ADD** | link (`linklike`/`morelink`), `sortbtn`, `loadmore`, `clear`. |

### Molecules
| Component | Verdict | Action |
|---|---|---|
| EventCard | **POLISH → consolidate** | See **§4** — `Type` Group·Open·**Full** + booleans; FILL width; image cover slot; drop Hover. |
| ListCard (scard) | **KEEP + POLISH** | Keep pending/confirmed/rejected; add boolean `Thumb`, `Highlighted` (`.scard.hi`); trailing badge/chevron slot. |
| Note | **POLISH** | Re-map variants to **brand·neutral·warn** + add **errnote**; "center" → drop or make boolean `Center`. |
| Statebox | **POLISH** | `Icon-tint` Brand·Ok·Warn·Neutral + boolean `Spinner`; covers empty/success/waiting/error. |
| Tabs (underline) | **KEEP** | Keep; add `Count` text. |
| Status bar | **ADD (adopt orphan)** | Bring `546:2522` into the kit as `StatusBar` (realistic + compact). |
| KV strip | **ADD** | `.kv` rows (key/value), variable rows. |
| Rows: PersonRow | **KEEP + POLISH** | Booleans `Verified`, `Rating`, `Organizer`, `New-member`; trailing chevron/slot; FILL. |
| Rows: ListRow, ContactRow | **ADD** | `.lrow` (icon/avatar/radio/chevron variants) + `.crow` (contact + switch). |
| SectionHeader | **KEEP** | Keep; title FILL + trailing link slot. |
| ChatBubble | **KEEP** | them·me; max-width 80 %; HUG; wrap. |
| MapPin, MapCard | **KEEP** | Keep; MapPreview strip → **ADD**. |
| Skeleton | **ADD** | `.sk` line/block shimmer (EventCard Loading reuses it). |
| Toast | **ADD** | `.toast` (icon + text). |
| StepDots (vdots) | **ADD** | 3-dot progress, active index. |
| UploadBox | **ADD** | ID/photo capture dropzone. |
| Profile bits | **ADD** | `StatCards`, `SettingRow`, `Review` card, `vbadges` group. |
| ReqCard | **ADD** | request-management card (confirm/reject + minibadges + letter). |

### Organisms (chrome) — these stay component-level; full **screens live in `ui_screens.html`**, not the kit
| Component | Verdict | Action |
|---|---|---|
| TabBar (Active 1–5) | **KEEP** | underline indicator; labels FILL+truncate. |
| TopNav (3 configs) | **KEEP + POLISH** | add `SOS` boolean, `Right-slot` instance-swap; title FILL+truncate. |
| FooterCTA / sticky | **KEEP** | button(s) + optional hint. |
| ChatBar (composer) | **KEEP** | input FILL + send. |
| BottomSheet | **KEEP / re-scope** | v7 modals are full-page; keep BottomSheet as a generic sheet, flag (Open Decision D5). |
| Day-of safety, rate, rate-host, notifications, manage | **DO NOT add as kit organisms** | these are screens → `ui_screens.html`. |

### Icons — **POLISH → expand to the v7 51-set**
Add the ~25 missing (`eye, cal-check, verified/badge-check, venus, thumbs, check, list, rotate, flag, ban,
settings, edit, phone, undo, globe, wifi-off, camera, id, sparkles, info, user-plus, calendar-x, lock, bell-off,
status`); reconcile legacy extras (`coins, ball→activity, nav→locate, menu, users→user-plus`); standard
24×24, stroke 1.75–2, `currentColor`, each a component with a recolour-able vector.

### Delete
`PROBE_PG` rects `325:954`–`325:958`; fold orphan `546:2522` into the kit; remove the EventCard **Hover** state
and the Button **Hover** states.

---

## 3. Per-component spec — properties · auto-layout · responsive

> Convention for every component below: **bind every paint/!radius/!spacing/!type to a variable** (§6); root
> auto-layout; **width = FILL** for anything that lives full-bleed in a 390-wide column (cards, fields, rows, bars),
> **HUG** for inline atoms (chips, badges, buttons-by-content, avatars). Text that can overflow = FILL + min-width 0
> + `textTruncation ENDING` + maxLines. Tap targets ≥ 44 px.

### Button  `Button`
- **Props:** `Style` = Primary·Secondary·Dashed·Danger (variant) · `Size` = md(52)·lg(56)·sm(38) (variant) ·
  `State` = Default·Pressed·Disabled (variant) · `Icon-leading` = bool (instance-swap `Icon`) · `Full-width` = bool ·
  `Label` = text.
- **Auto-layout:** H-row, center/center, gap 8, padding x16, height by Size; corner `radius 14`.
  `Full-width=true` → layoutSizing **FILL**; else **HUG**.
- **Responsive:** in a sticky footer it FILLs (354 @390 / ~288 @320). Label truncates ENDING, icon HUG. Two
  side-by-side buttons (Clear/Apply) each `layoutGrow=1`.
- **States→vars:** Primary Default `Primary/Default`→Pressed `Primary/Pressed`→Disabled `Surface/Sunken`+`Text/Muted`;
  Secondary = card + `Border`(Primary/600) + `Text/Brand`; Dashed = dashed `Border/Strong`; Danger = `Negative/*`.

### IconButton  `IconButton`
- **Props:** `Style` = Plain·Bordered·Solid·Danger · `State` = Default·Pressed·Disabled · `Size` = 40·44·48 ·
  `Icon` = instance-swap · `aria-label` = text (doc).
- **Auto-layout:** square HUG→fixed by Size; center; `radius 14` (Bordered/Solid) / full (Plain round on map).
- **Responsive:** fixed; never shrinks below 44 in app bars.

### Field (Text / Select / Textarea)  `Input/*`
- **Props:** `Type` = Text·Select·Textarea (variant) · `State` = Default·Filled·Focus·Error·Disabled (variant) ·
  `Label`,`Placeholder`,`Value` = text · `Helper/Error` = text (bool `Show-error`).
- **Auto-layout:** V-stack label+control(+helper); control H-row, padding x14 (text 0 / textarea 12), height 50
  (textarea min 88, content HUG), `radius 14`, border 1.5.
- **Responsive:** control **FILL** width; Select chevron HUG trailing; Textarea grows vertically.
- **States→vars:** border `Border/Default`→Focus `Border/Focus`+ring(`Primary/600 @16%`)→Error `Negative/600`.

### Search  `Input/Search`
- **Props:** `State` = Default·Focus·Active(query+✕) · `Placeholder`/`Query` = text · `Leading` = search icon.
- **Auto-layout:** H-row, gap 9, padding x16, height 48, `radius full`, bg `Surface/Sunken`.
- **Responsive:** field FILL; trailing ✕ HUG.

### Chip  `Chip`
- **Props:** `Kind` = Category·Filter (variant) · `State` = Default·Selected·Disabled (variant) · `Icon` = bool
  (instance-swap) · `Removable` = bool (✕) · `Label` = text.
- **Auto-layout:** H-row HUG, gap 7, padding x15 (Category h40) / x14 (Filter h34); `radius full`.
- **Responsive:** HUG; in a horizontal scroller `clip`; filter row wraps.
- **Single vs multi** is behaviour (usage note), not a variant.

### Toggle  `Toggle` · Segmented  `Segmented` · Stepper  `Stepper` (new) · Rating `Rating` (new) · Radio `Radio` (new)
- **Toggle:** `State` Off·On-brand·On-women·Disabled; track `radius full`; knob animates; **default On = "came"**.
- **Segmented:** `Options` 2·3; items `layoutGrow=1` (equal FILL); track `radius 13`, bg `Surface/Sunken`.
- **Stepper:** −/value/＋, `State` Default·Min·Max·Disabled; HUG.
- **Rating:** `Value` 0–5 (variant or 5 booleans); `Size` lg(32 input)·sm(13 review); `Inline` bool (★+number).
- **Radio:** Off·On; 22 px; whole row is the target.

### Badges & Tags  `Badge/*`
- **StatusBadge:** `Variant` pending·confirmed·rejected·**closeout**; H-row HUG, gap 5, padding x11, h26,
  `radius full`; icon instance + label (colour pair from semantic role).
- **Tag:** group(`Primary/Soft`+`Primary/Ink`)·open(`Surface/Sunken`+`Text/Secondary`).
- **Badge/Women, Badge/Verified, Minibadge(+warn):** HUG, icon+label, semantic colours.

### Avatar / AvatarStack
- **Avatar:** `Size` 26·40·46·84 · `Ring` Off·On(verified ring `Positive/600`) · `Image` instance/fill;
  `radius full`.
- **AvatarStack:** `Count` 1–4 + `Overflow` bool (+N chip); overlap −9/−10; HUG.

### EventCard → **§4**.

### ListCard  `ListCard`
- **Props:** `Variant` pending·confirmed·rejected · `Thumb` bool · `Highlighted` bool(`.scard.hi`) ·
  `Trailing` = StatusBadge|chevron (instance-swap) · texts.
- **Auto-layout:** H-row, gap 12, padding 13/14, `radius 14`, FILL width; body column FILL+min0; thumb 52 HUG;
  trailing HUG; title/meta truncate.

### Rows  `Row/Person` · `Row/List` · `Row/Contact`
- **PersonRow:** avatar(44) + body(FILL, name + sub) + trailing(chevron/slot); booleans `Verified`,`Rating`,
  `Organizer`,`New-member`. **ListRow:** leading(icon-box / avatar / none) + body(FILL) + trailing(chevron/radio/end-text).
  **ContactRow:** avatar + body(FILL) + Toggle. All FILL width, border-bottom, body min0 + truncate.

### Note / StateBox / Toast / Skeleton / StepDots / KV / MapPreview / UploadBox
- **Note:** `Variant` brand·neutral·warn + `Errnote` style; H-row icon(HUG)+text(FILL,wrap); `radius 14`.
- **StateBox:** V-stack center; `Icon-tint` Brand·Ok·Warn·Neutral, `Spinner` bool, big+sub text, optional `.stacked` CTAs.
- **Toast:** dark pill, icon + text(FILL), `radius 14`, `Elevation/3`; pinned bottom in use.
- **Skeleton:** `.sk` line(s/m/l)/block(img); shimmer; widths FILL/fixed.
- **StepDots:** 3 dots + label; `Active` 1·2·3.
- **KV strip:** repeatable `kvrow` (key HUG / value FILL right); `radius 14` border container.
- **MapPreview:** grid bg + pin + direction bar; FILL width, fixed h96.
- **UploadBox:** dashed dropzone, icon + label; FILL width, h128.

### Chrome organisms
- **TabBar:** 5 items each `layoutGrow=1`; `Active` 1–5 underline; labels FILL+truncate; H 9/0/22 (home indicator).
- **TopNav:** left(back/spacer 40) + title(FILL center, truncate) + right(slot/SOS bool); h54; FILL width.
- **FooterCTA / ChatBar / BottomSheet:** FILL width; ChatBar input FILL + send HUG.

---

## 4. Consolidated Event Card (the headline change)

**One component `EventCard`** replacing today's 6-symbol group/open set.

**Variant property**
- **`Type` = `Group` | `Open` | `Full`** — drives the going-line region:
  - `Group` → `AvatarStack` + **"{going} მიდის"** (e.g. "12 მიდის").
  - `Open` → users/eye icon + **"{interested} დაინტერესებულია"** (e.g. "9 დაინტერესებულია").
  - `Full` → lock icon + **"{cap}/{cap} შევსებულია"** (e.g. "6/6 შევსებულია"), going-line in `Text/Muted`.

**Boolean properties** (so the card adapts wherever placed)
- `Women-only` (show `Badge/Women` in the tag row) — default **off**.
- `Avatar-stack` (Group only; show/hide stack) — default **on**.
- `Rating` (show ★ + value in meta) — default **on**.
- `Distance` (show "3.2 კმ" vs a city name like "ბათუმი") — default **on**.
- `Loading` (replace body with `Skeleton`) — default **off**. *(Replaces today's Loading state.)*

**Instance-swap / text properties**
- `Cover` = image fill slot (instance-swap or image paint) — today it's a flat grey frame.
- Text: `Title`, `When`, `Distance`, `Org`, `Rating-value`, `Going-count`, `Tag-label`.

**Drop:** the **Hover** state (web-only; not a mobile state). *Optional* `Pressed` boolean for tap feedback
(Open Decision D1).

**Auto-layout & responsive**
- Root: V-stack, **width FILL** (min 0), `radius 18`, border `Border/Default`, `Elevation/Card`.
- Cover: FILL width × fixed height **178** (HTML value; today's 158 is drift — Open Decision D2).
- Body: V-stack, padding 13/15/15/15, gap per HTML (9/6/6/12); title row = title(FILL, 2-line ENDING) + Tag(HUG);
  meta row truncates; going-line HUG.
- **320 px:** card FILLs (~288), cover full-width, title wraps to 2 lines then ellipsis, tag stays pinned right,
  meta truncates — nothing clips or overflows.

---

## 5. Field grouping (Forms cluster)

Group all input components under an **Atoms › Forms** sub-section, each a proper component with states:

| Group item | Component | Properties |
|---|---|---|
| Text Input | `Input/Text` | State Default·Filled·Focus·Error·Disabled; FILL |
| Textarea | `Input/Textarea` | same States; min-h 88, grows |
| Selector / Dropdown | `Input/Select` + **`OptionList`** | Select: same States + chevron; OptionList = the open menu (rows, selected check) |
| Search Field | `Input/Search` | Default·Focus·Active(query+✕) |
| OTP | `Input/OTP` | Empty·Filled·Error (4 cells) |
| Chips | `Chip` | Kind Category·Filter × State; bool Icon·Removable (single/multi = usage) |
| Segmented | `Segmented` | Options 2·3, items equal-FILL |
| Toggle | `Toggle` | Off·On-brand·On-women·Disabled (came/no-show note) |
| Stepper / Counter | `Stepper` | Default·Min·Max·Disabled *(Open Decision D4)* |

`Input/Text·Textarea·Select` may stay one `Field` set (Type × State) **plus** standalone Search/OTP. Each form
component pairs with the shared `.flabel` text and `.errnote` (bool `Show-error`). Section structure:
**Forms › { Text, Textarea, Select+OptionList, Search, OTP, Chip, Segmented, Toggle, Stepper }**.

---

## 6. Variables — full token → Figma mapping (zero raw hex)

**Convention (owner):** Primitive collection `Role/Step` (PascalCase, steps 50…900[/950]); Semantic collection
`Role/State`, **alias → primitive**; action states **Default=600 · Hover=700 · Pressed=800 · Disable=200**;
Spacing `Space N` (+`None`); Radius `radius N` (+`None`,`full`); Font family = string. One mode ("Mode 1").

All hex below = **exact OKLCH→sRGB** of the `UI_Kit.html` `:root` tokens (computed this session).

### 6a. PRIMITIVES — `Primary` (Deep Teal ramp) — *currently missing, build full ramp*
| Var | Hex | from |
|---|---|---|
| `Primary/50` | `#ecf9fc` | --t-50 |
| `Primary/100` | `#d4f0f5` | --t-100 |
| `Primary/200` | `#b0e0e8` | --t-200 |
| `Primary/300` | `#7dc3ce` | --t-300 |
| `Primary/400` | `#3ea0af` | --t-400 |
| `Primary/500` | `#008597` | --t-500 |
| **`Primary/600`** | **`#006e81`** | **--t-600 (primary)** |
| `Primary/700` | `#00586a` | --t-700 |
| `Primary/800` | `#003f4e` | --t-800 |
| `Primary/900` | `#002934` | --t-900 |

### 6b. PRIMITIVES — `Neutral` (teal-leaning greys)
| Var | Hex | from |
|---|---|---|
| `Neutral/0` | `#ffffff` | --card |
| `Neutral/50` | `#f8fbfb` | --screen |
| `Neutral/100` | `#f2f7f8` | --raised |
| `Neutral/150` | `#edf5f6` | --page |
| `Neutral/200` | `#e9eef0` | --sunken |
| `Neutral/300` | `#dde1e3` | --line |
| `Neutral/400` | `#c9ced0` | --line-2 |
| `Neutral/600` | `#5e6568` | --muted |
| `Neutral/700` | `#3f464a` | --ink-2 |
| `Neutral/900` | `#161d21` | --ink |

### 6c. PRIMITIVES — semantic-colour roles (each: Soft=50 · Base=600 · Ink=800/ink)
| Role | /50 (soft) | /600 (base) | /800 (ink) | from |
|---|---|---|---|---|
| `Positive` | `#e2fae7` | `#35794b` | `#17552e` | --ok / soft / ink |
| `Warning` | `#ffeec8` | `#c18434` | `#7a4b21` | --warn / soft / ink |
| `Negative` | `#ffe5e1` | `#c51224` | `#9e2225` | --danger / soft / ink |
| `Women` | `#ffeafe` | `#8f4d89` | `#73396f` | --women / soft / ink |
| `Info` | `#e6f0f8` | `#196ea9` | — | --verified (verified=Info) |
| `Rating` | — | `#dc9e24` | — | --rating |
| `OnBrand` | — | `#f3feff` | — | --on-brand |

### 6d. SEMANTICS (`Role/State`, alias → primitive)
| Semantic var | → alias | Notes / current drift |
|---|---|---|
| `Primary/Default` | `Primary/600` | ✓ matches (#006e81) |
| `Primary/Hover` | `Primary/700` | current `#00596a` vs `#00586a` — **re-alias** |
| `Primary/Pressed` | `Primary/800` | ✓ |
| `Primary/Disable` | `Neutral/200` | per convention (Disable=200) |
| `Primary/Soft` | `Primary/50` | ✓ |
| `Primary/Ink` | `Primary/700` | links/brand text |
| `Primary/On` | `OnBrand/600` | current pure-white `#ffffff` vs `#f3feff` — **re-alias** (D3) |
| `Surface/Card` | `Neutral/0` | ✓ |
| `Surface/Screen` | `Neutral/50` | **add** (app bg) |
| `Surface/Raised` | `Neutral/100` | current `#f1f5f6` vs `#f2f7f8` — re-align |
| `Surface/Page` | `Neutral/150` | current `#f5f8fa` vs `#edf5f6` — **drift, fix** |
| `Surface/Sunken` | `Neutral/200` | ✓ |
| `Text/Primary` | `Neutral/900` | ✓ |
| `Text/Secondary` | `Neutral/700` | ✓ |
| `Text/Muted` | `Neutral/600` | current `#666d70` vs `#5e6568` — **drift, fix** |
| `Text/Brand` | `Primary/700` | ✓ |
| `Border/Default` | `Neutral/300` | ✓ |
| `Border/Strong` | `Neutral/400` | ✓ |
| `Border/Focus` | `Primary/600` | current = `Primary/500` (#008597); HTML focus = --t-600 — re-align |
| `Positive|Warning|Negative|Women|Info /Default·Soft·Ink` | resp. primitive | **Negative drift** `#c62828`→`#c51224` (D6); add `Negative/Soft`,`/Ink` |
| `Rating/Default` | `Rating/600` | current `#e3ad4b` vs `#dc9e24` — **drift, fix** |

### 6e. SPACING — `Space N` (currently none bound; bind all auto-layout pad/gap)
`Space None`=0 · `Space 4` · `Space 6` · `Space 8` · `Space 9` · `Space 12` · `Space 13` · `Space 14` · `Space 15` ·
`Space 16` · `Space 18` · `Space 24` · `Space 32`.
*(Core 4-pt grid = 4·8·12·16·24·32; the HTML cards use off-grid 6/9/13/14/15 internally — Open Decision D7: add
them as tokens for 1:1 fidelity, or round to the grid.)*

### 6f. RADIUS — `radius N` (+`None`,`full`)
`radius None`=0 · `radius 6` · `radius 10` · `radius 12` · `radius 13` · `radius 14`(field/button) ·
`radius 16` · `radius 18`(card) · `radius 24`(sheet) · **`radius full`=9999**(pill/chip/avatar/switch).
*(Today pills/avatars use raw `999`/`13`; bind to `radius full`/`radius 13`.)*

### 6g. ELEVATION — effect styles (present; keep + add Card)
`Elevation/1` ✓ · `Elevation/2` ✓ · `Elevation/3` ✓ · **add `Elevation/Card`** = `--e-card`
(`0 1px 2px /.05, 0 10px 22px −16px /.22`) used as the resting card shadow.

### 6h. TYPE — text styles (reconcile drift to HTML exact)
| Style | HTML spec | current Figma | action |
|---|---|---|---|
| `Title/Page` | 20 / 700 / lh1.25 (.ptitle) | — | **add** |
| `Title/Screen` | 17 / 700 (.appbar .title) | 17/700 ✓ | keep |
| `Title/Card` | 16.5 / 700 / lh21 (.acard h3) | 16/700 | **fix 16→16.5** |
| `Action/Button` | 15.5 / 600 (.btn) | 16/600 | **fix 16→15.5** |
| `Body/Default` | 14.5 / 400 / lh1.55 (.prose) | 15/400 lh23 | **fix 15→14.5** |
| `Label/Section` | 13 / 700 (.flabel) | 13/700 ✓ | keep |
| `Body/Meta` | 13 / 400 (.metarow) | 13/400 ✓ | keep |
| `Badge/Tag` | 12 / 600–700 (.tag/.sbadge) | 12/600 ✓ | keep |
| `Tab/Label` | 9.5 / 500 (.tabbar a) | — | **add** |
| Font family vars | `Noto Sans` (Latin) + `Noto Sans Georgian` | "Noto Sans Georgian" only | **add `Font/Latin`,`Font/Georgian`** |

**Modes:** one mode ("Mode 1"), light only — matches `color-scheme:light` (no dark theme in v7). Keep single mode.

---

## 7. Page organization & naming

**Page:** `200:954 "UI Kit · Components"` (keep). One master frame, four section frames in order
**Foundations → Atoms → Molecules → Organisms**, plus an **Icons** strip. (Add a small **Foundations** section
on-page — colour ramp, type scale, spacing, radius, elevation swatches — mirroring `UI_Kit.html §01`, so the kit
is self-documenting next to the live variables.)

**Section frames (auto-layout, vertical, gap 32, padding 56):**
`Section/Foundations` · `Section/Atoms` (with `Atoms › Forms` sub-cluster) · `Section/Molecules` ·
`Section/Organisms` · `Section/Icons`.

**Naming convention (standardize):**
- Components: `Category/Name` — `Button`, `IconButton`, `Input/Text`, `Input/Select`, `Chip`, `Toggle`,
  `Badge/Status`, `Badge/Tag`, `Badge/Women`, `Avatar`, `Rating`, `EventCard`, `ListCard`, `Row/Person`,
  `Note`, `StateBox`, `Tabs/Underline`, `StatusBar`, `TopNav`, `TabBar`, `Icon/*`.
- Variant property names: **`Style`, `Type`, `Size`, `State`, `Variant`, `Active`, `Config`** (PascalCase);
  values PascalCase (`Default`, `Pressed`). **Fix** the `Property 1=Default` IconButton breakage.
- Booleans: verb/adjective (`Icon-leading`, `Full-width`, `Women-only`, `Loading`, `Removable`).
- Instance-swaps: `Icon`, `Cover`, `Trailing`, `Leading`.

**Cleanup:** delete `PROBE_PG` rects `325:954`–`325:958`; merge orphan `546:2522` into `Section/Molecules` as
`StatusBar`; remove web-only Hover states.

---

## 8. 320 px responsive test plan

**Method:** place one instance of each FILL-width component in a **320-wide** frame and a **390-wide** frame
(auto-layout, padding 18 → content 284 / 354). Screenshot-verify each at both widths. Pass = no clip, no overflow,
no off-canvas, correct hug/fill/wrap/truncate.

| Component | At 320 expect |
|---|---|
| Button (full-width) | FILLs ~284; label truncates ENDING; icon stays; 2-up buttons each grow 1 |
| Field / Search / Textarea / Select | control FILLs; chevron/✕ pinned; textarea grows down |
| EventCard | FILLs ~284; cover full-width; title 2-line→ellipsis; tag pinned right; meta truncates; going-line intact |
| ListCard / Rows | body FILL+min0 truncates; thumb/avatar HUG; trailing badge/chevron never clipped |
| Chips row | wrap (filter) / horizontal-scroll clip (category) |
| TabBar | 5 items equal-FILL; labels truncate ("შეტყობინებები"→"შეტყობ…") |
| TopNav | title FILL center truncates; back/right HUG; SOS pinned |
| Note / StateBox / Toast / KV | text wraps; icon HUG; container FILL |
| Segmented | items equal-FILL; labels truncate |
| ChatBubble | max-width 80 %; long text wraps; HUG |

Also verify at **390** (the design width) that nothing regressed, and spot-check a long-Georgian-text instance
(not short placeholders) per the build-log clipping lesson.

---

## 9. Open decisions for the owner (sign-off before Phase 2)

- **D1 — EventCard interaction state:** drop Hover entirely, or replace with a `Pressed` boolean for mobile tap
  feedback? (Recommend: drop Hover, add optional `Pressed`.)
- **D2 — Cover height:** HTML card cover = **178**; Figma currently **158**. Align to 178? (Recommend yes.)
- **D3 — `Primary/On` (text on brand):** HTML `--on-brand` = `#f3feff` (near-white); Figma uses pure `#ffffff`.
  Keep pure white (simpler, higher contrast) or match HTML? (Recommend pure white; flag as intentional.)
- **D4 — Stepper/Counter:** the prompt lists it, but the v7 HTML uses a plain number Field for "ადგილები". Add a
  real Stepper component, or keep the number Field? (Recommend add Stepper for the kit; screens may keep Field.)
- **D5 — BottomSheet:** v7 made all modals **full-page** (every modal closes with ✕). Keep `BottomSheet` as a
  generic component, or retire it in favour of the full-page modal shell (`TopNav` + `FooterCTA`)? 
- **D6 — Danger vs team Negative:** HTML `--danger` = `#c51224` (OKLCH-exact); the team's existing primitive
  `Negative/600` = `#c62828`. Repoint danger to `#c51224` (kit fidelity) or keep `#c62828` (team reuse)? This is
  the one real colour conflict. (Recommend: set `Negative/600=#c51224` to match the source of truth; note the
  team-red delta.)
- **D7 — Off-grid spacing:** add `Space 6/9/13/14/15` for pixel-exact card padding, or round card internals to the
  4-pt grid (12/16)? (Recommend add the tokens for 1:1 fidelity.)
- **D8 — Icon-swap property:** exposing a named `Icon` instance-swap is **blocked while the file is unpublished**
  (verified: the API rejects all values on local/unpublished files). Options: (a) publish the kit as a library
  (enables instance-swap), or (b) leave icons as named nested `Icon` instances (swap via the Figma UI). Decision
  affects Button/IconButton/Chip/StatusBadge/EventCard icon props.
- **D9 — Scope of organisms in the kit:** confirmed plan keeps only **chrome** organisms (TabBar/TopNav/FooterCTA/
  ChatBar/sheet); full screens stay in `ui_screens.html`. Confirm you don't want rate/rate-host/day-of/notifications
  rebuilt as kit organisms.
- **D10 — `.btn.ghost`:** carried over from the HTML kit decision — `ghost` = alias of Secondary (no separate
  component). Confirm this holds for Figma (one `Button` Secondary style, no Ghost variant).

---

## 10. Phase-2 build order (preview — not executed here)

1. **Variables first** — primitives (ramp + neutrals + semantic roles) → semantic aliases → Space → radius (+full)
   → elevation (+Card) → type styles + font-family. Re-bind drifted values (§6 fixes).
2. **Icons** — expand to the 51-set, standardized.
3. **Atoms** — merge Button, fix IconButton, Chip, Forms cluster, badges, Avatar, Rating/Radio/Toggle/Stepper.
4. **Molecules** — consolidated EventCard, ListCard, Rows, Note, StateBox, feedback (Toast/Skeleton/StepDots),
   KV/MapPreview/UploadBox/Status bar/profile bits.
5. **Organisms (chrome)** — TabBar/TopNav/FooterCTA/ChatBar/BottomSheet.
6. **Page org + cleanup** — sections, naming, delete PROBE/orphans, drop Hover.
7. **320/390 responsive pass** — §8, screenshot-verified.
8. **Adversarial audit** (read-only, parallel) — drift vs `UI_Kit.html`, var-binding (zero raw hex), a11y, 320 px.

> Build method (per prior learning): build **directly via `use_figma` in the main loop**, group-by-group,
> **screenshot-verify each** (`use_figma` returns no output; verify only via `get_screenshot`/`get_metadata`).
> Figma writes are serial — no parallel mutating agents. **No html.to.design** — native Figma architecture only.

---

### Changelog / flags
- Audit = read-only; **no Figma writes**. · Input file `potential_real_UI_screens.html` **missing** → used
  `ui_screens.html`. · Live kit built from **older `07_UI_Kit` Deep Teal** → drift catalogued (§6). · Variable
  values verified by **exact OKLCH→sRGB** computation. · 10 open decisions (§9) need owner sign-off **before**
  Phase 2 builds anything.
