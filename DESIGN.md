# Design

> hi-fi ვიზუალური სისტემა, აგებული grayscale wireframe-დან + UI Kit ინვენტარიდან (`07_UI_Kit/UI_Kit_Inventory.md`). **დამტკიცებული** ცოცხალი reference: `07_UI_Kit/HiFi_Screens_DeepTeal.html` (10 ეკრანი). brand გადაწყვეტილი: **Deep Teal**. თარიღი: 2026-06-17 · განახლდა: 2026-06-19 (v7).
>
> **⚠️ Wireframe წყარო (canonical):** `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html` (**v7 · ~68 ეკრანი · flow-based F1–F11**). ძველი `05_Wireframes/Wireframes_All_Screens_v2.html` (52-ეკრანი, A/B/C/D state-based) = **frozen historical baseline**. ამ design-სისტემის component-ები v7-ის ეკრანებზე უნდა აისახოს.

## Theme

Light, product register. სუფთა თეთრი canvas + ერთი მთავარი brand-ფერი (**Deep Teal**), რომელიც მოქმედებებსა და აქცენტებს ატარებს. სითბო/იდენტობა brand-ფერსა და ტიპოგრაფიაშია, არა ფონში (AI-cream-bg თავიდან აცილებული). ერთი თემა — აღარ გადასართავი.

## Color (OKLCH)

### Deep Teal — brand ramp (primary = 600)
| ცვლადი | OKLCH | როლი |
|---|---|---|
| `--t-50`  | `oklch(.974 .014 210)` | tint bg / brand-soft |
| `--t-100` | `oklch(.935 .030 210)` | brand-soft-2 (tag-bg) |
| `--t-200` | `oklch(.875 .050 209)` | |
| `--t-300` | `oklch(.775 .072 208)` | |
| `--t-400` | `oklch(.655 .092 209)` | |
| `--t-500` | `oklch(.560 .106 210)` | |
| **`--t-600`** | **`oklch(.488 .104 211)`** | **primary (ღილაკი/აქცენტი)** |
| `--t-700` | `oklch(.418 .092 213)` | strong / hover / brand-ink (links) |
| `--t-800` | `oklch(.335 .072 215)` | |
| `--t-900` | `oklch(.258 .052 218)` | |

`--on-brand oklch(.99 .012 210)` (თეთრი ტექსტი filled brand-ზე). primary chroma ≤ .23 ✓; თეთრი ტექსტი --t-600-ზე ≥ 4.5:1 ✓.

### Neutrals (მსუბუქად teal-კენ გადახრილი)
`--page oklch(.964 .008 216)` (დოკ. ფონი) · `--screen oklch(.978 .004 220)` · `--card oklch(1 0 0)` · `--raised oklch(.967 .005 220)` · `--sunken oklch(.945 .006 220)`.
ტექსტი: `--ink oklch(.225 .013 230)` · `--ink-2 oklch(.39 .011 228)` · `--muted oklch(.53 .010 226)`.
ხაზი: `--line oklch(.908 .005 225)` · `--line-2 oklch(.848 .006 224)`.

### Semantic — Trust & Safety (ფუნქციური, brand-ისგან დამოუკიდებელი, **უცვლელი**)
| როლი | ფერი | soft | ink |
|---|---|---|---|
| confirmed | `--ok oklch(.52 .10 152)` | `oklch(.962 .035 152)` | `oklch(.40 .09 152)` |
| pending | `--warn oklch(.66 .12 70)` | `oklch(.958 .055 80)` | `oklch(.46 .085 60)` |
| rejected | ნეიტრალური (`--sunken` + `--muted`) | — | — |
| SOS / danger | `--danger oklch(.525 .205 25)`, თეთრი ტექსტი | `oklch(.955 .045 25)` | `oklch(.46 .16 25)` |
| women-only | `--women oklch(.52 .12 330)` | `oklch(.962 .035 330)` | `oklch(.44 .11 330)` |
| verified | `--verified oklch(.52 .12 245)` | — | — |
| rating (stars) | `--rating oklch(.78 .13 80)` | — | — |

**წესი:** სტატუსი/უსაფრთხოება ფერის გარდა ხატულითა და ფორმითაც (color-blind safe). SOS = ერთადერთი წითელი — brand წითელი არ არსებობს.

Elevation: `--e1 0 1px 2px /.06` · `--e2 0 6px 20px /.10` · `--e3 0 20px 50px /.20`.

## Typography
ერთი ოჯახი: **Noto Sans Georgian** (400/500/600/700), fallback system-ui. ქართულზე **არასდროს** uppercase. fixed rem scale.
page 22/700 · screen-title 17/700 · card-title 16.5/700 · section-label 13/700 · body 14.5/400 (lh 1.55) · meta 13/400 · button 15.5/600 · badge/tag 12/600 · tabbar 11/500.

## Spacing / Radius
4px base (4·8·12·16·24·32). radius: field/button 13–14 · card 18 · chip/pill 999 · sheet-top 24 · avatar 50% · device 47. touch ≥44px.

## Components (hi-fi, preview-დან)
ღილაკი (primary/secondary/SOS) · field/textarea/OTP · segmented · chips · toggle (.swt; women-only→women color) · search+filter · ecard (group: avatars+„N მიდის" / open: „N დაინტერესებულია") · tag (group=brand-soft / open=neutral) · badge (women) · avatar/avstack (verified ring=--ok) · statebox (confirmed) · note (brand / safe) · status badge (pending/confirmed/rejected) · list/member/chat rows · bubbles (them=raised / me=brand) · tabbar (5) · topbar/topnav · bottom-sheet modal (+grabber+scrim) · map (pins/cards/locate) · camera/verification (face/livetag/scan/dots) · profile (vbadges/stats).
icons: **Lucide**, inline SVG sprite, stroke 1.75–2, currentColor, aria-label ყველა icon-only ღილაკზე.

**v7-ში დამატებული/შეცვლილი პატერნები (hi-fi-ში ასასახი):**
- **flat feed** — ერთი ვერტიკალური ბრტყელი ლისტი (ახლოს-ჯერ), ცალკე labeled „შენთან ახლოს"/„ახალი საქართველოში" სექციების გარეშე; ფილტრისას → ბრტყელი „N შედეგი" ლისტი (ჰიბრიდი = დალაგების რიგი).
- **chips → ფილტრის ერთადერთი მეტაფორა** — segmented აღარ; `.chip`/`.chip.on` ფიდის კატეგორიაზე, ფილტრის sheet-ში (single-select „ტიპი"), აქტიური-ფილტრის row (`✕`-ით).
- **search overlay** — inline, ფეიჯს არ ხსნის (`.ovl` dim + focused surface); recents/suggest → results იმავე surface-ზე.
- **kv (key-value strip)** — `.kv`/`.kvr` აქტივობის დეტალებზე (თარიღი/დაწყება/ხანგრძლივობა/ხარჯი).
- **rate-host (close-out roster)** — ორგანიზატორის roster „მოვიდა/არ-მოვიდა" toggle-ით (no-show მხოლოდ აქ) + „კარგი კომპანიონი" chip.
- **rate (attendee)** — ვარსკვლავები ორგ.+აქტ. + per-member „👍 კარგი კომპანიონი" chip (mutually-exclusive, no-show-ის გარეშე).
- **create-gate** — ვერიფიკაცია gate (hard) + **close-out შეხსენება** (statebox + forward CTA). _DECIDED 2026-06-19: close-out = **რბილი შეხსენება (soft nudge)**, არა მკაცრი ბლოკი — „დახურე ახლა" ან „მოგვიანებით — შექმნა გავაგრძელო"; შექმნა ყოველთვის გრძელდება, ჩიხის გარეშე._
- **modal = full-page** — ყველა modal ფურცელი full-page-ია; ყველას ✕ (top); „მოგვიანებით" → „დახურვა".
- map: **„≣ სია" opt-in** (რუკიდან სიაში); ძებნა რჩება რუკაზე (re-pin).

## Motion
150–250ms; press/hover/active/tab; `prefers-reduced-motion` → instant. მოძრაობა სტატუსს გადმოსცემს, არა დეკორაციას.

## Imagery
რეალური ფოტო (აქტივობა) — Unsplash (გადამოწმებული URL); ნდობის ავატარები — `i.pravatar.cc`.
