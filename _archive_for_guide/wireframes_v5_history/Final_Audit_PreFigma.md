# Final Audit — Pre-Figma (hi-fi-სთვის მზადყოფნა)

> ⚠️ **HISTORICAL (2026-06-19).** ეხება **v5 — 52-ეკრანიან, state-based** wireframe-ს (`Wireframes_All_Screens_v2.html`). ამჟამინდელი canonical = **v7 (~68 ეკრანი, flow-based)**: `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html`. v7-ის adversarial აუდიტი: `08_Final_…/impeccable_v7/` + `phase1_review/`.

> ფინალური „ready to build hi-fi in Figma" აუდიტი. წყარო: `Wireframes_All_Screens_v2.html` (52 ეკრანი).
> თარიღი: 2026-06-17 · მიდგომა: მხოლოდ შემოწმება და ანგარიში — არაფერი არ გადაწერილა.

---

## ვერდიქტი: **GO-with-notes** ✅

ლოგიკა სრულია: ყველა აღწერილი სცენარს აქვს ეკრანი, ყველა ჩიხი (failure/empty) გასასვლელით მთავრდება, და ჩაკეტილი გადაწყვეტილებები დაცულია. ერთი 🔴 blocker (ცოცხალი blocker კი არა — დოკუმენტაციის შეუსაბამობა) და რამდენიმე 🟡 should-fix რჩება. ეს არ აჩერებს Figma-ში დაწყებას.

---

## შეჯამება

- **52/52 ეკრანი დადასტურდა.** ფაილში ზუსტად 52 `class="frame"` (აქედან 13 `modal`). სამივე მდგომარეობა (A არაავტ. · B ავტ.+არავერიფ. · C ავტ.+ვერიფ.) + ცალკე „D — მდგომარეობები" სექცია (errors/empty/dialogs).
- **არცერთი ჩიხი არ ბლოკავს მომხმარებელს.** ყველა terminal/failure/empty ეკრანს აქვს მკაფიო წინა გასასვლელი (CTA). `rejected` და `cancelled` მართლაც სთავაზობს 2 ალტერნატივას + „აღმოჩენაზე დაბრუნება" (ჩაკეტ. გადაწყვეტილების შესაბამისად).
- **სამივე პერსონის flow დაფარულია** — თეკლა (discover→ვინ მიდის→მოთხოვნა→ლოდინი→დადასტურდა/უარი→day-of→Share my plan→შეფასება), სანდრო (open→browse→detail→go, არასდროს იძულებითი რეგისტრაცია), ნინო (create→publish→manage→no-show/after).
- **ჩაკეტილი გადაწყვეტილებები (§5) დაცულია:** რეგ-გარეშე აღმოჩენა, ჰიბრიდული ფიდი + რუკა, „ვინ მიდის" მოთხოვნამდე, tab-bar root-ეკრანებზე, Trust & Safety ხუთივე შრე ზედაპირზეა.
- **მთავარი note:** დოკუმენტებში (Sitemap, CLAUDE.md §5.9 _ძველი_) კიდევ ფიგურირებს „მძღოლის ფოტო-ვერიფიკაცია" — ეს wireframe-ში სწორად ამოღებულია (ქეისი 8). ეს დოკუმენტაციის sync-ია, არა ეკრანის ხარვეზი.

---

## 1. ეკრანების დაფარვა

### თეკლა (მაძიებელი) — ჯგუფური flow
| სცენარი | ეკრანი | სტატუსი |
|---|---|---|
| ხსნის აპს — აღმოჩენა | `a-home` | ✅ |
| ფიდის ფილტრი (+women-only) | `filter`, `home-filtered` | ✅ |
| აქტივობის გვერდი + ვინ მიდის | `a-activity`, `a-attendees`, `member` | ✅ |
| „შევუერთდე" → შესვლა → ვერიფიკაცია | `login`/`signup`/`signup-success` → `v1`/`v2`/`v3` | ✅ |
| ჯგუფური აქტ. (ვერიფიცირებული) → მოთხოვნა | `c-activity` → `cover` | ✅ |
| მოთხოვნა გაიგზავნა — ლოდინი | `waiting` | ✅ |
| სტატუსი ფიდზე („ვუერთდები") | `c-myact` (სტატუს-ბეჯებით) | ✅ |
| უარი + 2-3 ალტერნატივა | `rejected` | ✅ |
| დადასტურდა | `confirmed` | ✅ |
| day-of (Share my plan + რუკა + ჩატი + SOS) | `activity-joined` | ✅ |
| ჯგუფი/ღონისძიება გაუქმდა → ალტერნატივები | `cancelled` | ✅ |
| ჯგუფური ჩატი (3 დღე) | `chat`, `chats` | ✅ |
| შეფასება (მე-2 დღეს) | `rate` | ✅ |
| ჯგუფი სავსე → მომლოდინეთა სია | — | ⚠️ (იხ. ქვემოთ) |

### სანდრო (Solo) — ღია ღონისძიება
| სცენარი | ეკრანი | სტატუსი |
|---|---|---|
| ხსნის — პირდაპირ ფიდი, რეგ-გარეშე | `a-home` | ✅ |
| ათვალიერებს / რუკა / ძებნა | `map`, `search`, `search-empty` | ✅ |
| ღია ღონისძიების დეტალი — მოთხოვნა არ არის | `b-activity-open` | ✅ |
| „დაინტერესება" ვერიფიკაციის გარეშე | `b-activity-open` (outline ღილაკი) | ✅ |
| არასდროს იძულებითი რეგისტრაცია | მთელ A-მდგომარეობაში „შესვლა" არჩევითია | ✅ |

### ნინო (ინიციატორი) — მიწოდება
| სცენარი | ეკრანი | სტატუსი |
|---|---|---|
| აქტივობის შექმნა (+სავალდ. აღწერა) | `create`, `create-error` | ✅ |
| შესაქმნელად ვერიფიკაცია (gate) | `b-create-gate`, `b-myact` | ✅ |
| გამოქვეყნება | `published` | ✅ |
| მოთხოვნების მართვა (per-activity) | `c-myact-host` → `manage` | ✅ |
| დადასტ./უარყ. + undo | `manage-after` | ✅ |
| no-show ისტორია | `manage`, `manage-after` (გამოუცხადებლობა) | ✅ |
| ორგანიზატორის ნდობა (პროფილი) | `profile`, `c-member` | ✅ |

### მდგომარეობები A/B/C + ვერიფიკაცია
| სცენარი | ეკრანი | სტატუსი |
|---|---|---|
| A — არაავტ. (ფიდი, detail, wall, login/signup) | `a-home`,`a-activity`,`a-attendees`,`member`,`a-wall`,`login`,`signup`,`signup-success` | ✅ |
| B — ავტ.+არავერიფ. (gate-ები) | `b-home`,`b-activity-group`,`b-activity-open`,`b-myact`,`b-create-gate`,`b-notifications`,`b-chats`,`b-profile`,`settings` | ✅ |
| C — ავტ.+ვერიფ. | `c-activity`,`c-member`,`c-myact`,`c-myact-host`,`profile`,`notifications`,`chats` | ✅ |
| ვერიფიკაცია happy path (1·2·3) | `v1`,`v2`,`v3` | ✅ |
| ვერიფიკაცია error/loading | `v1-error`,`v2-error`,`v2-processing` | ✅ |
| სხვა error states | `login-error`,`create-error`,`search-empty` | ✅ |

**⚠️ ერთადერთი ნახევრად-დაფარული სცენარი:** „ჯგუფი სავსე → მომლოდინეთა სია (waitlist, დროით-შეზღუდული დადასტურება)" — აღწერილია `User_Flow_Tekla.md`-ში (ნაბიჯი 4, `R5`), მაგრამ ცალკე ეკრანი არ აქვს. `waiting` ეკრანი მხოლოდ „დასტურის მოლოდინში"-ს ფარავს, არა „მომლოდინეთა N-ე ადგილზე ხარ"-ს. იხ. §5 🟡.

---

## 2. ჩიხები (dead-ends)

ყველა terminal/failure/empty ეკრანი შემოწმდა — **არცერთი არ ტოვებს მომხმარებელს გასასვლელის გარეშე**:

| ეკრანი | ტიპი | წინა გასასვლელი (CTA) | ✅ |
|---|---|---|---|
| `rejected` | failure | 2 ალტერნატივა (დაჭერადი ›) + „აღმოჩენაზე დაბრუნება" (outline) | ✅ ჩაკეტ. დაცულია |
| `cancelled` | failure | 2 ალტერნატივა + „აღმოჩენაზე დაბრუნება" | ✅ |
| `waiting` | pending | „მოთხოვნის გაუქმება" + „ჩემი აქტივობები"-ს მინიშნება | ✅ |
| `search-empty` | empty | „ფილტრების გასუფთავება" + „სცადე სხვა სიტყვა" | ✅ |
| `v1-error` | error | „ხელახლა გაგზავნა 25 წმ-ში" + retry; CTA disabled სანამ კოდი არასწორია | ✅ |
| `v2-error` | error | „ხელახლა გადაღება" | ✅ |
| `v2-processing` | loading | spinner + ავტ. გაგრძელება (CTA disabled) | ✅ |
| `login-error` | error | „შესვლა" retry + „დაგავიწყდა პაროლი?" | ✅ |
| `create-error` | validation | inline error + disabled publish, ველის შევსება ხსნის | ✅ |
| `sos-confirm` | confirm | „დარეკე 112-ს…" + „გაუქმება" | ✅ |
| `block-confirm` | confirm | „დაბლოკვა" + „გაუქმება" | ✅ |
| `b-chats` / `b-myact` | empty | აღწერა + tab-bar + CTA (`+ შექმენი`) | ✅ |
| `a-wall` | gate | „შესვლა" + „დარეგისტრირდი" + tab-bar | ✅ |
| `b-create-gate` / `b-activity-group` | gate | „გაიარე ვერიფიკაცია" + „მოგვიანებით" | ✅ |
| `published` | success | „გაზიარება" + „ნახვა" | ✅ |
| `signup-success` | success | „გაიარე ვერიფიკაცია" + „მოგვიანებით" | ✅ |
| `confirmed` | success | „ჯგუფური ჩატის გახსნა" + „აქტივობის ნახვა" | ✅ |

**`rejected` ჩაკეტილი გადაწყვეტილების შემოწმება:** ✅ ეკრანზე ნათლად წერია „სცადე ერთ-ერთი ალტერნატივა ქვემოთ" + ორი დაჭერადი „მსგავსი ლაშქრობები" ბარათი (მთავარი action) + „აღმოჩენაზე დაბრუნება" outline ღილაკი. ზუსტად ისე, როგორც §5 და ქეისი 9 მოითხოვს.

**დასკვნა: 0 ჩიხი.**

---

## 3. მიუწვდომელი / ობოლი ეკრანები

ყველა 52 ეკრანი reachable-ია captions/docs-ში აღწერილი flow-დან. ცალკე „ცოცხალი ბმულები" ფაილში არ არის (ეს სტატიკური wireframe-ია), მაგრამ თითო caption აცხადებს entry-point-ს. შემოწმდა — **ობოლი ეკრანი არ არის**:

- `member` / `c-member` ← `a-attendees` / `c-myact` „ვინ მიდის სია" (სახელზე დაჭერა).
- `waiting`/`rejected`/`confirmed` ← `c-myact` ბარათები (caption ცხადად ამბობს: მოლოდინში→waiting, უარყოფ.→rejected, დადასტ.→day-of).
- `activity-joined` ← `confirmed` „აქტივობის ნახვა".
- `cancelled` ← `notifications` „ღონისძიება გაუქმდა · ნახე ალტერნატივები".
- `sos-confirm` ← `chat` / `activity-joined` SOS.
- `block-confirm` ← `report` „დაბლოკვა".
- `report` ← `member`/`c-member`/`chat`.
- `rate` ← `notifications` „შეაფასე გუშინდელი აქტივობა".
- `manage`/`manage-after` ← `c-myact-host` „N მოთხოვნა ›".
- error/processing ეკრანები ← შესაბამისი happy-path ეკრანის action.

**არცერთი ეკრანი არ არის ორფანი; არცერთი caption-ში ნახსენები დანიშნულება არ რჩება ეკრანის გარეშე** — ერთი გამონაკლისის გარდა: `waiting` caption ამბობს „(ან შეტყობინებიდან)", რაც OK; და waitlist-მდგომარეობას (§1 ⚠️) ეკრანი არ აქვს — ეს მისი dest-ის გარეშე დარჩენა კი არ არის, არამედ docs-ში არსებული სცენარი ეკრანის გარეშე.

---

## 4. ჩაკეტილი გადაწყვეტილებების შემოწმება (CLAUDE.md §5)

| # | გადაწყვეტილება | მტკიცებულება | ✅/⚠️ |
|---|---|---|---|
| (a) | აღმოჩენა რეგ-გარეშე; login მხოლოდ სოც. მოქმედებაზე | `a-home`/`a-activity` იხსნება login-ის გარეშე; CTA-ზე „დაჭერისას გაიხსნება შესვლის ფურცელი"; `a-wall` ცხადად ამბობს „დაათვალიერე თავისუფლად" | ✅ |
| (b) | ჰიბრიდული ფიდი + რუკის ხედი | `a-home` ფიდი + `mappill` „რუკა" → `map`; `home-filtered` ჩიპებით | ✅ (იხ. note) |
| (c) | „ვინ მიდის" ჩანს მოთხოვნამდე | `a-activity` (ანონიმსაც), `a-attendees`, „ვინ მიდის (12)" + ავატარები; caption ცხადად ფიქსავს ჩაკეტ-ს | ✅ |
| (d) | tab-bar root-ეკრანებზე | `a-home`,`b-home`,`home-filtered`,`b-myact`,`c-myact`,`c-myact-host`,`b-notifications`,`notifications`,`b-chats`,`chats`,`b-profile`,`profile`,`a-wall` — ყველას აქვს `tabbar`; drill-in-ებს — `‹` უკან | ✅ |
| (e) | Trust & Safety ხუთი შრე | ვერიფიკაცია (`v1/v2/v3`), women-only ფილტრი (`filter`,`settings` gender-gated), Share my plan (`activity-joined`), SOS (`chat`,`activity-joined`,`sos-confirm`), Report/Block (`report`,`block-confirm`), no-show (`manage`,`manage-after`,`rate`,`member`) | ✅ ხუთივე ზედაპირზე |

**Note (b):** ჰიბრიდული ფიდის ორი ბლოკი — „შენთან ახლოს" / „ახალი მთელ საქართველოში" — `a-home`-ში სათაურებად **არ არის გამოყოფილი**; ბარათები გვერდიგვერდ ჩამოთვლილია მანძილით (3.2 კმ, 5.1 კმ). Sitemap ცხადად ითხოვს ორ დასახელებულ ბლოკს. ეს არ არღვევს ლოგიკას (რუკა + ფილტრი არსებობს), მაგრამ hi-fi-მდე გასარკვევია — იხ. §5 🟡.

**Map ხელმისაწვდომობა B/C-ში:** captions ამბობს „იდენტურია B/C-ში" — `map`/`filter`/`search` ერთხელ აშენდა და გაზიარებულია. OK.

---

## 5. ხარვეზები და რეკომენდაციები

### 🔴 Blocking (Figma-მდე გასასწორებელი)
1. **დოკუმენტაციის sync — „მძღოლის ფოტო-ვერიფიკაცია".** `04_Sitemap_UserFlow/Sitemap.md` (ხ. 39, 60) და CLAUDE.md §5.9-ის ძველი ფრაზეოლოგია კიდევ ახსენებს „მძღოლის ფოტო-ვერიფიკაციას", რომელიც wireframe-მა სწორად ამოიღო (ქეისი 8 + 15Cases §0.7). _ეს არ არის ეკრანის ხარვეზი_ — wireframe სწორია. მაგრამ Figma-ში გადასვლამდე source-of-truth დოკუმენტები უნდა დაემთხვას ერთმანეთს, თორემ hi-fi-ში არასწორი ველი შეიძლება დაბრუნდეს. (CLAUDE.md §5.9 უკვე განახლებულია; **Sitemap.md ჯერ არა**.)

> შენიშვნა: ცოცხალი flow-ჩიხი / მიუწვდომელი ეკრანი / ჩაკეტილი-გადაწყვეტილების დარღვევა — **0**. ერთადერთი blocker დოკუმენტების შეუსაბამობაა, არა wireframe-ის ლოგიკა.

### 🟡 Should-fix (hi-fi-ში გასაკეთებელი, ახლა არ ბლოკავს)
2. **Waitlist / მომლოდინეთა სია ეკრანი არ არსებობს.** `User_Flow_Tekla.md` `R5` (ჯგუფი სავსე → დროით-შეზღუდული დადასტურება) ცალკე ეკრანს არ ფარავს. `waiting` მხოლოდ „დასტურის მოლოდინს" აჩვენებს. რეკომენდაცია: ან დაემატოს `waitlist` მდგომარეობა, ან ცხადად ჩაიწეროს v1 non-goal-ად.
3. **ჰიბრიდული ფიდის ორი დასახელებული ბლოკი (`a-home`).** „შენთან ახლოს" / „ახალი მთელ საქართველოში" სათაურები ფიდში არ ჩანს. hi-fi-ში დაემატოს section-სათაურები, რომ Sitemap-ს დაემთხვას.
4. **Component-control შეუსაბამობები (USABILITY_AUDIT F2/F30).** `filter`-ში single-select ჯგუფები ორ კონტროლს იყენებს (seg vs chips); `c-myact` underline-tabs vs `profile` segmented იგივე „ვუერთდები/ვაორგანიზებ" გასაყოფად. ერთიანი კონტროლი hi-fi-მდე აირჩიე.
5. **`a-attendees`-ში women-only badge-ის ახსნა / verified-tick row-ზე** (F11/F31) — ნდობის სიგნალი ერთი დაჭერით იქით; სურვილისამებრ row-ზე გამოტანა.

### 🟢 Nice-to-have
6. **„Share my plan" ლოკალიზაცია.** `activity-joined`-ში ჯერ ინგლისურია (USABILITY_AUDIT F18 აღნიშნავს, რომ resolution log-ში „გააზიარე გეგმა"-დ გასწორდა, მაგრამ ეკრანზე კიდევ „Share my plan" წერია). გადაწყვიტე — brand term თუ ქართული. (CLAUDE.md-ის ლექსიკონი „Share my plan"-ს დამკვიდრებულ ტერმინად ტოვებს — ამიტომ 🟢, არა 🟡.)
7. **`waiting` ETA + `confirmed`/`waiting`/`rejected` header-ის გარჩევა** (F13/F14) — header სამივეზე „მოთხოვნის სტატუსი"; სურვილისამებრ მდგომარეობა header-ში.
8. **aria-label-ები გლიფ-ღილაკებზე** (↺ ⚑ ⊘ › ↗ ≡) — progress.md-ში უკვე აღნიშნული code-debt; hi-fi-ში ან handoff-ში.
9. **Save / bookmark** (F6) — აღმოჩენის core loop-ისთვის სასარგებლო; v1 non-goal-ად ჩაითვალოს თუ დაემატოს.

---

## დანართი — ეკრანების სრული სია (52)

**A (11):** `a-home` · `map` · `filter` · `search` · `a-activity` · `a-attendees` · `member` · `a-wall` · `login` · `signup` · `signup-success`
**B (11):** `b-home` · `b-activity-group` · `b-activity-open` · `v1` · `v2` · `v3` · `b-myact` · `b-create-gate` · `b-notifications` · `b-chats` · `b-profile`
**Shared/C (17):** `settings` · `c-activity` · `cover` · `c-member` · `c-myact` · `waiting` · `rejected` · `confirmed` · `activity-joined` · `cancelled` · `c-myact-host` · `create` · `published` · `manage` · `chat` · `chats` · `rate`
**C cont. (3):** `notifications` · `profile` · `report`
**D — States/Errors (10):** `sos-confirm` · `block-confirm` · `manage-after` · `v1-error` · `v2-error` · `v2-processing` · `login-error` · `create-error` · `search-empty` · `home-filtered`

**სულ: 11 + 11 + 17 + 3 + 10 = 52** ✅ (13 modal: `filter`,`member`,`login`,`signup`,`signup-success`,`cover`,`c-member`,`published`,`rate`,`report`,`sos-confirm`,`block-confirm`,`login-error`)
