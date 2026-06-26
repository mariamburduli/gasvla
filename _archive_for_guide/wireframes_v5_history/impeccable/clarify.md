# Impeccable · CLARIFY — UX-copy audit (Georgian microcopy)

> **Method:** `clarify` (UX copy), run in isolation (BLIND — no Figma review files read).
> **Artifact:** `05_Wireframes/Wireframes_All_Screens_v2.html` (52 screens, states A/B/C/D). Secondary `07_UI_Kit/UI_Kit.html` is a design-inventory doc (meta-annotations, not product UI) → not a copy target.
> **Voice tested against (PRODUCT.md):** სანდო · მოწვევითი (warm) · მარტივი — encouraging, never commanding; neutral in failure (no dead-ends); established English terms kept (Trust & Safety, Solo, SOS, badge, Share my plan, MVP).
> **Scope reviewed:** ~150 distinct Georgian strings (buttons/CTAs, labels, empty states, error messages, headings, helper text, banners, notifications, tab-bar, status badges).
> **Mode:** FLAG-ONLY. Rewrites are proposed, not applied.

**Severity counts:** P0 = 3 · P1 = 7 · P2 = 8 · P3 = 6

**Top-line verdict:** The copy is, overall, strong for a wireframe — plain, warm, mostly consistent, and the error/empty states already give forward direction (the "no dead-end" principle is largely honored). The real problems are (1) a brand-name collision in the empty state that reads as a literal instruction, (2) one mixed Georgian/English button that breaks the "established-terms-only" rule, and (3) terminology drift between three different words for the same join concept and two different words for the same person/profile concept. Fixing those three removes most of the friction.

---

## P0 — Confusing / blocking

### P0-1 · "მოგესალმები „გასვლაში"!" reads as a literal instruction, not a greeting
- **Screen:** `B · შეტყობინებები — არავერიფიცირებული` (`#b-notifications`)
- **Element:** first notification title
- 🇬🇪 Original: **„მოგესალმები „გასვლაში"!"**
- **Issue:** The app is named **გასვლა** ("going out / an outing"). Inside a notification the locative **„გასვლაში"** is read first as the everyday phrase *"welcome to going out / to the outing"* — i.e. a literal activity, not the product. The nested quotation marks are the only thing disambiguating "the app called გასვლა," and at notification size they are easy to miss. This is the exact brand-name collision the CHANGELOG already flagged for "ანგარიშიდან გასვლა" (logout) — but here it's unresolved. A first-run welcome that the user can misread as "welcome to your outing" is a confusing first impression.
- **Why it matters:** First notification a new user ever sees; sets the product's voice. Ambiguity here erodes trust before discovery even starts.
- ✅ Rewrite: **„კეთილი იყოს შენი მობრძანება!"** (warm, unambiguous, no name collision) — or, if the brand name must appear, **„მოგესალმებათ აპლიკაცია გასვლა"** is still clumsy; prefer dropping the locative. Recommended: **„მოგესალმებით! კარგად მოხვედი."** paired with the existing body „დაიწყე აღმოჩენით".
- _Note: same risk lives wherever the bare app name takes a case ending. Establish a rule: when the product name needs a postposition/case, wrap it or precede it with „აპლიკაცია" so it never reads as the common noun._

### P0-2 · "გააგრძელე Google-ით" / "გააგრძელე Apple-ით" — verb + brand is fine, but "Report / დაბლოკვა" mixes English and Georgian for the *same* control pair
- **Screens:** `A · წევრის პროფილი` (`#member`), `C · წევრის პროფილი` (`#c-member`), `Report / დაბლოკვა` modal (`#report`), `პროფილი — ვერიფიცირებული` → and the `Report / დაბლოკვა` confirm flows.
- **Element:** action button / row labels, modal title
- 🇬🇪 Original: **„Report / დაბლოკვა"** (button), **„Report"** (row), **„Report ანონიმურია…"** (helper)
- **Issue:** "Report" is **not** on the locked list of preserved English terms (that list is: Trust & Safety, Solo, SOS, badge, Share my plan, MVP). Georgian has a perfectly plain, everyone-understandable word — **„დაარეპორტე / გასაჩივრება / დაუშვებლის შეტყობინება"**. Worse, the control pairs an English verb ("Report") with a Georgian verb ("დაბლოკვა") in one button — inconsistent register inside a single tappable element, on a safety-critical action where clarity matters most. A non-English-reading user (a core persona — "ქართველი ან უცხოელი") may not know what "Report" does, yet this is the primary abuse-handling affordance.
- **Why it matters:** Trust & Safety is the product's headline differentiator. Its most-used control must be instantly legible to a Georgian-default user. Leaking English here also silently expands the "preserved terms" list, which weakens the locked language rule.
- ✅ Rewrite: standardize on **„გასაჩივრება"** (report/complain) everywhere it now says "Report":
  - Button: **„გასაჩივრება / დაბლოკვა"**
  - Row: **„გასაჩივრება"**
  - Helper: **„გასაჩივრება ანონიმურია · დაბლოკვის შემდეგ ეს ადამიანი ვეღარ დაგინახავს."**
  - _(Alternative if "გასაჩივრება" feels too formal/legal: „დარღვევის შეტყობინება". Pick ONE and use it in all four places.)_

### P0-3 · Three different words for the single "join a group" concept
- **Screens (the same user action, worded 3 ways):**
  - `A/C · აქტივობის დეტალები` CTA: 🇬🇪 **„გაწევრიანების მოთხოვნა"** (`#a-activity`, `#c-activity`)
  - `C · შემოერთება — წერილი` modal title: 🇬🇪 **„შემოერთება"** (`#cover`)
  - `B · ჯგუფური აქტივობა` note: 🇬🇪 **„ჯგუფში შემოსაერთებლად…"** / `#b-activity-group` sticky helper „ჯგუფში შემოსაერთებლად საჭიროა"
  - tab-bar / state intros: 🇬🇪 **„შემოერთება"**, **„გაწევრიანება"**, **„შეუერთდე"**, **„გასაწევრიანებლად"** appear interchangeably across captions and the login sheet title „შედი სისტემაში, რომ შეუერთდე".
- **Issue:** The product uses at least **three lexical roots** for one concept: **გაწევრიან-** (membership), **შემოერთ-/შეუერთ-** (join/connect), and the noun **მოთხოვნა** (request) is sometimes attached, sometimes not. A user sees „გაწევრიანების მოთხოვნა" on the activity page, taps it, and lands on a sheet titled „შემოერთება" — the words don't match, so the user can't be sure it's the same action. The clarify methodology is explicit: *pick one term and stick with it.*
- **Why it matters:** This is the core conversion action of the social layer (Tekla's whole journey). Terminology drift on the primary funnel step creates exactly the hesitation the product is trying to remove.
- ✅ Rewrite — pick ONE root. Recommended **შემოერთება** (warmer, less bureaucratic than „გაწევრიანება"):
  - Activity CTA: **„შემოერთების მოთხოვნა"**
  - Modal title: **„შემოერთება"** (already matches)
  - Sheet send button: keep **„მოთხოვნის გაგზავნა"**
  - Gating note: **„ჯგუფში შემოსაერთებლად ჯერ ვერიფიკაცია გაიარე."**
  - Login sheet title: **„შედი, რომ შემოუერთდე"**
  - _Then sweep every caption/notification: „გასაწევრიანებლად" → „შემოსაერთებლად"._

---

## P1 — Strong friction / inconsistency

### P1-1 · "წევრი" vs "პროფილი" — the other-person view is labeled two ways
- **Screens:** member modal title 🇬🇪 **„წევრი"** (`#member`, `#c-member`) but every caption and the design calls it „წევრის **პროფილი**". Meanwhile the user's own screen is titled **„პროფილი"** (`#b-profile`, `#profile`).
- **Issue:** Same object (a person's trust card) is „წევრი" in the UI but „პროფილი" in intent; the user's own is „პროფილი". A user can't tell whether „წევრი" and „პროფილი" are the same kind of screen.
- ✅ Rewrite: title the other-person modal **„წევრის პროფილი"** (matches mental model + captions); keep own screen **„პროფილი"**. One concept, one word — „პროფილი" everywhere, qualified by whose.

### P1-2 · "დადასტურებული" carries two unrelated meanings
- **Screens:** verification badge in attendee list 🇬🇪 **„დადასტურებული"** / „✓ დადასტურებული" (person is *verified*), AND request status badge 🇬🇪 **„დადასტურებული"** (request was *approved*) on `#c-myact` and the status screen „მოთხოვნა დადასტურებულია ✓".
- **Issue:** The same word means **"verified identity"** (a Trust & Safety property of a person) and **"approved request"** (a state of a join request). On „ჩემი აქტივობები" a card reading „დადასტურებული" is ambiguous: is the *person* verified or is *my request* approved? These are different axes.
- ✅ Rewrite: split the vocabulary.
  - Identity → **„ვერიფიცირებული"** (the product already uses this root in profiles/captions: „ვერიფიცირებული · 0 გამოუცხადებლობა" on `#manage`). Use it consistently in the attendee list too: „✓ ვერიფიცირებული".
  - Request approval → keep **„დადასტურებული"** / „დადასტურდა".
  - _This also fixes an internal inconsistency: `#manage` already says „ვერიფიცირებული" for the same people the attendee list calls „დადასტურებული"._

### P1-3 · Login sheet title shifts between "შედი სისტემაში…" and "შედი სისტემაში" and "შემოერთება"
- **Screens:** `#login` title 🇬🇪 **„შედი სისტემაში, რომ შეუერთდე"**; `#login-error` title **„შედი სისტემაში"**; signup link/CTA „შესვლა".
- **Issue:** „სისტემაში შესვლა" is mild jargon (system-speak), slightly at odds with the "warm, everyone-understandable" voice; and the title changes between the normal and error variants of the *same* sheet.
- ✅ Rewrite: drop „სისტემაში". Use the plain CTA word the app already uses elsewhere — **„შესვლა"**. Title both variants **„შესვლა"** (or, to keep the context cue, **„შესვლა, რომ შემოუერთდე"**). Body action button stays „შესვლა". Consistency: same sheet = same title.

### P1-4 · "გაიარე ვერიფიკაცია" vs "ვერიფიკაცია" vs "გაიარო ვერიფიკაცია" — verb forms drift
- **Screens:** `#b-profile`, `#b-create-gate`, `#b-activity-group`, `#signup-success`, `#b-notifications` all push verification but with shifting phrasing: „გაიარე ვერიფიკაცია" (imperative), „ვერიფიკაცია უნდა გაიარო", „ჯერ ვერიფიკაცია", „საჭიროა ვერიფიკაცია".
- **Issue:** Minor but additive — the primary onboarding nudge should read identically everywhere so it's recognizable as one consistent step. Mixed imperative/subjunctive/noun-only forms make it feel like several different requirements.
- ✅ Rewrite: standardize the CTA as **„გაიარე ვერიფიკაცია"** (imperative, warm) and the explanatory line as **„ჯგუფში შესაერთებლად ჯერ ვერიფიკაცია გჭირდება."** Use that pair verbatim on all gating surfaces.

### P1-5 · "დაინტერესება" button + "9 დაინტერესებულია" — the open-event CTA is a vague abstract noun
- **Screen:** `B · ღია ღონისძიება` (`#b-activity-open`)
- **Element:** primary button 🇬🇪 **„დაინტერესება"**, helper „9 დაინტერესებულია · სტატუსი არასავალდებულოა"
- **Issue:** „დაინტერესება" ("expressing interest") is abstract and weakly actionable — it doesn't tell the user what tapping does. For Sandro (Solo), the whole point is a low-commitment "I might go" signal; the label should say that in plain terms. "Verb + object / clear intent" beats an abstract nominalization.
- ✅ Rewrite: **„მაინტერესებს"** (first-person, warm, concrete — "I'm interested") or **„მინდა მივიდე"** ("I want to go"). Helper: „9 ადამიანი დაინტერესდა · სტატუსი არასავალდებულოა". Keep it gentle (matches the "notifications only with consent" design impact for Sandro).

### P1-6 · "ვუერთდები" / "ვაორგანიზებ" tab labels vs "შევუერთდი" / "დავაორგანიზე" segmented — tense flip is jarring
- **Screens:** `#c-myact` tabs 🇬🇪 **„ვუერთდები" / „ვაორგანიზებ"** (present); `#profile` segmented **„შევუერთდი" / „დავაორგანიზე"** (past).
- **Issue:** Two different verb tenses for the same two roles, on two screens the user toggles between. Not wrong per screen, but the inconsistency is noticeable and slightly disorienting.
- ✅ Rewrite: this one is arguably *intentional* (current activities = present; profile history = past) — acceptable if deliberate. If keeping, fine; if unifying, prefer role nouns: **„მონაწილე" / „ორგანიზატორი"** on both, which sidesteps tense entirely and matches the badge vocabulary („ორგანიზატორი").

### P1-7 · "ხარჯი: ჯგუფი ერთად აფასებს" — correct intent, but cramped and easy to misread as a price
- **Screens:** `#a-activity`, `#b-activity-group`, `#c-activity` meta line: 🇬🇪 **„ხარჯი: ჯგუფი ერთად აფასებს"**
- **Issue:** Sits in a dense meta row („ხვალ · 10:00 · 3 საათი · ხარჯი: ჯგუფი ერთად აფასებს"). „ხარჯი:" (cost:) primes the reader to expect a number; „ჯგუფი ერთად აფასებს" then has to undo that. Per locked decision #10 the app is explicitly *not* a payment system and price is informational — the copy should make "no fixed price" the first thing read, not "cost:".
- ✅ Rewrite: **„ფიქსირებული ფასი არ აქვს · ხარჯს ჯგუფი ერთად აფასებს"** (if room), or compact: **„ხარჯი — ჯგუფთან შესათანხმებელი"**. Leads with the absence of a set price.

---

## P2 — Clarity / tone polish

### P2-1 · "მოძებნე ამ არეალში" (map) vs "მოძებნე აქტივობა" (search) — search verb is fine but "არეალში" is slightly formal
- **Screen:** map (`#map`) pill 🇬🇪 **„მოძებნე ამ არეალში"**
- **Issue:** „არეალი" is a touch technical/loan-word. Plain Georgian: „ტერიტორია" / „აქ".
- ✅ Rewrite: **„მოძებნე ამ მონაკვეთში"** or simplest **„მოძებნე აქ"**.

### P2-2 · "შენ ვერ მოხვდი ამ აქტივობაზე" (rejected) — slightly blunt; tone could be warmer
- **Screen:** `C · სტატუსი — უარყოფილი` (`#rejected`)
- **Element:** statebox heading 🇬🇪 **„შენ ვერ მოხვდი ამ აქტივობაზე"**
- **Issue:** The design intent (locked #5 / persona Tekla) is a *neutral* rejection that immediately pivots to alternatives. „ვერ მოხვდი" is neutral-to-slightly-negative and centers the failure. The methodology says don't dwell on the negative; lead toward the next step. (The screen *does* offer alternatives — good — but the headline could carry less sting.)
- ✅ Rewrite: **„ამჯერად ვერ მოხვდი — სამაგიეროდ, აი მსგავსი აქტივობები"** or split: heading **„ეს ჯგუფი შეივსო"** (if true) / **„ამჯერ არ გამოვიდა"** + body „სცადე ერთ-ერთი ალტერნატივა ქვემოთ" (already present). Reframe from "you failed" to "here's the next thing."

### P2-3 · "მაგალითად: გამარჯობა! მინდა შემოგიერთდე…" placeholder is also the only guidance
- **Screen:** `C · შემოერთება — წერილი` (`#cover`)
- **Element:** textarea placeholder 🇬🇪 **„მაგალითად: გამარჯობა! მინდა შემოგიერთდე…"**
- **Issue:** Placeholder-as-instruction disappears on focus (clarify anti-pattern). The label „მოკლე წერილი ორგანიზატორს" is present (good), but there's no persistent hint about what to include or that it's optional.
- ✅ Rewrite: keep the example as placeholder, but make optionality explicit in the label: **„მოკლე წერილი ორგანიზატორს (არასავალდებულო)"**. Helper „ორგანიზატორი ნახავს შენს პროფილს და შენს წერილს." already does good work — keep it.

### P2-4 · "გააგრძელე Google-ით / Apple-ით" vs "შესვლა" — sign-in verbs split
- **Screen:** `#login`
- **Issue:** Email path button = „შესვლა"; social = „გააგრძელე …-ით". Two verbs for entering. Common pattern, defensible, but „გააგრძელე" (continue) implies an in-progress flow rather than sign-in.
- ✅ Rewrite (optional): unify on entry verb — **„შესვლა Google-ით" / „შესვლა Apple-ით"**, or accept the convention. Low stakes; flagging for consistency only.

### P2-5 · "დაწერე შეტყობინება" (chat composer) vs "დაწერე…" (rate) vs "დაწერე აღწერა…" — fine, but verify these are placeholders not labels
- **Screens:** `#chat` composer „დაწერე შეტყობინება"; `#rate` „დაწერე… (ეს გამოჩნდება მის პროფილზე)"; `#create-error` „დაწერე აღწერა…"
- **Issue:** Consistent verb („დაწერე") — good. Just ensure the chat composer string is placeholder text, not a label, so it clears on typing. The rate field's parenthetical „(ეს გამოჩნდება მის პროფილზე)" is excellent — that consequence-warning should be a *persistent helper*, not vanish as placeholder.
- ✅ Rewrite: move „ეს გამოჩნდება მის პროფილზე" out of the placeholder into a persistent helper line under the field.

### P2-6 · "ნახე ყველა შეფასება →" vs "ნახე ყველა →" vs "ნახე ალტერნატივები" — "ნახე" links vary in object
- **Screens:** multiple — „ნახე ყველა →" (attendees), „ნახე ყველა შეფასება →" (reviews), „ნახე ალტერნატივები" (notifications), „მეტის ნახვა" (description).
- **Issue:** Mostly good (the object varies because the destination varies — correct per i18n guidance). One mismatch: description uses the *noun* form „მეტის ნახვა" while everything else uses the *imperative* „ნახე …". Minor register split.
- ✅ Rewrite: make the description link imperative too — **„ნახე მეტი"** — to match the „ნახე …" family. (Standalone link meaning is fine in all cases — good for accessibility.)

### P2-7 · "Share my plan" helper appears twice with slightly different wording
- **Screens:** `#activity-joined` note 🇬🇪 „Share my plan სანდო კონტაქტს უგზავნის ინფორმაციას, თუ სად ხარ, ვისთან ერთად და როდის." vs UI Kit „Share my plan სანდო კონტაქტს უგზავნის: სად, ვისთან, როდის ხარ."
- **Issue:** Two phrasings of the same explanation. (The UI Kit one is a doc annotation, so lower priority — but if any user-facing surface repeats this, align them.) "Share my plan" itself correctly kept in English per locked terms — good.
- ✅ Rewrite: pick the wireframe version (fuller, clearer): **„Share my plan სანდო კონტაქტს უგზავნის, თუ სად ხარ, ვისთან ერთად და როდის."**

### P2-8 · "გამოუცხადებლობა" (no-show) — accurate but heavy; appears in user-facing badges
- **Screens:** `#member`, `#manage`, `#profile`, `#rate` — „0 გამოუცხადებლობა", „2 გამოუცხადებლობა (!)"
- **Issue:** „გამოუცხადებლობა" is a long, formal-register noun for "didn't show up." It's *accurate* and the glossary blesses "no-show"; but at badge size and in a warm consumer app it reads bureaucratic. The CHANGELOG deliberately expanded it to full form — so this is a known trade-off, not an oversight.
- ✅ Rewrite (optional / tone only): in dense badges consider the plainer **„არ მოსვლა"** count, e.g. „0-ჯერ არ მოსულა" — though this is wordier. Given the locked "full words" decision, **acceptable as-is**; flagging only as a tone observation. The `#rate` action „არ მოვიდა" already uses the plain form — good; keep the plain form for *actions* and the noun for *stats* if you want the distinction.

---

## P3 — Nits / final polish

- **P3-1 · `#a-wall` heading length.** 🇬🇪 „შენი აქტივობების სანახავად გაიარე ავტორიზაცია" — „ავტორიზაცია" is system-speak; the app elsewhere says „შესვლა". → **„შენი აქტივობების სანახავად ჯერ შედი"** (matches „შესვლა" vocabulary; shorter).
- **P3-2 · `#signup` consent line.** 🇬🇪 „რეგისტრაციით შენ ეთანხმები საზოგადოების წესებს." — good, but „საზოგადოების წესები" should be a tappable link (it's plain text here). Ensure the same label „საზოგადოების წესები" matches the settings row of the same name (it does — good consistency). No copy change; flag the missing link affordance.
- **P3-3 · `#confirmed` vs `#c-myact` status wording.** „მოთხოვნა დადასტურებულია ✓" (status screen) vs badge „დადასტურებული" — consistent root, good. Just ensure the day-of screen „✓ შენ მიდიხარ" and the confirmed screen „მოთხოვნა დადასტურებულია ✓" don't feel like two confirmations of the same thing to the user; consider the day-of as the canonical "you're going" and the status screen as the transient toast.
- **P3-4 · `#cancelled` two titles.** Top bar „ღონისძიება გაუქმდა" + statebox „ეს ღონისძიება გაუქმებულია" — mild redundancy (header restates the intro, a clarify anti-pattern). → make the statebox carry the *new* info only: heading „ღია მიკროფონის საღამო გაუქმდა" / body „ორგანიზატორმა გააუქმა — აი მსგავსი აქტივობები ქვემოთ."
- **P3-5 · `#v2` / `#v2-error` "ცოცხალი" terminology.** „ცოცხალი სელფი", „ცოცხალი შემოწმება", „ვერ დავადასტურეთ რომ ცოცხალი ხარ" — consistent and plain (good). „ცოცხალი შემოწმება" as the live-tag is clear. Keep. Minor: „გადაიღე ცოცხალი სელფი" — „სელფი" is a loanword but widely understood; acceptable.
- **P3-6 · Empty states are well done — note as a positive.** „ჯერ არცერთი მოთხოვნა არ გაგიგზავნია." + „დაათვალიერე აღმოჩენა…", „ჯერ არცერთ ჯგუფურ ჩატში არ ხარ." + „…ჩატი აქ გამოჩნდება.", „ვერაფერი მოიძებნა …-ზე" + „სცადე სხვა საძიებო სიტყვა…" all acknowledge → explain → give a next action. This matches the methodology's empty-state formula. No change needed; documenting as the standard to hold the rest of the copy to.

---

## Cross-cutting summary (the terminology glossary to enforce)

| Concept | Currently (inconsistent) | Pick ONE |
|---|---|---|
| Join a group | გაწევრიანება / შემოერთება / შეუერთება / გასაწევრიანებლად | **შემოერთება** (root) |
| Verified identity | დადასტურებული / ვერიფიცირებული | **ვერიფიცირებული** |
| Approved request | დადასტურებული | **დადასტურებული** (keep, distinct from above) |
| Report abuse | Report / (no Georgian) | **გასაჩივრება** |
| Person's trust card | წევრი / პროფილი | **წევრის პროფილი** |
| Sign in | შესვლა / ავტორიზაცია / შედი სისტემაში | **შესვლა** |
| Express interest (open event) | დაინტერესება | **მაინტერესებს / მინდა მივიდე** |

**Kept-English check (locked rule):** ✅ correctly preserved — SOS, GEO/ENG/RUS, ID, SMS, Google, Apple, Crossroads (proper noun), Share my plan, Solo (in helper). ❌ leaked — **Report** (not on the list; → Georgianize). No `text-transform:uppercase` on Georgian observed in the markup — good (uppercasing only on the all-Latin `.pg`/`.md` legend chips, which is safe).

**Dead-end check (locked #3 "ჩიხი არ არსებობს"):** ✅ honored — rejected, cancelled, and empty-search states all end with alternatives or a clear next action. No dead-ends found. This is the strongest part of the copy.
