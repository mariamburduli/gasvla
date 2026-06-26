# Analize_Synthesis.md — „გასვლა" rebuild-ის ერთიანი ცნობარი

> ⚠️ **HISTORICAL (2026-06-19).** ეს დოკუმენტი აღწერს **v5 — 52-ეკრანიან, state-based (A/B/C/D)** Figma rebuild-ს. ის **frozen historical baseline-ია**. ამჟამინდელი **canonical wireframe = v7 (~68 ეკრანი, flow-based F1–F11):** `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html`. v7-მ 52 ეკრანი flow-ად გადააწყო (F1–F11), დუბლიკატები გააერთიანა და 6 owner-case გაასწორა (იხ. `08_Final_…/phase1_review/`). ქვემოთ მოცემული ეკრან-რუკა, ID-ები და Figma ფაილი (`YD52gh0Ej1Vv3HZGwcbMZH`) **v5-ის ისტორიული ჩანაწერია** — ნუ მიიჩნევ მიმდინარედ. რაც **ისევ ცოცხალია:** Design Standard (token/type/spacing ლოგიკა), usability findings და use_figma gotcha-ები — ისინი hi-fi build-ისთვის რჩება.
>
> წყაროები (historical): `analize/CLAUDE.md`, `REBUILD_PLAN.md`, `DESIGN_STANDARD.md`, `BUILD_PROGRESS.md`,
> `SESSION_HANDOFF.md`, `USABILITY_AUDIT.md`, `FOUNDATION_IDS.json` და
> `Wireframes_All_Screens_v2.html` (52-ეკრანიანი spec, v5).
> შედგენილია: 2026-06-17.

---

## რა არის analize საქაღალდე

`analize/` არის თანაგუნდელის მიერ wireframe-ების **ხელახალი აგების (rebuild)** სრული პაკეტი:
Figma-ში (ფაილი `YD52gh0Ej1Vv3HZGwcbMZH`, ანგარიში `burdulimariami4@gmail.com`) აშენებული
**52-ეკრანიანი grayscale wireframe-ების ნაკრები**, თან ერთვის design standard (token/component
სისტემა), usability audit (Nielsen-ის 10 ჰევრისტიკა) და build/handoff დოკუმენტაცია.

**ამჟამინდელი მდგომარეობა (bottom line):** სამუშაო **დასრულებულია (COMPLETE)**. 52 ეკრანი
(A 11 · B 12 · C 19 · D 10) აშენებულია component-ებიდან, HTML spec-ს ემთხვევა, real-device-scale
(status bar 44, gutter 16). **მნიშვნელოვანი:** ბოლო გადაწყვეტილებით (Pivot D) **ყველა variable და
ყველა text style წაშლილია** — ფერები ახლა raw hex-ია, ტექსტი — raw font properties. ამიტომ
`DESIGN_STANDARD.md` და `FOUNDATION_IDS.json` token-ების ნაწილში **მოძველებულია (stale)** — იხ.
„განსხვავებები" სექცია.

---

## 52-ეკრანის რუკა

Spec: `Wireframes_All_Screens_v2.html` (v5). თითო ეკრანი = `.frame` div `id`-ით, ზევით caption `.cap`.
მარკერი: `PAGE` = სრული ეკრანი · `MODAL` = ფურცელი/დიალოგი. სულ **52 ეკრანი**.

### A · არაავტორიზებული (ანონიმური) — 11 ეკრანი

| id | ეკრანის სახელი | როლი |
|---|---|---|
| `a-home` | აღმოჩენა (Home) — ანონიმური · PAGE | ფიდი იხსნება შესვლის გარეშე; ბარათზე ჯგუფური (N მიდის) / ღია (N დაინტერესებულია) |
| `map` | რუკა · PAGE | pins + რაოდენობა; იდენტურია B/C-ში (shared) |
| `filter` | ფილტრები · MODAL | ტიპი/მდებარეობა/მანძილი/ფასი/დრო/მხოლოდ ქალებისთვის; shared |
| `search` | ძიება · PAGE | ბოლოდროინდელი ძიებები + შედეგები; shared |
| `a-activity` | აქტივობის დეტალები — ანონიმური · PAGE | „ვინ მიდის" ჩანს მოთხოვნამდე; join → შესვლის ფურცელი |
| `a-attendees` | ვინ მიდის — სია (ანონიმური) · PAGE | სახელზე დაჭერა → წევრის მოდალი |
| `member` | წევრის პროფილი — მოდალი · MODAL | ერთადერთი ხედი სხვისთვის; ნდობის სიგნალები ჩანს, პირადი ისტორია — არა |
| `a-wall` | შესვლის კედელი · PAGE | tab-bar-ის ჩაკეტილ სლოტზე ან join-ზე ჩნდება |
| `login` | შესვლა · MODAL | კონტექსტური ფურცელი (სოციალურ მოქმედებაზე) |
| `signup` | რეგისტრაცია · MODAL | +სქესი (women-only-სთვის) +პაროლის გამეორება |
| `signup-success` | რეგისტრაცია წარმატდა · MODAL | ერთჯერადი pop-up; „მოგვიანებით" თვალსაჩინო |

### B · ავტორიზებული, ვერიფიკაციის გარეშე — 12 ეკრანი

| id | ეკრანის სახელი | როლი |
|---|---|---|
| `b-home` | აღმოჩენა — ავტორიზებული · PAGE | იგივე ფიდი; ბოლო tab-სლოტი „ანგარიში" |
| `b-activity-group` | ჯგუფური აქტივობა — ვერიფიკაცია საჭიროა · PAGE | ყველაფერს ხედავს, მაგრამ join დაკეტილია → ვერიფიკაცია |
| `b-activity-open` | ღია ღონისძიება — ვერიფიკაცია არ სჭირდება · PAGE | solo სცენარი; „დაინტერესება" მუშაობს ვერიფიკაციის გარეშე |
| `v1` | ვერიფიკაცია 1 — ტელეფონი (1/3) · PAGE | SMS კოდი |
| `v2` | ვერიფიკაცია 2 — ცოცხალი სელფი (2/3) · PAGE | მხოლოდ ანტი-სპუფინგი |
| `v3` | ვერიფიკაცია 3 — ID (3/3, არასავალდებულო) · PAGE | დამატებით დოკუმენტს არ ითხოვს — ნდობა ჯგუფურია |
| `b-myact` | ჩემი აქტივობები — არავერიფიცირებული · PAGE | ჯერ მოთხოვნა არ გაუგზავნია; create → ვერიფიკაცია |
| `b-create-gate` | აქტივობის შექმნა — დაკეტილია · PAGE | შესაქმნელად ჯერ ვერიფიკაცია |
| `b-notifications` | შეტყობინებები — არავერიფიცირებული · PAGE | ანგარიშის დონის შეტყობინებები |
| `b-chats` | ჩატები — ცარიელი · PAGE | empty state; ჯერ არცერთ ჯგუფში არ ხარ |
| `b-profile` | ჩემი პროფილი — არავერიფიცირებული · PAGE | თვალსაჩინო „გაიარე ვერიფიკაცია" ბანერი |
| `settings` | პარამეტრები · PAGE | იგივეა C-ში; women-only ჩანს მხოლოდ ქალის ანგარიშზე |

### C · ავტორიზებული და ვერიფიცირებული — 19 ეკრანი

| id | ეკრანის სახელი | როლი |
|---|---|---|
| `c-activity` | ჯგუფური აქტივობა — ვერიფიცირებული · PAGE | join მუშაობს |
| `cover` | შემოერთება — წერილი · MODAL | მოკლე წერილი ორგანიზატორს |
| `c-member` | წევრის პროფილი — მოდალი · MODAL | სრული ნდობის ხედი (იგივე A·member); ცალკე ფეიჯი არ არსებობს |
| `c-myact` | ჩემი აქტივობები — ვუერთდები · PAGE | ყველა გაგზავნილი მოთხოვნა სტატუს-ბეჯით |
| `waiting` | სტატუსი — მოლოდინი · PAGE | „მოლოდინში" ბარათიდან; ETA + cancel |
| `rejected` | სტატუსი — უარყოფილი · PAGE | ალტერნატივები = მთავარი; „აღმოჩენაზე დაბრუნება" |
| `confirmed` | სტატუსი — დადასტურდა · PAGE | „აქტივობის ნახვა" → day-of |
| `activity-joined` | აქტივობა — დადასტურებული წევრი (day-of) · PAGE | Share my plan + მისამართი/რუკა + ჩატი + SOS |
| `cancelled` | გაუქმდა — ალტერნატივები · PAGE | გაუქმება ჩიხად არ იქცევა |
| `c-myact-host` | ჩემი აქტივობები — ვაორგანიზებ · PAGE | „N მოთხოვნა ›" ხსნის მართვას |
| `create` | აქტივობის შექმნა · PAGE | მინიმალური ფორმა + სავალდებულო „აღწერა" |
| `published` | გამოქვეყნდა · MODAL | დადასტურების დიალოგი |
| `manage` | მოთხოვნების მართვა · PAGE | per-activity: დადასტურება/უარყოფა + no-show ისტორია |
| `chat` | ჯგუფური ჩატი · PAGE | მხოლოდ შეტყობინებები; SOS ზევით; ღია 3 დღე |
| `chats` | ჩატების სია · PAGE | ჯგუფური ჩატების სია |
| `rate` | შეფასება · MODAL | ჯგუფურის დასრულების მე-2 დღეს; ორგანიზატორი·აქტივობა·წევრები |
| `notifications` | შეტყობინებები — სრული · PAGE | სტატუსი, გაუქმება→ალტერნატივები, შეფასების შეხსენება |
| `profile` | ჩემი პროფილი — ვერიფიცირებული · PAGE | ბეჯები; ორმაგი ისტორია; პირადი ისტორია მხოლოდ აქ |
| `report` | Report / დაბლოკვა · MODAL | დიალოგი (პროფილ-მოდალიდან ან ჩატიდან) |

### D · მდგომარეობები — შეცდომები, ცარიელი ეკრანები, დიალოგები — 10 ეკრანი (ყველა NEW)

> ეს არის usability-აუდიტის შემდეგ დამატებული 10 „არა-ბედნიერი გზის" (edge/error) ეკრანი.
> **ყველა 10 ახალია** (v5-ში).

| id | ეკრანის სახელი | როლი | NEW |
|---|---|---|---|
| `sos-confirm` | SOS — დადასტურება · MODAL | ხსნის: დარეკავს 112-ს და ჯგუფს გაუგზავნის მდებარეობას | 🟦 NEW |
| `block-confirm` | დაბლოკვა — დადასტურება · MODAL | დესტრუქციული — სჭირდება დადასტურება | 🟦 NEW |
| `manage-after` | მოთხოვნების მართვა — დადასტურების შემდეგ · PAGE | დადასტურებული რიგი → „დააბრუნე" undo; მთვლელი 5/6 | 🟦 NEW |
| `v1-error` | ვერიფიკაცია 1 — შეცდომა · PAGE | არასწორი SMS კოდი + resend ტაიმერი; CTA გათიშული | 🟦 NEW |
| `v2-error` | ვერიფიკაცია 2 — შეცდომა · PAGE | ცოცხალი შემოწმება ვერ დადასტურდა; „ხელახლა გადაღება" | 🟦 NEW |
| `v2-processing` | ვერიფიკაცია 2 — მოწმდება · PAGE | ჩატვირთვის მდგომარეობა სელფის გადამოწმებისას | 🟦 NEW |
| `login-error` | შესვლა — შეცდომა · MODAL | არასწორი მონაცემები; inline შეცდომა პაროლთან | 🟦 NEW |
| `create-error` | აქტივობის შექმნა — ვალიდაცია · PAGE | „აღწერა" სავალდებულოა; publish გათიშული | 🟦 NEW |
| `search-empty` | ძიება — შედეგი არ არის · PAGE | ცარიელი მდგომარეობა + ფილტრების გასუფთავება | 🟦 NEW |
| `home-filtered` | აღმოჩენა — გაფილტრული · PAGE | აქტიური ფილტრის ჩიპები (მოსაშორებლად) + შედეგების რაოდენობა | 🟦 NEW |

**Shared ეკრანები** (ერთხელ აშენებული, იდენტური A/B/C-ში): `map`, `filter`, `search`.

---

## Design Standard (UI საფუძველი)

> წყარო: `DESIGN_STANDARD.md`. ეს არის „human-craft" სტანდარტი — ნამდვილი senior-დიზაინერის
> სისტემა (token-ები, type ramp, named styles, full auto-layout), არა „ხელოვნური ხარვეზები".
> **გაფრთხილება:** ცოცხალ Figma ფაილში token/style **წაშლილია** (Pivot D) — ქვემოთ მოცემული
> სისტემა არის **დიზაინ-ლოგიკა, რომელიც hi-fi build-ში უნდა გადავიდეს**, არა ფაილის ამჟამინდელი
> ტექნიკური მდგომარეობა.

### ფერი — grayscale, 3 შრე

**Primitives — `gray/` ramp (10 საფეხური; ერთადერთი ადგილი სადაც hex ცხოვრობს):**

| Primitive | Hex | წყარო |
|---|---|---|
| `gray/0` | `#ffffff` | paper (true white) |
| `gray/50` | `#f4f4f4` | ყველაზე ღია sunken/loading surface |
| `gray/75` | `#f1f2f4` | fill-2 |
| `gray/100` | `#eeeeee` | hairline |
| `gray/200` | `#e6e6e6` | fill |
| `gray/300` | `#c4c4c4` | line-2 |
| `gray/500` | `#8a8a8a` | line |
| `gray/600` | `#777777` | muted |
| `gray/800` | `#333333` | secondary |
| `gray/900` | `#1a1a1a` | ink (pure black-ის გარეშე) |

**Semantic — 14 alias (component-ი მხოლოდ ამას უკავშირდება, არასდროს პირდაპირ primitive-ს):**

- **surface/** · default `#fff` (ეკრანი, ბარათი, tab bar, sheet) · sunken `#f4f4f4` (placeholder, skeleton, disabled bg) · subtle `#f1f2f4` (input, chip, avatar fill).
- **text/** · primary `#1a1a1a` (title, active tab) · secondary `#333` (body, date, „12 მიდის") · muted `#777` (placeholder, caption, org) · on-interactive `#fff` (ტექსტი ink-ფონზე).
- **border/** · strong `#8a8a8a` (input/icon-box/avatar stroke) · default `#c4c4c4` (card border, divider) · subtle `#eee` (list-row hairline).
- **interactive/** · default `#1a1a1a` (solid button, active tab, SOS, რუკა pill) · muted `#e6e6e6` (disabled button, toggle-off).
- **effect/** · scrim `#1a1a1a @ 40%` (modal backdrop) · shadow `#1a1a1a @ ~16%` (ერთადერთი drop shadow — floating რუკა pill).

ორი მთავარი split: ძველი `ink` → text/primary (ტექსტი) vs interactive/default (შევსებული ფიგურა);
ძველი `fill` → surface/sunken (skeleton) vs interactive/muted (disabled). მკაცრად grayscale —
ფერი არსად, SOS-იც ink-ია.

### Typography — 7 named text style (true 390pt device scale)

Noto Sans Georgian (Regular / SemiBold / Bold). მხოლოდ ზომები `{24,18,15,14,13,12,11}`, **0 fractional**.

| Style | px | Weight | Line-h | როლი |
|---|---|---|---|---|
| `Display` | 24 | Bold | 30 | ერთი hero/ეკრანი: signup-success, verify landing, empty hero |
| `Title/Large` | 18 | Bold | 24 | ეკრანის/დეტალის title; modal-sheet title; profile name |
| `Title/Small` | 15 | SemiBold | 20 | header-bar title; Event Card title; in-card headers |
| `Body` | 14 | Regular | 20 | body/აღწერა, list-row primary, input value. **Button label = Body @ SemiBold** |
| `Label` | 13 | SemiBold | 18 | section label („შედეგები"), form label; emphasis → Bold override |
| `Caption` | 12 | Regular | 16 | date/meta, org, „12 მიდის", count, placeholder, chip |
| `Micro` | 11 | SemiBold | 14 | tab label, badge/tag, status time 9:41, step pip, რუკა pill (+1% tracking) |

წონა = override, არა ახალი style. `Light` წონა წაშლილია.

### Spacing — 4-based `space/` (8 საფეხური)

`0`=0 · `1`=4 · `2`=8 · `3`=12 · `4`=16 · `5`=24 · `6`=32 · `7`=48.

- **Gutter = 16 (`space/4`)** — FINAL; content column = 390−16−16 = **358**. Edge-to-edge ელემენტი (header hairline, list divider, map canvas, tab bar) იღვრება სრულ 390-მდე.

### Radius / ზომები (HTML-დან)

- Frame: **390 × 844** (iPhone 13/14) · Status Bar **44** · Tab Bar **58–60**.
- Search field pill radius **18** · Event Card radius **11** · image placeholder radius **7** · tag radius **5** · icon box radius **6–8** · grabber **34×4**.

### Standard screen skeleton (vertical auto-layout, screen-level absolute-ის გარეშე)

```
Screen 390×844 · fill surface/default · clip · VERTICAL · itemSpacing 0
 ├ [0] Status Bar  44 · STRETCH
 ├ [1] Header      hug · STRETCH · padding = gutter (tab-root: Search+Filter / drill-in: Back+Title+Action)
 ├ [2] Content     layoutGrow 1 · padding top space/3, sides 16, bottom space/5
 ├ [3] Footer      hug · STRETCH · მხოლოდ pinned-CTA ეკრანებზე · top hairline
 └ [4] Tab Bar     58 · STRETCH (მხოლოდ tab-root-ზე)
```

- Tab-root = Tab Bar, back-ის გარეშე. Drill-in = Header back `‹`, Tab Bar-ის გარეშე. Modal = Scrim + ქვედა Sheet.
- მხოლოდ Content იზრდება. Map-ის `Pins` შრე = ერთადერთი absolute placement მთელ ფაილში.

### Key components (~24–26, atomic → molecular → organism)

Atoms: Status Bar, Search Field, Icon Box, Avatar, Tag, Badge, Button, Input Field, Toggle, Chip,
Divider, Rating, Skeleton Bar, Pill, SOS Button.
Molecules: Header, Segmented, Underline Tabs, Note, State Box (4 state: Empty/Loading/Error/FirstRun),
Avatar Stack, List Row, Member Row, Verify Steps, Chat Bubble, Category Strip, Filter Button.
Organisms: Event Card (media slot, 2-line title truncation), Tab Bar (×5 Icon Box), Modal Sheet shell,
Map Marker, Map Result Card.

### პატერნები

- variant props = ნამდვილი product state (verified vs unverified, pending vs confirmed, them vs me) — არა კოსმეტიკა.
- ტექსტ-შრე იწოდება როლით (`Title`, `When`, `Placeholder`), არა ქართული content-ით.
- ყველა modal = Modal Sheet shell (Scrim + Grabber + Sheet header + Sheet body + Footer) — ხელით აშენებული chrome არ უნდა იყოს.
- copy: ქართული, სრული სიტყვებით; acronym-ი რჩება (SOS, ID, GEO/ENG, SMS); log-out = **„ანგარიშიდან გასვლა"** (არასდროს „გამოსვლა"); search placeholder = „მოძებნე აქტივობა"; join CTA = „გაწევრიანების მოთხოვნა"; verify CTA = „გაიარე ვერიფიკაცია".

---

## Usability findings

> წყარო: `USABILITY_AUDIT.md` (Nielsen-ის 10 ჰევრისტიკა, 42 ეკრანი, 31 finding). Owner-ის პასუხები:
> error/empty/loading states = scope-შია ახლა · **SOS = დარეკავს 112-ს + ჯგუფის ჩატში გამოაქვეყნებს მდებარეობას** · მთავარი ლინზა = safety/retention.
> სევერობა: 0 catastrophe, **2 major (sev-3), 14 minor (sev-2), 15 cosmetic (sev-1)**.

| # | Finding (ეკრანი) | Sev | სტატუსი | რა აშენდა / გადაწყდა |
|---|---|---|---|---|
| F15 | ვერიფიკაციის error/loading state არ არსებობდა (Verify 1/2/3) | 3 | ✅ Built | `v1-error` (wrong-code + 25წმ cooldown) · `v2-error` (liveness fail + retake) · `v2-processing` (`მოწმდება…`) |
| F19 | SOS დადასტურების გარეშე ერთ დაჭერაზე | 3 | ✅ Built | `sos-confirm` დიალოგი — ხსნის რომ რეკავს 112-ს + ჯგუფს უგზავნის მდებარეობას; confirm/cancel |
| F24 | Manage approve/decline confirm/undo/feedback-ის გარეშე | 2 | ✅ Built | `manage-after` — `დადასტურდა ✓` + `დააბრუნე` undo; მთვლელი 5/6 |
| F25/F7/F22 (C1) | Login/Search/Create error & empty არ არსებობდა | 3 | ✅ Built | `login-error` · `search-empty` · `create-error` (`აღწერა სავალდებულოა`) |
| F20 | Block დადასტურების გარეშე | 2 | ✅ Built | `block-confirm` დიალოგი (ეფექტი ახსნილი + confirm/cancel) |
| F1 | გამოყენებული ფილტრი ფიდზე კვალს არ ტოვებს | 2 | ✅ Built | `home-filtered` — მოსაშორებელი ჩიპები + `8 შედეგი` + `გასუფთავება` |
| F13 | Waiting-ს დროის მოლოდინი არ აქვს | 2 | ✅ In-place | „ორგანიზატორი ჩვეულებრივ 24 საათში პასუხობს — შეგატყობინებთ…" |
| F18 | „Share my plan" ერთადერთი ინგლისური label | 2 | ✅ In-place | localized → **„გააზიარე გეგმა"** |
| F3/F4 | Filters-ს reset/count არ აქვს | 1–2 | ✅ In-place | `აჩვენე შედეგები (12)` + `გასუფთავება` |
| F28 | Notifications read/unread distinction-ის გარეშე | 2 | ✅ In-place | unread = leading `●` |
| F26 | Signup terms დაუკავშირებელი | 2 | ✅ In-place | `წესები` ხაზგასმული ლინკად |
| F23 | Create join-mode ახსნის გარეშე | 1 | ✅ In-place | helper: `დასტურით` vs `ავტომატურად` |
| F2/F30 | Control inconsistency (Segmented vs Chips; tabs vs Segmented) | 2 | ⬚ Recommended | owner-ის redesign call — დარჩა |
| F5, F6 (bookmark), F8, F10 (icons), F11, F12, F14, F16, F17, F21, F27, F29, F31 | minor | 1–2 | ⬚ Recommended | hi-fi/product გადაწყვეტილებები — დოკუმენტირებული, არა აშენებული |

**Strengths (რაც კარგად მუშაობს):** კონსისტენტური component-ენა (S1); სტატუსი ნათლად ჩანს სადაც
მნიშვნელოვანია (S2); ჩიხები არ არის — recovery დაპროექტებულია (S3); Trust & Safety ზედაპირზეა (S4);
expectation-setting copy (S5); გონივრული gating გზით (S6); empty states არსებობს (S7).

**Net:** ყველა sev-3 და ყველა safety/trust sev-2 finding ახლა გადაჭრილია canvas-ზე; ღია item-ები
minor-ია ან owner-ის product გადაწყვეტილებაა.

---

## Build/rebuild decisions

> წყარო: `REBUILD_PLAN.md` (6-ფაზიანი გეგმა) + `BUILD_PROGRESS.md` (living tracker) + `SESSION_HANDOFF.md` (decision arc).

- **მიზანი reverse-დ რამდენჯერმე შეიცვალა — ბოლო ინსტრუქცია იმარჯვებს.** ხუთი pivot:
  - **დასაწყისი:** „authenticity" — ფაილი ხელით-გაკეთებულად წაიკითხებოდეს, **განზრახ ხარვეზებითაც**.
  - **Pivot A:** owner-ს უნდა real component-ები ყველგან, HTML-თან დამთხვევა, `PAGE/MODAL` მარკერები frame-ის სახელში.
  - **Pivot B (მთავარი):** გარე forensic audit-მა თქვა „~90% AI-generated". „განზრახ ხარვეზების" დოქტრინა **მიტოვებულია** (ეს თვითონ არის ყველაზე ხმამაღალი AI-tell). შეიქმნა `DESIGN_STANDARD.md` (real type scale, layered semantic token, naming, gutter 16 / status bar 44, 32-item rubric); შესრულდა **retrofit-ით** (პროგრამული გადასვლა), არა სრული rebuild-ით.
  - **Pivot C:** owner — **„არ გადააჭარბო — wireframe-ებია"**, HTML = visual metric, მარტივად. გაუქმდა: Modal-Sheet-as-component, რთული flow-map/prototype/glossary, spacing-variable binding. გასწორდა ვიწრო input/button (42/42/46px).
  - **Pivot D (ბოლო):** owner — **ყველა variable და ყველა text style წაშალე**, დატოვე მხოლოდ component-ები + Page-1 wireframe-ები. გაკეთდა (flatten → detach → delete; **0 dangling binding**).
- **Phase 0–6 (REBUILD_PLAN):** P0 reads → P1 type styles + spacing + tokens → P2 components (atoms→molecules→organisms, Modal Sheet ადრე) → P3 A/B re-skin + Map rebuild → P4 Section C (19 ახალი) → P5 artifacts/prototype → P6 audit + flat Colors წაშლა ბოლოს.
- **შესრულდა:** 7 text style · Primitives(10)/Semantic(14)/Spacing(8) · token rebind (388) · text-style pass (786/786, 0 fractional) · Status Bar→44 · gutter→16 · hex cleanup (0 raw hex) · Section C 19/19 · old flat Colors წაშლილი · MANUAL_POLISH წაშლილი + CLAUDE §1d retired.
- **Section D (10 ეკრანი):** usability audit-ის შემდეგ დაემატა error/empty/loading/confirm state-ები + 6 in-place fix.
- **Final audit:** 5-agent workflow, verdict strong (5-of-6 PASS); punch-list გასწორებული (Event Card hug-height, taller textarea, Member Row compact, List Row wrap, Activity-A overflow, Map back-to-list pill, 24 component description).
- **Content bug fix-ები:** gibberish home cards (`ეფეფწეფქწე`) → real copy; 3× დუბლირებული „ლაშქრობა მთაწმინდაზე" → distinct events; search placeholder → „მოძებნე აქტივობა".
- **HTML განახლდა:** დაემატა Section D, `<h1>` → v5. (caveat: `<title>` და intro ჯერ კიდევ „v4".)

### use_figma ტექნიკური gotcha-ები (ხელახლა build-ისთვის)

- Write-ები **სერიულია** — თითო mutation ცალკე; read-ები შეიძლება batch-ში; throw → მთელი call rollback.
- ფონტი ყოველ call-ზე თავიდან ჩატვირთე (Regular/SemiBold/Bold).
- **`resize()` auto-layout-ს FIXED-ზე გადაამხის** — შემდეგ ხელახლა `primaryAxisSizingMode='AUTO'` (#1 bug).
- block width: `layoutSizingHorizontal='FILL'` **appendChild-ის შემდეგ**.
- auto-layout order: `insertChild(index,node)`, არა appendChild; x/y იგნორირდება auto-layout child-ზე.
- variable collection-ის წაშლამდე **flatten** (bound paint → plain hex, `setTextStyleIdAsync('')`).
- `get_screenshot` SECTION-ზე canvas (0,0)-დან რენდერდება → y>0 section-ს ცარიელი ადგილი ზევით (artifact, არა bug).
- HTML preview: `file://` blocked → `python3 -m http.server`; preview 300×642 ≈ 390×844 (~1.3×).

---

## Foundation / Figma IDs

> წყარო: `FOUNDATION_IDS.json`. **⚠️ DEAD/STALE:** ეს ფაილი ინახავს Phase-1 craft-rebuild-ის
> variable და text-style ID-ებს, **რომლებიც Pivot D-ში წაშლილია**. **ნუ ეცდები ამ ID-ებზე re-bind-ს.**

- **Collections (წაშლილი):** `Primitives` `99:488`, `Semantic` `99:499`, `Spacing` `99:514`; ძველი flat `Colors` `28:64`.
- **Primitives** `gray/0..900` = `99:489…99:498`. **Semantic** 14 alias = `99:500…99:513`. **Spacing** `space/0..7` = `99:515…99:522`.
- **Text styles** (7): `Display`, `Title/Large`, `Title/Small`, `Body`, `Label`, `Caption`, `Micro` — `S:…` ID-ებით.
- **როგორ გამოვიყენო:** მხოლოდ **ისტორიული/დიზაინ-ლოგიკის ცნობარად** — გვიჩვენებს რა token/style-სტრუქტურა იყო და როგორ უნდა აღდგეს hi-fi build-ში. ID-ები თვითონ აღარ მუშაობს.

### ცოცხალი (live) Figma ID-ები — `SESSION_HANDOFF.md`-დან

- **ფაილი:** `YD52gh0Ej1Vv3HZGwcbMZH` · ანგარიში `burdulimariami4@gmail.com` (ყოველთვის `whoami`).
- **Pages:** `Page 1` (`0:1`, ყველა ეკრანი) · `🧩 Components` (`10:2`).
- **Sections:** A `57:2` · B `57:3` · C `57:4` · D `141:802`.
- **~24 component (ცოცხალი, instance-ად გამოყენებული):** Status Bar `31:64` · Search Field `31:67` · Event Card `31:85` · Tab Bar set `56:66` · Header `50:2` · Icon Box set `47:11` · Button set `47:6` · Input Field set `47:18` · Note `47:19` · State Box `50:8` · Badge `47:12` · Tag set `50:15` · Toggle set `50:20` · Chip set `50:25` · Segmented `52:2` · Underline Tabs set `52:23` · Verify Steps set `52:39` · Chat Bubble set `52:44` · Avatar `50:26` · Member Row set `53:24` · List Row set `53:34` · Filter Button `53:35` · Category Strip `53:39` · SOS Button `50:27`.
- **Inline (განზრახ არა-component):** divider, skeleton/spinner, camera/face, map pin, star rating, avatar stack, generic `.card`, modal sheet shell (ხელით per-screen).

---

## განსხვავებები root CLAUDE.md-სთან

> root = `/Users/mariami/Documents/my project/CLAUDE.md`. analize-ის დოკები **ბევრად უფრო შორს წავიდა**
> wireframe-ებში, ვიდრე root-ის Phase 5 აღწერს. ქვემოთ კონფლიქტები (⚠️) და გაფართოებები (➕).

| # | სფერო | root CLAUDE.md | analize | ტიპი |
|---|---|---|---|---|
| 1 | **wireframe scope** | ფაზა 5 = `Wireframes_Tekla.html`, **7 ეკრანი**, თეკლას flow | **52 ეკრანი** Figma-ში (A11·B12·C19·D10), სამივე state | ➕ მასიური გაფართოება |
| 2 | **gutter / column** | „side margins **10px** → content **370px**" (§7-ის ფაილებში) | **gutter 16 → column 358** (FINAL, DESIGN_STANDARD §5b) | ⚠️ კონფლიქტი |
| 3 | **status bar** | არ აკონკრეტებს (HTML-ში 20px) | **44px** ყველა ეკრანზე (true iOS) | ⚠️ scale shift |
| 4 | **მე-3 ბარიერი (Section D)** | edge/error state-ები არ არის locked decision-ში | 10 ახალი error/empty/loading/confirm ეკრანი აშენდა (usability audit-ის შემდეგ) | ➕ გაფართოება |
| 5 | **SOS ქცევა** | „SOS/112" + „Share my plan" — ზუსტი ქცევა გაუწერელი | **SOS = დარეკავს 112-ს + ჯგუფის ჩატში მდებარეობას აქვეყნებს** (owner-ის გადაწყვეტილება) | ➕ კონკრეტიზაცია |
| 6 | **„Share my plan" label** | ტერმინი რჩება ინგლისურად (§8 დამკვიდრებული ტერმინი) | usability F18-ით **localized → „გააზიარე გეგმა"** | ⚠️ კონფლიქტი §8-თან |
| 7 | **wireframe ფერი** | „შავ-თეთრი, სტრუქტურაზე ორიენტირებული" | იგივე (grayscale) — ✅ თანხმდება | ✅ |
| 8 | **mobile-first / 390×844** | mobile-first ნაგულისხმევი | 390×844 iPhone 13/14 — ✅ თანხმდება | ✅ |
| 9 | **აქტივობის შექმნა v1** | სათაური, აღწერა(სავალდებ.), თარიღი, ადგილი, რაოდენობა, კატეგორია, რეჟიმი | `create` ეკრანი ზუსტად ამას ასახავს + ვალიდაცია | ✅ თანხმდება |
| 10 | **token/style არსებობა** | (არ ეხება Figma-ს ტექნიკას) | DESIGN_STANDARD ითხოვს token+style; **მაგრამ ბოლოს ყველა წაშლილია** (Pivot D) — DESIGN_STANDARD.md და FOUNDATION_IDS.json **stale** | ⚠️ შიდა stale |
| 11 | **ფაილების სახელები** | „არ იცვლება" (§8) | analize იყენებს `Wireframes_All_Screens_v2.html` (არა `Wireframes_Tekla.html`) — სხვა, ფართო ფაილია | ➕ ახალი artifact |
| 12 | **personas / locked decisions** | 3 persona, 5-layer Trust & Safety, ჰიბრიდული ფიდი, 3-დღიანი ჩატი | analize სრულად იცავს ამ locked decisions-ს ეკრანებში | ✅ თანხმდება |

**owner-ისთვის reconcile-სთვის (კონფლიქტები):**
1. **Gutter 10→16 და status bar 20→44** — analize-მა real-device scale აიღო; root-ის „370 column / 10 margin" ფრაზა მოძველდა. გადასაწყვეტია: root განახლდეს 16/358-ზე თუ Tekla-ს ძველი 7-ეკრანიანი wireframe ცალკე დარჩეს.
2. **„Share my plan" → „გააზიარე გეგმა"** — root §8 ამ ტერმინს დამკვიდრებულ ინგლისურ ტერმინად ინახავს; usability-მ ქართულად თარგმნა. ეს პირდაპირი კონფლიქტია — owner-მა უნდა აირჩიოს ერთი ვერსია და lock-ი ერთ ადგილას დადოს.
3. **stale დოკები** — `DESIGN_STANDARD.md` და `FOUNDATION_IDS.json` token/style ნაწილში მცდარ მდგომარეობას ასახავს (variable-ები წაშლილია). ახალი სესია დაიბნევა — განახლდეს ან მკაფიოდ მოინიშნოს „ისტორიული".
4. **scope გაორება** — root-ში ფაზა 5 = 7-ეკრანიანი Tekla flow; analize = 52-ეკრანიანი სრული პროდუქტი. owner-მა უნდა გადაწყვიტოს რომელია canonical deliverable (სავარაუდოდ 52-ეკრანიანი ემატება, არ ანაცვლებს — მაგრამ root-ის ფაზების ცხრილი უნდა აისახოს).

---

## რა გადადის Figma-ში (hi-fi build checklist)

- [ ] **52-ეკრანი როგორც caps** — A11 · B12 · C19 · D10; PAGE/MODAL მარკერი frame-ის სახელში; shared (map/filter/search) ერთხელ.
- [ ] **Token სისტემის აღდგენა** — Primitives (10 gray) → Semantic (14 alias) → component binding; hi-fi-ში ფერი მხოლოდ Semantic-დან (`interactive/default` = ერთადერთი წერტილი სადაც მომავალი ფერი/CTA შემოვა).
- [ ] **7 text style** — Display/Title-Large/Title-Small/Body/Label/Caption/Micro; მხოლოდ `{24,18,15,14,13,12,11}`, 0 fractional; Light წონის გარეშე.
- [ ] **Spacing scale** — 4-based `space/0..7`; **gutter 16 / column 358**; status bar **44**.
- [ ] **Component library (~26)** — atoms→molecules→organisms; Event Card 2-line title truncation; **Modal Sheet shell** (ყველა modal ამით); Map Marker / Map Result Card.
- [ ] **Standard skeleton** — Status Bar → Header → Content(grow) → Footer → Tab Bar; insertChild order; tab-root vs drill-in vs modal წესი.
- [ ] **Unhappy path (Section D)** — error/empty/loading/confirm state-ები first-class; SOS confirm (112 + location to group), block confirm, manage undo.
- [ ] **Trust & Safety surface** — verify badges, ratings, no-show history, persistent SOS (day-of + chat), Share my plan/გააზიარე გეგმა, Report/Block + anonymity note.
- [ ] **Copy lexicon lock** — „ანგარიშიდან გასვლა", „მოძებნე აქტივობა", „გაწევრიანების მოთხოვნა", „გაიარე ვერიფიკაცია"; gibberish/duplicate-ის გარეშე; string glossary.
- [ ] **Privacy წესი** — წევრის ხედი მხოლოდ მოდალია (ნდობის სიგნალები კი, პირადი ისტორია არა); პირადი მონაწილეობის ისტორია მხოლოდ საკუთარ profile-ზე.
- [ ] **Truncation/edge proof** — გრძელი title 2-line clamp; `შეტყობინებები` (ყველაზე გრძელი tab label) 390pt-ზე არ wrap-დება; `(1)/(0)` count variant.
- [ ] **Artifacts (optional, owner-ის გადაწყვეტ.)** — cover, swimlane flow-map (3 gate + status fork), 5 annotation callout, honest changelog/README. (Pivot C-მ ნაწილი გააუქმა wireframe-ის სიმარტივისთვის — hi-fi-ში დაბრუნება შეიძლება.)
- [ ] **გადასაწყვეტი კონფლიქტები** — „Share my plan" vs „გააზიარე გეგმა"; gutter 10 vs 16; stale დოკების განახლება.
