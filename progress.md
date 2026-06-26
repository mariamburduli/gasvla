# გასვლა — Progress

> მოკლე სტატუსი: სად ვართ. დეტალები — `CLAUDE.md` (single source of truth). განახლდა: 2026-06-19 (v7 wireframe + doc-sync).

## სად ვართ ახლა
**ფაზა 5 wireframes ხელახლა აიგო → v7 (~68 ეკრანი, flow-based F1–F11)** — canonical ფაილი: `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html`. ძველი state-based v5 (52 ეკრანი, `05_Wireframes/`) = **frozen historical baseline**. ყველა ცოცხალი დოკი (brief/personas/journey/sitemap/flow + meta) **v7-თან სინქრონიზებულია** (2026-06-19) — იხ. `08_Final_…/phase1_review/doc_sync_changelog.md`.
- **ფაზა 7 (UI Kit) დასრულდა** + Figma-მდე საბოლოო აუდიტი (ვердиქti: GO); hi-fi build პრიორიტეტი — v7 ეკრანების ასახვა.
- ✅ **ორი product-direction DECISION (2026-06-19):** (1) **ფიდი = ერთი ბრტყელი ვერტიკალური ლისტი, ახლოს-ჯერ** — locked #2-ის canonical პრეზენტაცია; ორ-ბლოკიანი კონცეფცია დაცულია დალაგების რიგით (ლოკალური ჯერ). (2) **close-out = რბილი შეხსენება (soft nudge)** — მუდმივი შეხსენება + „დასახურია" badge, **არა** მკაცრი ბლოკი; ორგანიზატორს ახლის შექმნა ყოველთვის შეუძლია, supply არ ჩერდება.

## ბოლო ცვლილებები (2026-06-17)
- **პროდუქტის ლოგიკა დაიხვეწა (იხ. CLAUDE.md §5 #10–#12):** (1) **მძღოლის/მანქანის როლი** სრულად ამოღებულია ყველა ცოცხალი დოკუმენტიდან (ვერიფიკაცია, „ადგილების შეთავაზება", რისკის ჩარჩო); (2) **ენა** — ნაგულისხმევი ქართული, მეორე ინგლისური; (3) **გადახდის სისტემა აპში არ არის** — ფასი საინფორმაციოა ორ სცენარად: ღია აქტივობა = გარე საჯარო API-დან (info bridge), ჯგუფური = წევრები ერთად აფასებენ საერთო ხარჯს (ბენზინი/საჭმელი).
- **დასუფთავება:** backup-ები, ძველი wireframe-ვერსიები, stale figma-import HTML-ები, build-prompt-ები და მთლიანი `analize/` საქაღალდე გადატანილია **macOS Trash-ში** (აღდგენადი). ცოცხალი ცოდნა შენახულია `Analize_Synthesis.md`-ში.

## ფაზების სტატუსი
| # | ფაზა | სტატუსი | ადგილი |
|---|---|---|---|
| 1 | Product Brief | ✅ | `01_Brief/` |
| 2 | Personas (თეკლა/სანდრო/ნინო) | ✅ | `02_Personas/` |
| 3 | Journey Map | ✅ | `03_Journey_Map/` |
| 4 | Sitemap + User Flow | ✅ | `04_Sitemap_UserFlow/` |
| 5 | Wireframes | ✅ **v7 — ~68 ეკრანი, flow-based** (canonical) · v5 52-ეკრანი = historical | `08_Final_…/` · `05_Wireframes/` |
| 6 | Competitor Moodboard | ✅ | `06_Competitor_Moodboard/` |
| 7 | UI Kit | ✅ ახალი | `07_UI_Kit/` |

## ფაზა 5 — Wireframes
> **⭐ canonical = v7:** `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html` — **~68 ეკრანი, 11 flow-სექცია (F1–F11)**, ერთი flow იკითხება ზევიდან ქვევით. დუბლიკატები გაერთიანდა, 6 owner-case გასწორდა, flat feed + inline search overlay + rate-split + close-out (soft nudge). რაციონალი: `phase1_review/` (ia_reorg · search_feed_ux · critique_cases). ქვემოთ **historical v5** (52 ეკრანი, state-based) — frozen baseline.

### (HISTORICAL) v5 — 52 ეკრანი, state-based
`05_Wireframes/Wireframes_All_Screens_v2.html` — **52 ეკრანი, 3 მდგომარეობად** (A არაავტორიზებული · B ავტ.+არავერიფიცირებული · C ავტ.+ვერიფიცირებული) + 10 ცდომის/ცარიელი/დადასტურების ეკრანი. v7-მ ეს flow-ად გადააწყო და გააფართოვა.
- ისტორია: … → v4 (42 ეკრანი, 3-state) → **v5** (გუნდის წევრის `analize/` rebuild შემოვიდა — superset, ყველა ძველი ეკრანი დარჩა + 10 ახალი edge/error/empty: `v1-error`, `v2-error`, `v2-processing`, `login-error`, `create-error`, `search-empty`, `home-filtered`, `manage-after`, `sos-confirm`, `block-confirm`). ძველი v4 → `Wireframes_All_Screens_v2_backup_v4.html`.
- **Figma-მდე საბოლოო აუდიტი:** `05_Wireframes/Final_Audit_PreFigma.md` — ვердиქti **GO**: ჩიხი არ არის, ობოლი ეკრანი არ არის, 3 პერსონას flow სრულად დაფარულია, ჩაკეტილი გადაწყვეტილებები (a)–(e) გავლილია.
- **გუნდის წევრის სამუშაოს შეჯამება:** `Analize_Synthesis.md` (root) — 52-ეკრანის რუკა, Design Standard, usability findings, conflict-ების სია.
- აუდიტი/რაციონალი (ძველი, რჩება): `15Cases_Analysis.md`, `Gasvla_UX_Thinking_Process.html`, `Audit_Nielsen_2Screens_v2.*`. (backup-ები, build-prompt-ები და ძველი ვერსიები Trash-შია.)
- ჩაკეტილი გადაწყვეტილებები ხელუხლებელი (რეგ-გარეშე აღმოჩენა · ჰიბრიდული ფიდი+რუკა · Trust & Safety · „ვინ მიდის" მოთხოვნამდე · ჯგუფ.ჩატი 3 დღე).

## ფაზა 7 — UI Kit (ახალი)
`07_UI_Kit/UI_Kit.html` (ვიზუალური) + `UI_Kit_Inventory.md` (აუდიტი). 10 აგენტით ამოღებული: ფერი · ტიპოგრაფია · spacing · radius · borders · ~50 კომპონენტი · 16 იკონა (→Lucide) · 9 პატერნი · 21 hi-fi gap. grayscale საფუძველი; ფერი/icon-set/hi-fi-მასშტაბი = TBD.

## ღია / შესათანხმებელი (აუდიტიდან — Figma-მდე გადასაწყვეტი)
- [ ] **ტერმინის კონფლიქტი:** „Share my plan" (CLAUDE.md §8 — English) vs „გააზიარე გეგმა" (wireframe-ში ლოკალიზებულია). ერთი უნდა აირჩეს და ერთ ადგილას ჩაიკეტოს.
- [ ] **Design Standard-ის გამოყენება:** `Analize_Synthesis.md` ინახავს design-ლოგიკას (წყარო-ფაილები Trash-შია). ⚠️ ძველი Figma variable/text-style სისტემა წაშლილია (Pivot D) — ცოცხალ `99:*` variable IDs-ს ნუ მიამაგრებ; UI kit ხელახლა, მარტივად აიგება (იხ. ქვემოთ — Starter UI Kit პრომტი).
- [ ] **layout scale:** ძველი მაჩვენებლები (gutter 10 / col 370 / sb 20) vs real-device (gutter 16 / col 358 / sb 44) — hi-fi-სთვის real-device scale აიღე (ლუწი მნიშვნელობები).
- [x] waitlist / „მომლოდინეთა სია" — **გადაწყდა v7-ში:** სავსე ჯგუფი (6/6) → მარტივი **notify-me** („შემატყობინე გათავისუფლებისას"), არა დროით-შეზღუდული რიგი. User_Flow R5 განახლდა. (დროით-შეზღუდული რიგი = v1 non-goal.)

## ღია / შემდეგი ნაბიჯები
- [ ] **Figma იმპორტი** — State A აიტვირთა (node 76:645); **B/C გასაგრძელებელია** (html.to.design).
- [ ] **Brand ფერების განსაზღვრა** — semantic slots TBD (accent · status · SOS→წითელი · women-only).
- [ ] Hi-fi type/spacing/radius scale (mapping უკვე გაწერილია kit-ში).
- [ ] Hi-fi ეკრანების აწყობა Figma-ში UI kit-ით.
- [ ] (კოდი) `.lock`/`.bar.l` dead-code · ფერ-/radius-dedup · aria-label ხარვეზები (↺ ⚑ ⊘ ›).
- [ ] CLAUDE.md §9 ღია კითხვები: MVP საზღვარი · North Star მეტრიკა · TKT.ge აგრეგაცია.

## ინსტრუმენტები
Figma MCP + html.to.design (იმპორტი) · gemini CLI (ქართული თარგმანი) · ვების ძებნა (კონკურენტები).
