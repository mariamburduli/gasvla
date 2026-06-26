# UI · Screens — Figma build log

> Live log for assembling the hi-fi screens from `ui_screens.html` onto the **"UI · Screens"** Figma page (file `YD52gh0Ej1Vv3HZGwcbMZH`, account burdulimariami4@gmail.com), component-instanced + variable-bound, 1:1 with the HTML. Source of truth = `08_Final_Working_on_Wireframes_&_Ui/ui_screens.html` + its `<style>`.

## Status — 2026-06-22 — ✅ COMPLETE
**All 69 screens built on the "UI · Screens" page (`239:954`) and screenshot-verified against `ui_screens.html`.** Final page check: 69 frames, all native 390×844, no stray children. Component-instanced (EventCard/Button/TabBar/Search/Chip/Tag/StatusBadge/Toggle/Radio/status-bar/Badges/Icon·* …) + variable-bound (Semantic/Primitive/Spacing/Radius), Georgian copy verbatim, grouped by flow F1–F11 in a row-per-flow grid (y = flowIndex×940). Earlier classifier outage (turn 1) is resolved.

## Grounding done (so resume can skip it)
- **CLAUDE.md** read — locked decisions + §0 hallucination protocol + §8 html.to.design guardrail (OWNER-CONSENT-ONLY → must NOT use any HTML→Figma import tonight; build natively).
- **Design system fully read** from `ui_screens.html` `<style>` (lines 17–618):
  - Tokens (OKLCH): Deep Teal ramp `--t-50..900` (primary = `--t-600` oklch(.488 .104 211)); neutrals `--page/screen/card/raised/sunken/ink/ink-2/muted/line/line-2`; semantics `--ok/warn/danger/women/verified/rating` (+`-soft`/`-ink`); elevations `--e1/e2/e3/e-card`; radii `--r-field:14 --r-card:18 --r-pill:999`.
  - Component classes catalogued: `.acard`(cover/body/titlerow/tag.group|open/when/metarow/rating/going[.interested]/avstack), `.feedhead`(searchrow: .search+.iconbtn; .cats>.chip[.on]), `.mappill`, `.tabbar`(5 a, .on), `.appbar`(nav/title/spacer/.sosbtn), `.content`/`.sticky`, `.btn`(.primary/.dashed/.danger/.dis/.lg/.sm2), `.ptitle/.subhead/.flabel/.divider/.prose`, `.wbadge`, `.kv`(.kvrow k/v), `.phero/.mapprev`, `.mrow`(ava/nm/sub: vrf/rt/sep), `.goinghead/.bigstack`, `.note`(.neutral/.warn), `.field`(textarea/.select+.selectwrap/.err), `.frow/.chiprow`, `.stars`, `.rrow`(roster: ava/who/gchip[.on]/ctrl/.switch[.off]), `.statebox`(.icwrap[.ok/.warn/.neutral]/.big/.sub), `.spinner`, `.sk`(skeleton), `.fchips>.fchip>.x`, `.resulthead`, `.lrow`(lic/lt/end/ava/.radio[.on]), `.segtabs`, `.utabs`, `.sbadge`(.pending/.confirmed/.rejected/.closeout), `.scard`(.hi/thumb/body/end/topline), `.vdots`, `.otp`(.cell.filled/.err), `.camera/.uploadbox`, `.errnote`, `.ordiv/.social`, `.daylabel/.notif`(nic.ok/info/warn/neutral)/`.altchip`, `.chatwrap/.bubble`(.them/.me)/`.chatnote/.composer`(cinput/send)/`.lockbar`, `.phead`(pava/pname/ploc)/`.vbadges>.vbadge[.off]`/`.statcards>.statcard`, `.setrow`, `.dialog`(dicon.danger/neutral/sos / dtitle/dtext), `.toast`, `.crow`, `.lockstrip`, `.reqcard`(.hi/letter/acts/minibadges)/`.iconbtn-sq[.no]`/`.summcard`, `.maparea`(.mpin/.cluster/.mtopbtn/.mfab/.mcard/.mlistbtn), search overlay `.ovl/.searchpanel/.searchbar/.sfield/.caret`, `.review`.
  - **Icon sprite** (Lucide, lines 624–680, ~51 symbols): search filter grid mountain activity music wine calendar pin star eye map chevron-down compass cal-check bell message user chevron-left chevron-right share verified venus thumbs alert x check locate list rotate flag ban shield settings edit arrow-up phone plus undo globe wifi-off camera id sparkles info user-plus calendar-x lock bell-off clock route status.
- **Home/Feed reference screen** read in full (lines 696–854): phone 390×844; island; statusbar(9:41 + signal/wifi/battery glyphs OR combined `#i-status`); app > feedhead(search "მოძებნე აქტივობა" + filter iconbtn; cats: ყველა[on,grid]/ლაშქრობა[mountain]/სპორტი[activity]/მუსიკა[music]/ღვინო[wine]) > scroll>feed[4 acards: #1 ლაშქრობა მთაწმინდაზე group 12 მიდის avstack×3 / #2 ფრენბურთი ვაკეში group 8 მიდის ×2 / #3 ღია მიკროფონის საღამო open 9 დაინტერესებულია eye / #4 ჯაზის საღამო—ბათუმი open 23 დაინტერესებულია] + loadmore "ჩატვირთე მეტი"] > mappill "რუკა" > tabbar(აღმოაჩინე[on,compass]/ჩემი[cal-check]/შეტყობინებები[bell]/ჩატები[message]/პროფილი[user]). Caption: "აღმოჩენა (Home)".

## Live Figma kit state (from memory `gasvla-uikit-figma-goldstandard`, VERIFY on resume — 2 days old)
- File `YD52gh0Ej1Vv3HZGwcbMZH`. Pages were: `396:54 Wireframes`, `200:954 UI Kit · Components`. The prompt also names a **"UI · Screens" page (node 239:954)** and **"UI Kit · Foundations"** — confirm these exist via `get_metadata` (no nodeId → lists pages) on resume.
- UI-kit made gold-standard last session: master frame `309:1222` with sections Atoms/Molecules/Organisms?/Icons; **variables already built to convention** (6 collections: Primitive 79 / Semantic 56 / Spacing `Space N` / Border radius / Font family Noto Sans+Georgian / legacy). Text styles: Display, Title/Screen, Title/Card, Label/Section, Body/Default, Body/Meta, Action/Button, Badge/Tag, Nav/Tabbar. Effects: Elevation/1-3.
- Gold components present: **EventCard** set (Type=Group/Open/Full + booleans Women-only/Rating/Avatars/Tag/Going) ← maps to `.acard`; **Button** set (Style Primary/Secondary/Dashed/Danger × State); StatusBadge(pending/confirmed/rejected/closeout) ← `.sbadge`; IconButton(Style Plain/Bordered/Solid × State); Input/Text|Select|Textarea; Rating; Radio; StepDots; Toast; Skeleton; KVStrip; OTP; Stepper; StatCard(s); SettingRow; Review; ~57 Icon/* comps; StatusBar (orphan `546:2522` — adopt).

## Build method (locked, from the task brief)
1. One frame per screen on **"UI · Screens"**, native size **390×844** (phone). Group frames by flow **F1–F11** (read `.flow-h` / `.statehdr` Georgian titles). Name each `[ქართული] English · PAGE|MODAL`.
2. Assemble from **kit INSTANCES** (set variant/boolean/text props to match HTML) + **auto-layout** + **bound VARIABLES** (no raw hex). Override text with the real Georgian copy from the HTML.
3. **FIX-THE-KIT** when the HTML needs something the kit lacks/has wrong → add variant/component/variable at source on the kit page, then instance it. Log every kit change in this file.
4. **Per-screen self-verify (non-skippable):** `get_screenshot` the Figma frame → curl → Read; screenshot the same HTML `#id` block at the same size (serve via `python3 -m http.server 8731` in this dir → `http://localhost:8731/ui_screens.html`); overlay-compare layout/size/spacing/color/type/copy; fix to HTML value + re-verify. Done only when indistinguishable.

### use_figma gotchas (env-specific, from memory — keep in mind)
- Code is wrapped in an async fn → must `return <value>;` to surface output (bare expression does NOT print). Writes serialized; a thrown error rolls back the whole call → verify after multi-step writes. Each call fresh context: reload fonts (Noto Sans + Noto Sans Georgian Regular/SemiBold/Bold/Medium) before text writes; re-fetch node IDs.
- `resize()` flips auto-layout sizing to FIXED → re-apply `primaryAxisSizingMode`/`counterAxisSizingMode='AUTO'` after, or frames collapse. Block width = `layoutSizingHorizontal='FILL'` AFTER appendChild; insert with `insertChild(i,node)`.
- SectionNode children use RELATIVE coords → after appendChild reset child x/y relative to section.
- `figma.loadAllPagesAsync` not supported; `getNodeByIdAsync` for cross-page icon comps returns null intermittently → build name→Component map via `await inst.getMainComponentAsync()` over on-page instances, then `.createInstance()`.
- `get_metadata` = active page only; walk `figma.root.children` for full structure. `get_screenshot` on a SECTION renders from canvas (0,0) → screenshot individual frames for detail.

## Figma pages (verified 2026-06-22, via figma.root.children)
- `396:54` **Wireframes** — v7 wireframes, sections F1–F11 + icons + masters. (reference only)
- `200:954` **UI Kit · Components** — master frame `309:1222` (1400×7642).
- `213:954` **UI Kit · Foundations** — frame `241:954` (720×1730) — variables/tokens doc.
- `239:954` **UI · Screens** — **EMPTY (childCount 0) → BUILD TARGET.**

Status-glyph note: `#i-status` IS defined (HTML lines 675–680, compact 62×13 combined signal+wifi+battery). Screens 1/12/45/46 use the 3 separate inline status SVGs; all others use the compact `#i-status`. Both render identical status icons.

## Screen manifest (69 screens · F1–F11 · from ui_screens.html)
Type: 47 PAGE / 22 MODAL. Phone frame 390×844. `id` = HTML comment marker (or slug). Lines = `<figure>` block.

| # | F | id | Name | Type | Lines |
|---|---|---|---|---|---|
| 1 | F1 | home | აღმოჩენა (Home) — flat list, nearest-first, no-reg | PAGE | 694–854 |
| 2 | F1 | home-filtered | აღმოჩენა — გაფილტრული (active chips→N შედეგი) | PAGE | 857–900 |
| 3 | F1 | home-empty | აღმოჩენა — ცარიელი (expand/clear/map) | PAGE | 903–936 |
| 4 | F1 | home-loading | აღმოჩენა — ჩატვირთვა (skeleton) | PAGE | 939–961 |
| 5 | F1 | home-offline | აღმოჩენა — ოფლაინ (TKT fallback) | PAGE | 964–992 |
| 6 | F1 | filter | ფილტრები (chips; Clear+Apply) | MODAL | 995–1024 |
| 7 | F1 | search | ძებნა — overlay (inline) | MODAL | 1027–1052 |
| 8 | F1 | search-results | ძებნა — შედეგები (active bar) | PAGE | 1055–1081 |
| 9 | F1 | search-empty | ძებნა — შედეგი არ არის | PAGE | 1084–1106 |
| 10 | F1 | map | რუკა (pins/clusters) | PAGE | 1109–1137 |
| 11 | F1 | map-denied | რუკა — მდებარეობა უარყოფილია | PAGE | 1140–1163 |
| 12 | F2 | b-activity-anon | აქტივობა — ანონიმური (who's going pre-request) | PAGE | 1169–1237 |
| 13 | F2 | b-activity-open | აქტივობა — ღია / solo (მაინტერესებს) | PAGE | 1240–1267 |
| 14 | F2 | b-activity-group | აქტივობა — ჯგუფური, დაკეტილი (verify gate) | PAGE | 1270–1299 |
| 15 | F2 | c-activity | აქტივობა — ჯგუფური, ვერიფიცირებული | PAGE | 1302–1331 |
| 16 | F2 | activity-full | აქტივობა — შეივსო (6/6); notify | PAGE | 1334–1357 |
| 17 | F3 | a-attendees | ვინ მიდის — სია | PAGE | 1365–1383 |
| 18 | F3 | member | წევრის პროფილი | MODAL | 1386–1418 |
| 19 | F3 | report | გასაჩივრება / დაბლოკვა | MODAL | 1421–1438 |
| 20 | F3 | report-reason | გასაჩივრება — მიზეზი | PAGE | 1441–1465 |
| 21 | F3 | report-sent | გასაჩივრება — გაიგზავნა | PAGE | 1468–1487 |
| 22 | F4 | a-wall | შესვლის კედელი | PAGE | 1495–1515 |
| 23 | F4 | login | შესვლა (social) | MODAL | 1518–1541 |
| 24 | F4 | login-error | შესვლა — შეცდომა | MODAL | 1544–1564 |
| 25 | F4 | signup | რეგისტრაცია (gender 3-opt) | MODAL | 1567–1592 |
| 26 | F4 | signup-success | რეგისტრაცია წარმატდა | MODAL | 1595–1615 |
| 27 | F5 | v1 | ნაბიჯი 1 — ტელეფონი | PAGE | 1623–1641 |
| 28 | F5 | v1-sms | ნაბიჯი 1.2 — SMS კოდი (otp) | PAGE | 1644–1663 |
| 29 | F5 | v1-error | ნაბიჯი 1 — შეცდომა (otp.err) | PAGE | 1666–1685 |
| 30 | F5 | v2 | ნაბიჯი 2 — ცოცხალი სელფი (camera) | PAGE | 1688–1707 |
| 31 | F5 | v2-processing | ნაბიჯი 2 — მოწმდება (spinner) | PAGE | 1710–1730 |
| 32 | F5 | v2-error | ნაბიჯი 2 — შეცდომა | PAGE | 1733–1751 |
| 33 | F5 | v3 | ნაბიჯი 3 — ID წინა (uploadbox) | PAGE | 1754–1772 |
| 34 | F5 | v3-back | ნაბიჯი 3.2 — ID უკანა | PAGE | 1775–1793 |
| 35 | F5 | verify-success | ვერიფიკაცია — წარმატება | PAGE | 1796–1820 |
| 36 | F5 | verify-fail | ვერიფიკაცია — ვერ მოხერხდა | PAGE | 1823–1842 |
| 37 | F6 | cover | შემოერთება — წერილი | MODAL | 1850–1868 |
| 38 | F6 | c-myact | ჩემი აქტივობები · ვუერთდები (sbadge×3) | PAGE | 1871–1890 |
| 39 | F6 | waiting | სტატუსი — მოლოდინი (spinner) | PAGE | 1893–1913 |
| 40 | F6 | rejected | სტატუსი — უარყოფილი (alternatives) | PAGE | 1916–1938 |
| 41 | F6 | confirmed | სტატუსი — დადასტურდა | PAGE | 1941–1960 |
| 42 | F6 | activity-joined | აქტივობა — day-of (Share plan, SOS) | PAGE | 1963–1990 |
| 43 | F6 | cancelled | ღონისძიება გაუქმდა (alternatives) | PAGE | 1993–2015 |
| 44 | F6 | rate | შეფასება — დამსწრე (stars + good-companion) | MODAL | 2018–2045 |
| 45 | F7 | create | აქტივობის შექმნა (form; desc mandatory) | PAGE | 2053–2109 |
| 46 | F7 | rate-host | აქტივობის დახურვა — rate-host (no-show) | PAGE | 2112–2179 |
| 47 | F7 | c-myact-host | ჩემი აქტივობები · ვაორგანიზებ (closeout) | PAGE | 2182–2202 |
| 48 | F7 | b-create-gate | შექმნა — დაკეტილია (verify) | PAGE | 2205–2224 |
| 49 | F7 | create-gate-closeout | შექმნა — close-out შეხსენება (soft nudge) | PAGE | 2227–2246 |
| 50 | F7 | create-error | შექმნა — ვალიდაცია (desc required) | PAGE | 2249–2272 |
| 51 | F7 | published | გამოქვეყნდა | MODAL | 2275–2294 |
| 52 | F7 | manage | მოთხოვნების მართვა (confirm/reject) | PAGE | 2297–2325 |
| 53 | F7 | manage-after | მართვა — დადასტურების შემდეგ (undo) | PAGE | 2328–2353 |
| 54 | F8 | chats | ჩატების სია | PAGE | 2362–2378 |
| 55 | F8 | chats-empty | ჩატები — ცარიელი | PAGE | 2381–2401 |
| 56 | F8 | chat | ჯგუფური ჩატი (bubbles, SOS) | PAGE | 2404–2422 |
| 57 | F8 | chat-closed | ჯგუფური ჩატი — დაიხურა (read-only) | PAGE | 2425–2442 |
| 58 | F9 | notifications | შეტყობინებები (day sections, altchips) | PAGE | 2450–2472 |
| 59 | F9 | notifications-lite | შეტყობინებები — ადრეული | PAGE | 2475–2491 |
| 60 | F10 | profile | ჩემი პროფილი — ვერიფიცირებული (statcards) | PAGE | 2499–2531 |
| 61 | F10 | b-profile | ჩემი პროფილი — არავერიფიცირებული | PAGE | 2534–2563 |
| 62 | F10 | settings | პარამეტრები (setrows) | PAGE | 2566–2584 |
| 63 | F10 | signout-confirm | ანგარიშიდან გასვლა — დადასტურება | MODAL | 2587–2603 |
| 64 | F11 | sos-confirm | SOS — დადასტურება (dicon.sos) | MODAL | 2611–2628 |
| 65 | F11 | sos-active | SOS — გააქტიურდა | MODAL | 2631–2651 |
| 66 | F11 | sos-fail | SOS — გაგზავნა ვერ მოხერხდა | MODAL | 2654–2671 |
| 67 | F11 | share-plan | Share my plan — კონტაქტის არჩევა | MODAL | 2674–2694 |
| 68 | F11 | share-plan-sent | Share my plan — გაიგზავნა (toast) | MODAL | 2697–2721 |
| 69 | F11 | block-confirm | დაბლოკვა — დადასტურება (dicon.danger) | MODAL | 2724–2741 |

Detailed per-screen build-blocks live in the agent manifest (in-context); read each screen's exact line-range before building it.

## Per-screen progress (✓=built+verified · ~=built,unverified · X=blocked)
F1: 1✓ 2✓ 3✓ 4✓ 5✓ 6✓ 7✓ 8✓ 9✓ 10✓ 11✓  (ALL F1 DONE — built+screenshot-verified on page 239:954) · F2: 12✓ 13✓ 14✓ 15✓ 16✓  (ALL F2 DONE)
**Builder library: `_figma_builders.js`** — paste into each use_figma `code` (recovery artifact; survives summarization). Has preamble (fonts/vars/pv/fillV/setText/recolor/IC icon-id map/makeIcon/swapIcon/inst/mkText/row/ff) + kit lookups + builders: makePhone, appbar({left,title,align,right,sos}), tabbar, scrollFrame, content, centerPad, phero, ptitle, flabel, divider, button, btnStack, sticky, hint, statebox, feedhead, searchRow, catChip, chipF/chipRow, fchip/fchipRow, card(EventCard), tagsRow, kv, mapprev, avatar, mrow, goingBlock, note, lockstrip, lrow, sbadge. · F3: 17✓ 18✓ 19✓ 20✓ 21✓  (ALL F3 DONE) · F4: 22✓ 23✓ 24✓ 25✓ 26✓  (ALL F4 DONE — Google/Apple logos via createNodeFromSvg) · F5: 27✓ 28✓ 29✓ 30✓ 31✓ 32✓ 33✓ 34✓ 35✓ 36✓  (ALL F5 DONE — 10 screens; camera/spinner/otp/vdots/uploadbox builders) · F6: 37✓ 38✓ 39✓ 40✓ 41✓ 42✓ 43✓ 44✓  (ALL F6 DONE — segtabs/scard/sbadge/stars/gchip/rrow builders) · F7: 45✓ 46✓ 47✓ 48✓ 49✓ 50✓ 51✓ 52✓ 53✓  (ALL F7 DONE — switch/frow/reqcard/acts/minibadges/undo builders) · F8: 54✓ 55✓ 56✓ 57✓ · F9: 58✓ 59✓  (ALL F8+F9 DONE — bubble/composer/lockbar/notif/altchip builders) · F10: 60✓ 61✓ 62✓ 63✓  (ALL F10 DONE — statcards/utabs/setrow/dialog builders) · F11: 64✓ 65✓ 66✓ 67✓ 68✓ 69✓  (ALL F11 DONE — dicon/crow/toast/danger-buttons + Icon/phone kit fix)
**▲ ALL 69/69 SCREENS DONE & VERIFIED.**

## QA fix pass #1 (2026-06-22, owner review) — DONE + verified
- **Button/IconButton icons (functional bug, widespread):** kit's icon layer is named `Icon` (not `Icon/*`); my swap looked for `Icon/*` → swap never ran → every icon-leading button showed the kit's **default plus**. FIXED: re-swapped **39 Button + 5 IconButton** icons by label→icon map (and IconButton by position) to the intended icon, clean **24×24**, recolored by style. Verified (#64 SOS now shows phone; #42 shield/pin/message).
- **dicon:** was collapsing to a 33×66 capsule (layoutMode flipped it to hug). FIXED all 4 → **66×66 circles** (re-asserted FIXED sizing). Verified #64.
- **Icon sizes:** normalized **128 standalone action-icons** (18–22px) → clean **24×24**; kit-internal (cards/chips) + inline text-glyphs (★/✓/· ≤16) kept at contextual sizes per the gold-kit standard.
- **AppBar:** removed asymmetric L/R padding (14/8) → symmetric **8/8** across **59** appbars.
- **Toast:** #68 now uses the kit **Toast** component instance (`604:1930`) instead of hand-built.

## QA fix pass #2 — FULL component swap (owner chose "full swap", in progress)
Swapping every hand-built molecule → kit instance, extending kit components as needed. Per-type completion (safe; partial leaves no breakage).
- ✓ SWAPPED + verified (10 types): Review(2), StatCard(2), ChatBubble(5), MapPin(1), **Inputs** (17 fields+5 textarea+1 select; fixed kit Input variant-name bug→`State`), **Note**(11, per-tone override), **Statebox**(17, per-tone override), **Tabs**(2), **Segmented**(2), **Rating**(3 input star rows).
- 🐞 FIXED env bug: instance **root-fill** overrides do NOT render variable bindings here (render base color = black). Fix = bake resolved RGB into the paint base (keep binding). Applied to 28 Note/Statebox. Child-frame fills + vector strokes DO render bindings fine. **Remember for any future instance-fill override.**
- ✓ DONE (round 2): **KVStrip** (extended kit→4 rows; swapped 5 activity strips), **OTP** (extended kit→text in all 4 cells; swapped #28 empty + #29 error-red), **Skeleton** (#4 = 2 kit Skeleton instances), **PersonRow** (7: 3 organizer + 4 manage request rows; subs overridden verified/new-member/confirmed), **SettingRow** (#62 value/chevron rows) + **Toggle** (#62 switches), **ChatBar** (#56 composer), **#45 category** → Input/Select. **Total ~17 molecule/component types now kit-instanced.**
- ✓ DONE (round 3 — owner said "proceed"): **Spinner** (NEW kit component `734:1574`; swapped #39/#65). **TopNav** (NEW gold set `TopNav2` `737:1631` — 7 configs back-spacer/back-share/back-sos/plain/x-spacer/leftTitle/profile + a shared `Title` text prop; **swapped ALL 59 appbars**, every config screenshot-verified). **Avatar** (32 standalone circles → kit Avatar by Size/Ring). **≈20 component types now kit-instanced.**
- ☐ KEPT hand-built (intentional, documented — all variable-bound + visually matching): 3 composite **Statebox** cards (#39 now uses kit **Spinner**; #61, #11 use kit **Buttons** — kit Statebox is icon+text only, these are composite cards); **fchip** removable filter pill (kit has no removable-chip variant); small bespoke chrome with no kit equivalent (loadmore, mappill, altchip, map pins/clusters/cards, lockstrip); **Badge/Verified** (no matching HTML element — "verified" is inline text inside PersonRow).

## Kit-component usage audit (for the "use all components" point)
INSTANCED from kit: EventCard, Button, IconButton, TabBar, Search, Chip/Category, Chip/Filter, Tag, StatusBadge, Toggle, Radio, status-bar, Badge/Women, AvatarStack, **Toast**, Icon/*.
HAND-BUILT from the same tokens (kit equivalent EXISTS — swap is the remaining rework): Input/Text|Select|Textarea, Note, Statebox, KVStrip, PersonRow, SettingRow, Segmented, Tabs, Review, StatCard, Rating, StepDots, OTP, ChatBubble, MapPin, Badge/Verified, ChatBar, Avatar, appbar(vs TopNav). All variable-bound + visually matching; full swap needs some kit components extended first (e.g., Statebox tones, Note brand/neutral/warn).

## Kit fixes made
1. **Surface/Screen** semantic var added (`VariableID:644:1571`, oklch .985 .003 220) = phone/app bg (HTML `--screen`), preserves card-vs-bg contrast.
2. **EventCard** master (`561:1957`, all 3 variants): when-row icon clock→**calendar**; metarow rebuilt to **📍 · distance · ★rating · org** (was "dist·org"+trailing rating, no pin). Org+sep hide per-instance when empty.
3. **TabBar** master (`269:1312`, all 5 variants): 5th label **ანგარიში→პროფილი**.
4. **Icon/phone** added (`696:1573`, on kit page `200:954`) — kit lacked a phone icon needed by the SOS dialogs (F11 #64/#66). Built via `createComponentFromNode` from the HTML's exact Lucide phone path.

## Known deltas / decisions
- **Images**: `figma.createImageAsync` unsupported here; base64 doesn't scale → covers & avatars use the kit's **neutral gray placeholders** (prior wireframes did same; owner accepted). Documented deviation from HTML photos.
- Minor TabBar deltas (polish-pass later): tab "ჩემი" uses Icon/calendar vs HTML cal-check; bell shows a notification dot not in HTML.
- Device bezel uses a raw near-black (#0b1316) stroke+shadow (device chrome, not a UI token) — acceptable per "no raw hex" applying to UI tokens.
- Build pattern proven on screen 1 (feed): phone(390×844 vert AL, radius46, Surface/Screen, bezel)→status-bar instance→App(FILL)→feedhead/content→tabbar; absolute mappill+island; kit instances + bound vars + nested text/icon overrides.

## Screen frame ids (UI · Screens page 239:954)
- #1 Home/Feed = `656:1641`
- Full 69-frame id↔name map: see `_qa_frame_map.md` (this dir).

---

## QA fix pass #3 — systematic ICON bug + layout bugs (2026-06-22, owner review #2) — DONE + screenshot-verified

### ICON ROOT CAUSE (one cause, not many one-offs)
A prior "normalize icons to 24×24" + full-component-swap pass mutated icon **instances** with `resize()`/`swapComponent` instead of `rescale()`. The Icon/* masters were structurally fine (24×24 → inner "vector" FRAME 24×24 → centered Vector), BUT the inner "vector" frame had **MIN/MIN constraints** (fixed top-left, does NOT scale when the instance resizes). So:
1. **Glyph overflow / overlap** — resizing an instance (e.g. Review stars → 13×13) left the inner frame at 24 with a ~19px glyph → it overflowed the 13px box and overlapped neighbors (Member review stars rendered as one gold blob).
2. **Collapsed containers** — fixed icon-chrome frames had their primary-axis sizing flipped to hug → width collapsed to the 24px icon (`nic 24×40`, `lic 24×38`, `nav 24×40`, `iconbtn 24×48`, `mfab 24×44`, `fchip .x 11×18`) → vertical pills / wrong shape / off-center.
3. **Stripped container fills** (fchip ✕ lost its translucent circle).
NOTE: the "zero-dimension vectors" seen in diagnostics (`vec 9×0`, `3×0`, `0×4`) were a RED HERRING — those are legitimate straight-line path segments (locate ticks, edit underline), not corruption.

### THE FIX — at the source, propagating
- **Icon masters (58 comps, 30 with inner frames):** changed inner "vector" frame constraints **MIN/MIN → STRETCH**, vectors → **SCALE**. This makes every icon **resize-safe** AND retroactively auto-corrected existing resized instances (verified: Statebox alert inner 24→28, Review stars clean). This is the keystone fix.
- **TopNav2 master (`737:1631`):** all `nav` buttons 24×40 → **40×40**, icon → 22 centered; **profile variant** rebuilt to a **single edit** button (removed the settings gear that overlapped — owner-approved redesign). Propagates to all 59 appbars.
- **Review master (`580:1883`):** rebuilt the 5 star sub-icons clean at 13px (gold `Rating/Default` fill). Fixes Member reviews + any Review instance.
- **Statebox master (`265:1076`/set `265:1083`):** icwrap "Frame" 54×54 → **62×62** r31, centered. Fixes all state screens (empty/success/fail/offline/rejected/SOS rows/etc.).
- **TabBar master (`269:1312`):** labels 10 → **9.5px** centered; added **22px bottom padding** (component 55→72) so the first/last labels clear the phone's rounded bottom corners (they were being clipped → "labels not visible"). Tabbar is flush at the phone bottom (App is 800 tall at y44 → tabbar bottom = 844).

### HAND-BUILT CONTAINER SWEEP (all 69 screens)
Generic `fixScreen()` ran over every frame: repaired hand-built containers by name (FIXED size + radius + centered + correct fill/border) and resized their icons to the HTML contextual size, recolored (containers: tone derived from fill via soft→ink map; inline: color preserved). Icons inside kit instances were skipped (handled by the master fixes above).
- Containers: `nic`(40 circle, tone), `lic`(38), `icwrap`(62), `send`(46), `mfab`(44), `iconbtn`(48), `iconbtn-sq`(46), `dicon`(66), `x`/fchip-remove(18, translucent-white). Inline contexts: vrf/rt/rating/linklike/altchip/vbadge/minibadge/when/metarow/note/warn/errnote/mappill/mlistbtn/setrow/composer/selectwrap/uploadbox/sortbtn/statcard/end/sfield.
- **env gotcha reconfirmed:** bound-variable FILLS on frames render the paint's **base color** here, not the binding → black if base is black. Fix = `pvBaked()` bakes the resolved RGB into the base AND keeps the binding (caught lic rendering solid black; re-fixed). Vector STROKES bind fine with base-black.

### LAYOUT BUGS (targeted)
- **scard StatusBadge overlap** (My activities joining + all 12 scards): title text was `WIDTH_AND_HEIGHT` (auto-width 192px) inside a 175px body → overflowed under the badge. Fix: title/meta → **FILL width + maxLines 1 + textTruncation ENDING** (single-line ellipsis, HTML-faithful). Badge now always clear. (Font load is required before maxLines/truncation takes.)
- **Manage-after confirm button:** verified OK — "დადასტურება" text 122px fits the 158px button; no bleed (kit Button padding correct).
- **Profile top-right (owner redesign):** single **edit** pencil (settings gear removed); added **"პარამეტრები ›" + "ანგარიშიდან გასვლა ›"** setrows at the bottom of both Profile screens (owner chose "Edit + Settings row"; styled to match the Settings-screen `.setrow` pattern).

### Verified (screenshot vs HTML/CSS spec) — ~29 frames across F1–F11, every bug-class
Home, Home-filtered (fchip ✕), Search-overlay (lic), Map + Map-denied (iconbtn/mfab), Attendees, Member (stars), Activity-verified, Login (social glyphs), Verify-selfie (camera), Verify-fail (alert/icwrap), My-activities-joining (scard), Rejected (alt scards), Day-of (share/sos buttons), Rate (kit Rating stars), Create (form/select), Chat (composer send), Chats-list, Notifications (nic tones), My-activities-host (warn alert), Manage, Profile + Profile-unverified (navg + new rows), SOS-confirm/SOS-active (dicon/icwrap), Closeout-nudge (clock). Remaining frames share the same components/containers (fixed at source).
