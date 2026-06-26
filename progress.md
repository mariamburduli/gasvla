# გასვლა — Progress

> მოკლე სტატუსი: სად ვართ. დეტალები — `CLAUDE.md` (single source of truth). განახლდა: **2026-06-27** (Figma ინტერაქტიული პროტოტიპი + ფაილების რეორგანიზაცია).

## სად ვართ ახლა
**ყველა ფაზა (1–7) დასრულებულია.** brief → personas → journey → sitemap/flow → wireframes (v7) → competitor moodboard → UI kit + hi-fi + **ინტერაქტიული Figma პროტოტიპი**.
- **Phase 2 hi-fi:** `07_UI_Kit/ui_screens.html` — **69 hi-fi ეკრანი, Deep Teal**; დიზაინ-სისტემის დოკი: `07_UI_Kit/UI_Kit.html`.
- **Figma (`YD52gh0Ej1Vv3HZGwcbMZH`):** gold-standard UI kit + **UI·Screens** hi-fi (page `239:954`) + **ინტერაქტიული პროტოტიპი** — 73 frame, **0 dead-end · 0 unreachable**, 16 named flow, 373 reaction. რეპორტი: `07_UI_Kit/Figma_Prototype_Build_Report.md`. → Present mode-ში ტესტი flow-დან „🚶 Guest discovery".
- **ფაილების რეორგანიზაცია (2026-06-26):** ძველი `08_Final_…` სამუშაო საქაღალდე **დაიშალა** → canonical ფაილები ფაზების საქაღალდეებში დაბრუნდა (ამიტომ აღარაა ცარიელი `07_UI_Kit/`); პროცეს/აუდიტ/prompt მასალა → **`_archive_for_guide/`** (გზამკვლევის ასაგებად). იხ. `_archive_for_guide/README.md`.

## ჩაკეტილი გადაწყვეტილებები (downstream არ ეწინააღმდეგება)
**Brand = Deep Teal** (oklch .488 .104 211) · **ფიდი** = ერთი ბრტყელი ვერტიკალური ლისტი, ახლოს-ჯერ (locked #2) · **close-out** = soft nudge (არა hard block) · **მძღოლი/მანქანის როლი ამოღებულია** · **ენა** = KA default, EN secondary · **გადახდა აპში არ არის** (ფასი საინფორმაციო — ღია აქტ. გარე API, ჯგუფური = საერთო ხარჯის ერთობლივი შეფასება).

## ფაზების სტატუსი
| # | ფაზა | სტატუსი | ადგილი |
|---|---|---|---|
| 1 | Product Brief | ✅ | `01_Brief/` |
| 2 | Personas (თეკლა/სანდრო/ნინო) | ✅ | `02_Personas/` |
| 3 | Journey Map | ✅ | `03_Journey_Map/` |
| 4 | Sitemap + User Flow | ✅ | `04_Sitemap_UserFlow/` |
| 5 | Wireframes (v7 — ~69 ეკრანი, flow-based F1–F11) | ✅ | `05_Wireframes/Wireframes_All_Screens.html` |
| 6 | Competitor Moodboard | ✅ | `06_Competitor_Moodboard/` |
| 7 | UI Kit · Hi-fi · Prototype | ✅ | `07_UI_Kit/` + Figma |
| + | Translations (აპის სტრიქონები, KA) | ✅ | `07_Translations/Georgian.md` |

## ფაილური სტრუქტურა (2026-06-26 რეორგი)
- **ცოცხალი deliverable:** master docs (`CLAUDE.md` · `PRODUCT.md` · `DESIGN.md` · `progress.md` · `Presentation_10min.md`) + ფაზები `01_…`–`07_…` + `07_Translations/` + `_Combined/`.
- **არქივი `_archive_for_guide/`** (70 ფაილი — გზამკვლევის წყარო, **არა** ცოცხალი deliverable): `prompts/` · `reviews_audits/` · `wireframes_v5_history/` (ძველი v5, byte-identical დუბლი + აუდიტები) · `figma_build_logs/` · `proto_qa_scratch/`.

## ღია / შემდეგი ნაბიჯები
- [ ] **„07_" ნუმერაცია:** `07_Translations` და `07_UI_Kit` ორივე „07_"-ით იწყება (რეორგამდელი). სურვილისამებრ `07_Translations` → `08_Translations`.
- [ ] **პროტოტიპის ტესტი** Present mode-ში (16 flow); ცნობილი gap-ები (open/full CTA → back, map in-map search, Create-error/SOS-fail = flow-start) იხ. რეპორტში.
- [ ] **ტერმინის lock:** „Share my plan" (EN) vs „გააზიარე გეგმა" (ლოკალიზებული) — ერთი აირჩიე და ჩაკეტე.
- [ ] **CLAUDE.md §9 ღია კითხვები:** MVP-ის საზღვარი (non-goals) · ერთი North Star მეტრიკა (discovery → attendance) · TKT.ge აგრეგაცია (assumption + fallback).

## ინსტრუმენტები
Figma MCP (**ნატიური build** — `use_figma`) · ვების ძებნა (კონკურენტები) · Google Drive/Gmail.
⚠️ **html.to.design (HTML→Figma იმპორტი) = owner-consent-only** (CLAUDE.md guardrail) — Figma-ს UI kit/ეკრანები/პროტოტიპი აიგო **ნატიურად, იმპორტის გარეშე**.
