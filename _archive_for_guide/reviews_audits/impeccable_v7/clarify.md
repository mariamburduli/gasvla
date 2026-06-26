# Impeccable · clarify — Gasvla v7 wireframes (UX-copy audit)

> Method: `~/.claude/skills/impeccable/reference/clarify.md`. Mode: **FLAG-ONLY** (no edits made).
> Target: `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html` — v7, 68 screens, 11 flows (F1–F11).
> Voice ground (`PRODUCT.md` §Brand Personality): **სანდო · მოწვევითი (warm) · მარტივი**; encouraging not commanding; neutral in failure; established English terms kept (Trust & Safety, Solo, SOS, Share my plan, ბეჯი); Georgian **never** uppercase.
> Scope note: `.cap`, `.statehdr`, `.statesub`, and the `<!-- CHANGELOG -->` block are **designer-facing annotations**, not product UI — English jargon there (PAGE, MODAL, day-of, rate-host, gate, close-out…) is out of scope and was excluded. Only in-frame (`.frame`) Georgian microcopy was audited.

---

## Verdict on the earlier unifications — do they hold?

All four earlier passes **hold across every screen**. Verified by full-file grep:

| Unification | Result | Evidence |
|---|---|---|
| **შემოერთება** (unified join term) | ✅ Holds. One root `შემოერთ-/შემოგიერთ-/შესაერთ-` everywhere a CTA/label joins a group. No leftover `გაწევრიანება`/`შეერთება`-as-button. (`შეერთება` at line 504 and `შეუერთდე` at 518 are correct grammatical inflections in running text, not competing button labels.) | 310, 327, 361, 368, 383, 740, 745, 998, 950 |
| **Report → გასაჩივრება** | ✅ Holds. 14 occurrences, all `გასაჩივრება`. Zero `რეპორტ`/`Report` leaks. | 405–485, 1286 |
| **დადასტურებული → ვერიფიცირებული for identity** | ✅ Holds and is cleanly split. `ვერიფიცირებული` = identity/badge (16×); `დადასტურებ-` is confined to **request status** (`მოლოდინში`/`დადასტურებული`/`უარყოფილი`) and **action verbs** ("დადასტურება" a request). No screen uses `დადასტურებული` to mean a verified person. | identity: 322, 358, 378, 415–419, 996, 1143; status: 764, 806, 814 |
| **brand-collision fix** | ✅ No `გასვლა` (the product name) appears as an in-app label except the doc `<title>`/`<h1>`. Sign-out uses `ანგარიშიდან გასვლა` (line 1193/1203) — unambiguous in context. | 1193, 1199, 1203 |

**Bottom line:** terminology discipline is strong. Remaining issues are **low-severity polish** (abbreviations, one tab↔title label mismatch, punctuation drift) — no new jargon, no English leak in product strings, no broken concept-mapping.

---

## Severity counts

- **High:** 0
- **Medium:** 2
- **Low:** 5
- **Total:** 7 flags

---

## MEDIUM

### M1 · Tab label `ანგარიში` opens a page titled `პროფილი` (F10) — wayfinding mismatch
The 5th tab bar item reads **`ანგარიში`** ("Account") on every screen, but the page it opens is titled **`პროფილი`** ("Profile") — and the empty/anon wall (F4) is titled **`ჩემი`** while its body says "შედი **ანგარიშზე**". Three words orbit the same destination: *ანგარიში / პროფილი / ანგარიშზე*. The clarify method's "Navigation & Wayfinding" rule: pick one term and keep tab label = page title.
- 🇬🇪 tab: `ანგარიში` (lines 143, 158, 1160 …) → page title: `პროფილი` (lines 1147, 1169)
- **Flow/screen:** F1 tab bar (all) → F10 `#profile` / `#b-profile`
- **Fix:** rename the tab to **`პროფილი`** so tab and page title match (Profile is the more accurate label — it's the reputation/badges screen, not account settings; settings live behind the gear). Then the wall body still reads naturally ("შედი ანგარიშზე" = sign in to your account, a different sense, OK).

### M2 · `Share my plan` (English) sits beside a Georgian CTA stack with no Georgian gloss on the button itself
`Share my plan` is a **locked, kept-as-is** term (allowed by spec), and the day-of note does explain it in Georgian (line 823: "Share my plan სანდო კონტაქტს უგზავნის…"). But as a **primary button label** (lines 820, 1277) in an otherwise all-Georgian stack ("მისამართი / რუკა", "ჯგუფური ჩატის გახსნა"), the bare English reads as the only untranslated control a stressed user hits at the meeting point. This is the one spot where "established term kept" rubs against "მარტივი, ყველასთვის გასაგები."
- 🇬🇪/EN: button `Share my plan`; modal title `Share my plan` (lines 820, 1258, 1277)
- **Flow/screen:** F6 `#activity-joined`, F11 `#share-plan`, `#share-plan-sent`
- **Fix (flag for owner decision, do not auto-change — term is locked):** consider a Georgian-first button with the term as support, e.g. button **„გააზიარე გეგმა"** + caption keeps "Share my plan" / or keep English but ensure the explanatory note is always visible above the fold. Owner call required since the English term is deliberately preserved.

---

## LOW

### L1 · Abbreviations leak into product copy — voice guide says avoid them
The brand voice is "მარტივი"; clarify's translation section says avoid abbreviations. Three abbreviations appear in **user-facing** strings:
- `საზოგ. წესები` (lines 722, 728) vs full **`საზოგადოების წესები`** (562, 1192) — same link, two forms. → use the full form in both verify-fail buttons.
- `მაგ.:` (947) and `მაგ. ` (198) vs **`მაგალითად:`** (748, 944) — placeholder prefix drift. → standardize on `მაგალითად:` (or settle on the short `მაგ.` everywhere, but full is warmer).
- `ფიქს. ფასი არ აქვს` (lines 317, 356, 375) — `ფიქს.` = "ფიქსირებული". → **`ფიქსირებული ფასი არ აქვს · ჯგუფი აფასებს`** (fits the kv value width; abbreviation unnecessary).
- **Flow/screen:** F5 `#verify-fail`, F1 `#home-offline`, F7 `#create`, F2 activity pages.

### L2 · Empty-state headline punctuation drift
Of 20 `.big` headlines, **two** end with a full stop, the rest don't:
- `ჯერ არცერთ ჯგუფურ ჩატში არ ხარ.` (line 1060) — has period.
- All siblings ("ამ არეალში ჯერ აქტივობა არ არის", "მდებარეობა გამორთულია", "ეს ღონისძიება გაუქმებულია" …) — no period.
- **Fix:** drop the terminal period on 1060 for consistency (headlines stay period-less; the explanatory `.muted` line below carries sentences).
- **Flow/screen:** F8 `#chats-empty`.

### L3 · `მოგვიანებით` ("Later") survives as a dismiss affordance on the rate modal, after Case 6 removed it elsewhere
Case 6 converted `მოგვიანებით` → `დახურვა` on success screens (signup-success 578, published). But the **rate modal** still offers a secondary `მოგვიანებით` link (line 865) to skip rating. That's arguably correct here (rating is genuinely deferrable, unlike a success ack) — but it's the lone survivor and reads inconsistently against the new pattern. (Line 525 `მოგვიანებით` is inside a sentence — fine; line 1294 is "მოგვიანებით პარამეტრებიდან" — fine.)
- 🇬🇪 `მოგვიანებით` (line 865)
- **Flow/screen:** F6 `#rate`
- **Fix (flag, low confidence):** keep if deferral is intended, but confirm the label matches the deferral pattern — e.g. **„მოგვიანებით შევაფასებ"** is clearer about *what* is deferred than bare „მოგვიანებით". Owner call.

### L4 · rate-host switch — the on/off micro-labels read as a state report, not a toggle action
On `#rate-host` each member row shows a `.swt` switch with a tiny label **`მოვიდა`** (on) / **`არ მოვიდა`** (off) above it (lines 930–932), plus an `aria-label="მოვიდა/არ მოვიდა"`. The helper text (929) is excellent ("ყველა ნაგულისხმევად „მოვიდა"-დ ითვლება — გადართე მხოლოდ ის, ვინც არ მოვიდა"). Minor: the per-row label duplicates the switch state (the switch position already says it), and for the "off" row the body also says "არ მოვიდა — შეფასება გამოირთო", so "არ მოვიდა" appears **twice** in one row. Slight redundancy (clarify: "say it once").
- 🇬🇪 row: micro-label `არ მოვიდა` + body `არ მოვიდა — შეფასება გამოირთო` (line 931)
- **Flow/screen:** F7 `#rate-host`
- **Fix:** drop the standalone micro-label `მოვიდა`/`არ მოვიდა` (the switch + helper carry it); keep only the consequence line on the off-state ("არ მოვიდა — შეფასება გამოირთო"). Net clearer, less stutter.

### L5 · `SMS კოდი` vs `კოდი` — minor label drift in verification
The phone step mixes **`SMS კოდი`** (field label, lines 613, 628) with bare **`კოდი`** ("4-ნიშნა კოდს", "კოდი არ ემთხვევა", line 599/630) and the button `კოდის გაგზავნა` (601). All clear and `SMS` is an established term, but the field is labelled `SMS კოდი` while the resend/error text drops `SMS`. Harmless, but for one-term discipline either label the field just **`კოდი`** (the "გაიგზავნა SMS-ით" context is already stated above it at line 599/612) or keep `SMS` consistently. Lowest priority.
- **Flow/screen:** F5 `#v1-sms`, `#v1-error`

---

## Things checked and found CORRECT (no flag) — for the owner's confidence

- **`ხარჯი` (group) vs `ფასი` (open event)** is an *intentional, meaningful* split per locked decision #10 (group = shared estimate "ჯგუფი აფასებს"; open event = informational price "უფასო"/source price). **Not** a terminology bug — keep it. (lines 317/356/375 vs 216/339)
- **Gender chips `ქალი / კაცი / სხვა`** (line 558) — `სხვა` is the correct inclusive Georgian; helper text removed per Case 1; matches `women-only` filter wording "მხოლოდ ქალებისთვის".
- **`ვინ მიდის` / `N მიდის` / `N დაინტერესებულია`** — consistent: groups use "მიდის" (going), open events use "დაინტერესებულია" (interested). Maps to the ecard distinction in DESIGN.md. Correct.
- **`გამოუცხადებლობა`** (no-show) — one term, 8×, consistent across profile/manage/rate/report.
- **`ვაორგანიზებ` (tab) / `დავაორგანიზე` (past, profile) / `დააორგანიზა` (3rd person, member)** — different grammatical persons, all correct; not competing terms.
- **Error messages** follow the clarify formula (what + reassure + fix): "კოდი არ ემთხვევა. გადაამოწმე და სცადე ხელახლა." (630), "აღწერა სავალდებულოა — დაამატე მოკლე აღწერა გამოქვეყნებამდე." (966). No user-blaming. Good.
- **Rejection copy** is neutral + non-dead-end per persona spec: "ამ აქტივობაზე ვერ მოხვდი … ეს შენზე არ არის." (791) — on-voice.
- **Destructive confirms** name the action and consequence (block 1294, sign-out 1206, SOS 1229) — matches clarify's confirmation-dialog rule; buttons are specific ("დაბლოკვა"/"გასვლა", not "დიახ").
- **No Georgian uppercase** anywhere; no `text-transform:uppercase` on Georgian text. ✓
