# Figma Review & Refactor Plan — „გასვლა" Wireframes

> ⚠️ **HISTORICAL (2026-06-19).** This refactor plan targets the **v5 — 52-screen, state-based** Figma file (`YD52gh0Ej1Vv3HZGwcbMZH`). The current canonical wireframe is **v7 (~68 screens, flow-based F1–F11)**: `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html`; many of the lead's directives (C1–C28) were folded into v7 (see `08_Final_…/phase1_review/critique_cases.md`). "Read this first" below is superseded by the v7 sources for new work.

> **Canonical handoff doc (for v5).** It supersedes the quick pass in `Figma_Lead_Review_Audit.md` (v1) by adding *exact element-level* pin mapping and the owner's refactor directives.
> **STATUS: documentation only. No design changes have been applied.** This is the spec + backlog to execute later.
> Date: 2026-06-18 · Figma file: `YD52gh0Ej1Vv3HZGwcbMZH` (Gasvla — Wireframes).

---

## 0. Start here (next session)
1. Read §2 (owner's locked refactor directives) and §5 (themes).
2. Work from §6 (refactor backlog) — it's ordered: UI Kit rules → wireframe state/screen gaps → filter+search refactor → modal/segmented conversions → cleanups.
3. §4 is the full comment ledger (28 comments, each mapped to the exact UI element). §3 is the 52-screen inventory with refactor flags. §7 has the 4 questions still open for the lead. §8 has raw pin data for reproducibility.

---

## 1. Provenance & method
- **Comments:** 28 total, **all from lead designer Mikheil gogiberidze, all open/unresolved, all dated 2026-06-18.** Re-fetched **live** from the Figma REST API (`GET /v1/files/:key/comments`) — HTTP 200, 28 returned.
- **Element mapping:** each comment carries `client_meta.node_id` + `node_offset` (pixel position within that node). Mapped to the exact element by parsing `get_metadata` XML into an absolute-coordinate node tree and finding the nearest named element to the pin. Confidence = **`inside`** (pin sits on the element) or **`Npx away`** (pinned in a gutter/near the element — lower confidence; noted per row).
- **Translation:** Georgian→English via **gemini CLI** model `gemini-2.5-flash` (the default `gemini-3-flash-preview` was capacity-exhausted / HTTP 429). **Re-verified 2026-06-18** by an independent self-translation pass (no gemini): **27/28 faithful**, **C28 corrected** (no-show misread), with minor notes on C1 and C13. See `Figma_Comments_Verification.md`.
- **Tooling caveat:** the Figma Dev Mode MCP has **no comments capability** and the Plugin API can't read comments — only the REST API can. A Personal Access Token was used for the read; **it should be revoked** now.

---

## 2. Locked refactor directives (owner — 2026-06-18)
These are decisions to apply **later** (not in this pass):
1. **All modals → full-page modals.** (13 modals in the file — see §3 / §6-B.)
2. **Some modals → full pages** (not modal at all) — decide per modal; result/confirmation screens especially.
3. **Segmented controls → chips** — everywhere (5 instances — see §6-C). Aligns with the lead's repeated note (#5/#11/#24).
4. **Filter + Search flow → full UX refactor** — correct states, correct controls, correct hierarchy (see §6-D).
5. **(lead-derived, adopted):** complete the missing multi-states & result screens; richer Home feed IA; empty states must have action CTAs; correct icon semantics; one primary button per screen.

> Compatibility: none of this conflicts with the product's locked decisions in `CLAUDE.md §5` (registration-free discovery, Trust & Safety, hybrid feed, no-payment price model, GEO-default language). It is all UI-execution refactoring.

---

## 3. Screen inventory (52) with refactor flags
Type from the Figma layer name. Flags: **[→full-page]** modal to convert · **[chips]** has a Segmented control to replace · **[F/S refactor]** part of filter/search refactor · **[confirm — review]** compact dialog, may stay.

| # | Screen | Type | Refactor flag |
|---|---|---|---|
| 1 | შესვლის კედელი — Login wall | PAGE | — |
| 2 | ვინ მიდის — Attendees | PAGE | density (#9) |
| 3 | შესვლა — Login | MODAL | [→full-page] |
| 4 | რეგისტრაცია — Signup | MODAL | [→full-page] [chips] |
| 5 | რეგისტრაცია წარმატდა — Signup success | MODAL | [→full page] (result) |
| 6 | წევრი — Member | MODAL | [→full-page] |
| 7 | აღმოჩენა — Home | PAGE | feed IA (#1,#2) |
| 8 | აქტივობა — Activity | PAGE | meta structure (#8) |
| 9 | ძიება — Search | PAGE | [F/S refactor] |
| 10 | ფილტრები — Filters | MODAL | [→full-page] [chips] [F/S refactor] |
| 11 | რუკა — Map | PAGE | back nav (#3,#4) |
| 12 | აღმოჩენა — Home (ავტ.) | PAGE | feed IA |
| 13 | ჯგუფური აქტივობა — Group activity (gated) | PAGE | — |
| 14 | ღია ღონისძიება — Open event | PAGE | — |
| 15 | ვერიფიკაცია 1 — Verify (phone) | PAGE | states (#12,#13) |
| 16 | ვერიფიკაცია 2 — Verify (selfie) | PAGE | (#15) |
| 17 | ვერიფიკაცია 3 — Verify (ID) | PAGE | front/back steps + result page (#16,#17) |
| 18 | ჩემი აქტივობები — My activities (B) | PAGE | empty-state CTA (#18) |
| 19 | აქტივობის შექმნა — Create (gate) | PAGE | gate rework (#19,#20) |
| 20 | შეტყობინებები — Notifications (B) | PAGE | — |
| 21 | ჩატები — Chats (empty) | PAGE | empty-state CTA |
| 22 | პროფილი — Profile (B) | PAGE | settings icon (#21) |
| 23 | პარამეტრები — Settings | PAGE | — |
| 24 | მოთხოვნის სტატუსი — Waiting | PAGE | — |
| 25 | მოთხოვნის სტატუსი — Rejected | PAGE | reason? (#22) |
| 26 | მოთხოვნის სტატუსი — Confirmed | PAGE | — |
| 27 | აქტივობა — Day-of | PAGE | Note clarity (#23) |
| 28 | ღონისძიება გაუქმდა — Cancelled | PAGE | — |
| 29 | ჩემი აქტივობები — Joining | PAGE | — |
| 30 | ჩემი აქტივობები — Host | PAGE | — |
| 31 | შეტყობინებები — Full | PAGE | — |
| 32 | ჩატები — List | PAGE | — |
| 33 | პროფილი — Verified | PAGE | [chips] |
| 34 | შემოერთება — Cover letter | MODAL | [→full-page] |
| 35 | წევრის პროფილი — C | MODAL | [→full-page] |
| 36 | გამოქვეყნდა — Published | MODAL | [→full-page] (#25) |
| 37 | შეფასება — Rate | MODAL | [→full-page] (#28) |
| 38 | Report | MODAL | [→full-page] |
| 39 | ჯგუფური აქტივობა — Verified | PAGE | — |
| 40 | ახალი აქტივობა — Create | PAGE | [chips] (#24) |
| 41 | მოთხოვნების მართვა — Manage | PAGE | accept/decline icons (#26) |
| 42 | ჯგუფური ჩატი — Chat | PAGE | own-message state (#27) |
| 43 | SOS — Confirm | MODAL | [confirm — review] |
| 44 | დაბლოკვა — Block Confirm | MODAL | [confirm — review] |
| 45 | შესვლა — Login Error | MODAL | [confirm — review] |
| 46 | ძიება — No results | PAGE | [F/S refactor] |
| 47 | ვერიფიკაცია 1 — Error | PAGE | — |
| 48 | ვერიფიკაცია 2 — Error | PAGE | — |
| 49 | ვერიფიკაცია 2 — Processing | PAGE | — |
| 50 | ახალი აქტივობა — Error | PAGE | — |
| 51 | მოთხოვნების მართვა — After | PAGE | — |
| 52 | აღმოჩენა — Filtered | PAGE | [F/S refactor] |

**Totals:** 39 PAGE · 13 MODAL · 5 Segmented controls (on Signup, Filters ×2, Profile Verified, Create).

---

## 4. Comment ledger (28) — mapped to the exact element

Priority: 🔴 act before hi-fi · 🟡 fold into hi-fi · 🟢 auto-resolves at fidelity · ❓ clarify with lead.

### Home — `PAGE · აღმოჩენა — Home`
**C1 · element: `Event Card` (inside) · 🔴**
- 🇬🇪 „აღმოაჩინე" მთავარი გვერდის ჩამნაცვლებელია — ხომ არ უნდა დაყო სექციებად, ჰორიზონტალურ სქროლებში? კატეგორიები ზევით გაქვს, მაგრამ სექციებადაც დააჯგუფე: „ამ კვირაში" / „პოპულარული" / „დარჩენილია ცოტა ადგილი" + „View all". ერთ viewport-ში ბევრი ინფო. UI-ში მაქს. 2 აქტივობა მთავარ გვერდზე.
- 🇬🇧 "Discover" stands in for the home page — shouldn't you split it into sections, in horizontal scrolls *as you had before*? You have categories on top, but *also group by category* into sections: "This week" / "Popular" / "Few spots left" + "View all". User sees a lot in one viewport. In the UI, max ~2 full activities on the main page. *(re-verification 2026-06-18: restored the dropped "as you had before" and "group by category"; "Few spots left" matches the literal Georgian.)*
- 🔎 Feed IA: add curated horizontal rails + "View all"; cap full vertical cards. Reinforces the earlier audit note that the two hybrid-feed blocks aren't labeled.
- 🏷 IA / feed.

**C2 · element: `Filter Button` 30×30 (inside) · 🟡** *(priority corrected on re-verification 2026-06-18: 🟢→🟡 — a wrong icon is a deliberate hi-fi fix, not auto-resolving at fidelity)*
- 🇬🇪 ფილტრაციის აიქონი არ აღიქმება.
- 🇬🇧 The filter icon isn't read as a filter.
- 🔎 The 3-line glyph reads as a menu. Use a clear filter icon (Lucide). Icon semantics.
- 🏷 Icon clarity.

### Map — `PAGE · რუკა — Map`
**C3 · element: `≡ სიაში დაბრუნება` text (inside) · 🟡**
- 🇬🇪 რუკას რომ გახსნი ეს გვერდია; „სიაში დაბრუნება" ზემოთ ავიტანდი Back ღილაკად — ეს ადგილი ყველაზე ხელმისაწვდომია, მომხმარებელს შეიძლება შემთხვევით მოუხვდეს და დაეხუროს რუკა.
- 🇬🇧 This is the map page; I'd move "Return to list" up as a Back button — it's the most reachable spot and the user might close the map by accident.
- 🔎 Map exit → top Back, not a bottom pill.
- 🏷 Navigation.

**C4 · element: `map` frame (inside) · 🟢**
- 🇬🇪 უბრალოდ რუკა ჩასვი.
- 🇬🇧 Just insert the (real) map.
- 🔎 Grayscale placeholder → real map at hi-fi. Fidelity.
- 🏷 Fidelity.

### Filters — `MODAL · ფილტრები — Filters`
**C5 · element: `Field Group` (6px away — the "Type" selector) · 🔴**
- 🇬🇪 ეს Segment controller-ია თუ ჩიფსები? თუ Segment — „ტიპი" სათაური არ ჭირდება, თავში უნდა იყოს და კონტენტი მის მიხედვით იცვლებოდეს. თუ ჩიფსი — ცალ-ცალკე უნდა აირჩეოდეს. Segment = კონტენტი/სექცია იცვლება; ჩიფსი = radio-ტიპის არჩევანი.
- 🇬🇧 Is this a segment control or chips? If segment control → no "Type" heading, put it on top and content changes by it. If chips → each individually selectable. Segment control = content/section changes; chips = radio-type selection.
- 🔎 **Keystone comment.** Component-semantics correction that lands exactly on the Starter UI Kit. Drives directive #3.
- 🏷 Component semantics · [chips] · [F/S refactor].

**C6 · element: `გასუფთავება` (Clear) text (inside) · 🟡**
- 🇬🇪 გასუფთავებას ქვევით ჩავიტანდი — ესეც ღილაკია, Primary ღილაკთან დავაჯგუფებდი.
- 🇬🇧 Move "Clear" to the bottom — it's a button too; group it with the primary button.
- 🔎 Filter footer layout: Clear + Apply grouped at bottom.
- 🏷 Layout · [F/S refactor].

### Search — `PAGE · ძიება — Search`
**C7 · element: `Event Card` (6px away — results area) · 🔴**
- 🇬🇪 ეს ძებნა ორ სხვადასხვა სთეითს ფარავს: (1) ფოკუსზე/აქტიური — ბოლოდროინდელი ძიებები + ხშირად ეძებენ; (2) „შედეგები" — ბოლოდროინდელი ძიებები აღარ უნდა ჩანდეს, ძებნა უკვე დაიწყო.
- 🇬🇧 Search has two states: (1) focused/active → recent + frequent searches; (2) Results → stop showing recent (the user already started searching).
- 🔎 Missing state split: active vs results.
- 🏷 Multi-state · [F/S refactor].

### Activity — `PAGE · აქტივობა — Activity`
**C8 · element: `ph` (image placeholder, 3px away — meta line below) · 🔴**
- 🇬🇪 ტექსტები ბუნდოვანია. სტრუქტურულად აჩვენე: თარიღი: ხვალ / დაწყება 10:00 / ხანგრძლივობა: 3სთ / საფასური: უფასო. „ხვალ · 10:00 · 3 საათი · უფასო" დამაბნეველია.
- 🇬🇧 The texts are vague. Show structured: Date: Tomorrow / Start: 10:00 / Duration: 3h / Fee: Free. The dot-joined string is confusing.
- 🔎 Structured key–value metadata on the activity card/detail (Fee stays informational per no-payment model).
- 🏷 IA / card.

### Attendees — `PAGE · ვინ მიდის — Attendees`
**C9 · element: `Member Row` (inside) · 🟡**
- 🇬🇪 GEO/RUS ზედმეტია; უბრალოდ სახელი; ვერიფიკაცია + მაქს. შეფასება (4.6); 4.9-სთან ვარსკვლავი მაინც (4.6 დამაბნეველია); ენები პროფილში გადაიტანე.
- 🇬🇧 GEO/RUS is redundant; just the name; verification + max rating (4.6); 4.9 still needs a star (4.6 alone is confusing); move spoken languages to the profile.
- 🔎 Reduce attendee-row density; star on rating; languages → profile.
- 🏷 IA / density.

### Auth (State A, gutter pin) — nearest `MODAL · რეგისტრაცია წარმატდა — Signup success`
**C10 · element: `Button` (351px away — section-A gutter; about the auth sheets) · 🟡**
- 🇬🇪 ამათ Full page modal-ად / ცალკე ფეიჯად გავიტანდი — Actionsheet-ისთვის ბევრი ინფოა, კლავიატურაც ამოვა, მომხმარებელი ცოტას დაინახავს.
- 🇬🇧 I'd move these to a full-page modal / separate page — too much info for an action sheet, especially with the keyboard; the user sees very little.
- 🔎 Auth (login/signup) should be full-page, not bottom sheets. Directly motivates directive #1. (Low-confidence pin — confirm exact scope, see §7.)
- 🏷 Modal→full-page · [→full-page].

### Signup — `MODAL · რეგისტრაცია — Signup`
**C11 · element: women-only helper text (10px away) · 🔴**
- 🇬🇪 Segment controller-ზე ზემოთ დავწერე; აქ Chips გამოიყენე.
- 🇬🇧 I left comments on the segment control above; use chips here.
- 🔎 Consistency with C5 → chips. Confirms a Segmented control on Signup.
- 🏷 Component semantics · [chips].

### Verify phone — `PAGE · ვერიფიკაცია 1 — Verify (phone)`
**C12 · element: `Field Group` (3px away — step indicator/phone field) · 🟡**
- 🇬🇪 „ნაბიჯი 1/3" უკვე Step-ინდიკატორია; ქვევით წერტილები ზედმეტია — 2 ინდიკატორი სხვადასხვა ადგილას, ბმის გარეშე.
- 🇬🇧 "Step 1/3" is already the step indicator; the dots below are redundant — two unlinked indicators.
- 🔎 Remove the duplicate step indicator.
- 🏷 Cleanup.

**C13 · element: `არ მოგივიდა? ხელახლა გაგზავნე` (resend) text (43px away) · 🔴**
- 🇬🇪 ორი სხვადასხვა State — ტელეფონის შეყვანის შემდეგ SMS-კოდის ველები უნდა გამოჩნდეს; ერთ გვერდზე არ გინდა. „დაადასტურე და გააგრძელე" ზედმეტია — „გააგრძელე" საკმარისი (disabled სანამ ვალიდურია). ან: Step 1 ნომერი+გაგზავნა → 1.2 SMS კოდი → Step 2.
- 🇬🇧 Two states — after entering the phone, SMS-code fields should appear; don't put both on one page. "Confirm and continue" isn't needed — "Continue" alone, and it can be disabled. Or split: Step 1 number+send → 1.2 SMS code → Step 2. *(re-verification 2026-06-18: the original says only "it can be disabled"; "until valid" was an added inference, removed.)*
- 🔎 Phone verification must be multi-state.
- 🏷 Multi-state.

### Verify ID — `PAGE · ვერიფიკაცია 3 — Verify (ID)`
**C14 · element: `Note` (1px away) · ➡️ (pointer)**
- 🇬🇪 Step-ებზე უკვე დავწერე კომენტარი.
- 🇬🇧 Already left comments on the steps.
- 🔎 Pointer to C12/C13.
- 🏷 —.

### State B (gutter pins) — verification flow
**C15 · nearest `PAGE · ვერიფიკაცია 2 — Verify (selfie)` · `sticky` footer (25px away) · 🟡**
- 🇬🇪 ორი ფრაიმერი (Primary) ღილაკი.
- 🇬🇧 Two primary buttons.
- 🔎 One-primary-per-screen violated (likely the verify sticky footer). Confirm which screen.
- 🏷 Cleanup / anti-pattern.

**C16 · nearest `PAGE · ვერიფიკაცია 3 — Verify (ID)` · `ph` placeholder (57px away) · 🔴**
- 🇬🇪 პირადობის ფოტო ყოველთვის ორ ნაწილადაა: ჯერ წინ / მერე უკან — ესეც სხვადასხვა სთეფია.
- 🇬🇧 The ID photo is always two parts: front then back — these are different steps too.
- 🔎 ID capture needs front→back steps.
- 🏷 Multi-state.

**C17 · nearest `PAGE · ვერიფიკაცია 3 — Verify (ID)` · `ph` (99px away — end of flow) · 🔴**
- 🇬🇪 სთეფებს რომ გავივლი, რიზალთ ფეიჯი მაკლია: „წარმატებით გაიარეთ რეგისტრაცია" ან „რეგისტრაცია ვერ მოხერხდა".
- 🇬🇧 After the steps, I'm missing a result page: "Registration successful" or "Registration failed".
- 🔎 **Genuine missing screen** — verification has no success/failure result. The pre-Figma audit missed this terminal state.
- 🏷 Missing screen.

**C19 · nearest `PAGE · ჩემი აქტივობები — My activities (B)` · `Tab Bar` (16px away — gutter, about Create flow) · 🟡**
- 🇬🇪 აქტივობის შექმნას რომ დაიწყებს, „ვერიფიკაცია საჭიროა" ინფო აქ ზედმეტია — ღილაკზე დააჭერინე, გადაიყვანე შექმნის გვერდზე და იქ empty state-ით ათქმევინე ეს ინფო.
- 🇬🇧 When the user starts creating, the "verification required" info is redundant here — make them tap, take them to the create page, and present it as an empty state with that info.
- 🔎 Create-gate rework: action-first, explain on arrival. (Pin in gutter — about the create gate, see §7.)
- 🏷 Empty-state / gate.

### My activities (B) — `PAGE · ჩემი აქტივობები — My activities (B)`
**C18 · element: `State Box` (inside — empty state) · 🔴**
- 🇬🇪 აქ ღილაკი აკლია — „დაათვალიერე აღმოჩენა" რომ ეუბნები, ექშენიც (ღილაკი) უნდა ჰქონდეს, რომ პირდაპირ გაუშვა.
- 🇬🇧 A button is missing — when you say "Explore discovery", there should be an action (button) that sends them straight there.
- 🔎 Empty state needs a real CTA. Ties to "no dead-ends".
- 🏷 Empty-state CTA.

### Create gate — `PAGE · აქტივობის შექმნა — Create (gate)`
**C20 · element: `Button` (19px away) · 🟡**
- 🇬🇪 „მოგვიანებით" რას ნიშნავს? თუ არ გაიარა ვერიფიკაცია, მაინც არაფერს აჩვენებ — ეს ღილაკი ზედმეტია, Back-ით გავა.
- 🇬🇧 What does "Later" mean? If unverified you show nothing anyway — this button isn't needed; they'll go Back.
- 🔎 Remove the redundant "Later" button.
- 🏷 Cleanup.

### Profile (B) — `PAGE · პროფილი — Profile (B)`
**C21 · element: `Header` (inside — top-right icon) · 🟡**
- 🇬🇪 თუ ეს პარამეტრებია, შესაბამისი icon დაუდე — burger menu-ს სხვა დანიშნულება აქვს.
- 🇬🇧 If these are settings, give them a proper icon — a burger menu means something else.
- 🔎 Settings ≠ hamburger; use a gear icon.
- 🏷 Icon clarity.

### State D — errors / dialogs
**C22 · `PAGE · მოთხოვნის სტატუსი — Rejected` · `State Box` (inside) · ❓**
- 🇬🇪 რატომ ვერ მოხვდა?
- 🇬🇧 Why didn't it get in / why was it rejected?
- 🔎 Likely: the rejection screen should state a reason. **Clarify.**
- 🏷 Clarify.

**C23 · `PAGE · აქტივობა — Day-of` · `Note` (inside) · ❓→ now clearer**
- 🇬🇪 ეს რისი ინფოა?
- 🇬🇧 What information is this?
- 🔎 Pinned **on the `Note` element** — he's asking what that day-of note conveys. Clarify the Note's copy/purpose.
- 🏷 Clarify (narrowed to the `Note`).

**C24 · `PAGE · ახალი აქტივობა — Create` · `Segmented` (inside) · 🔴**
- 🇬🇪 ჩიფსები.
- 🇬🇧 Chips.
- 🔎 **Pinned inside the `Segmented` control** — replace it with chips. Direct evidence for directive #3.
- 🏷 Component semantics · [chips].

**C25 · `MODAL · გამოქვეყნდა — Published` · event text (5px away) · 🟡**
- 🇬🇪 full page modal გააკეთე, უკეთესია.
- 🇬🇧 Make it a full-page modal, it's better.
- 🔎 Publish confirmation → full-page. Directive #1.
- 🏷 Modal→full-page · [→full-page].

**C26 · `PAGE · მოთხოვნების მართვა — Manage` · `Member Row` (12px away) · 🟡**
- 🇬🇪 check / X icon buttons გააკეთე, ფერებით განასხვავე, მეტი ინფო დაეტევა.
- 🇬🇧 Use check / X icon buttons here, differentiate by color, more info will fit.
- 🔎 Accept/decline as colored icon buttons on the request row.
- 🏷 Component / hi-fi.

**C27 · `PAGE · ჯგუფური ჩატი — Chat` · "ჩატი ღია რჩება 3 დღე" banner (24px away) · ❓**
- 🇬🇪 შენი მიწერილი როგორ ჩანს?
- 🇬🇧 How does your own written message appear?
- 🔎 Likely: chat needs own-message vs others-message bubble states. **Clarify.**
- 🏷 Clarify / multi-state.

**C28 · `MODAL · შეფასება — Rate` · `Member row` (11px away) · ✅ decided**
- 🇬🇪 თუ არ მოვიდა „კარგი კომპანიონი" ასარჩევი მჭირდება?
- 🇬🇧 If [the member] was a no-show, do I [still] need the "good companion" selector? *(translation corrected on re-verification 2026-06-18: gemini's "doesn't come up / isn't selected" misread the subject — „არ მოვიდა" = the member didn't show up / no-show. Screenshot-confirmed: the Rate screen shows a per-member „არ მოვიდა" label + „კარგი კომპანიონი" toggle, already marked „არასავალდებულო"/optional.)*
- 🔎 The per-member "good companion" selector on the Rate screen. **DECIDED (2026-06-18):** keep the no-show flag mandatory-capturable; make "good companion" **optional / collapsed** for a member marked no-show. Both this re-verification and the independent Impeccable audit converge — no-show is the load-bearing Trust & Safety signal; "good companion" must not dominate the rate-flow's peak-end completion.
- 🏷 Rate flow · T&S · decided.

---

## 5. Thematic synthesis
1. **Segment control → chips (C5, C11, C24)** — most-repeated; C24 pins *inside* a Segmented control. → UI-kit rule + directive #3.
2. **Modals → full-page / pages (C10, C25 + directive #1/#2)** — 13 modals; auth & content-heavy sheets especially. Confirmation/error dialogs (SOS, Block, Login Error) flagged for review (may stay compact).
3. **Filter + Search refactor (C5, C6, C7 + directive #4)** — chips not segments; Clear+Apply grouped at bottom; search active-vs-results states.
4. **Missing multi-states / screens (C7, C13, C16, C17)** — search states, phone enter→SMS, ID front→back, and the **missing verification result page (C17)**.
5. **Feed IA & density (C1, C8, C9)** — Home rails + "View all"; structured activity metadata; lighter attendee rows + star on rating.
6. **Empty-state & gate UX (C18, C19)** — empty states need CTAs; create-gate is action-first then explain.
7. **Cleanups / anti-patterns (C12, C15, C20)** — duplicate step indicator, two primary buttons, redundant "Later".
8. **Icon semantics & nav (C2, C3, C21)** — filter icon, settings gear, map Back.
9. **Fidelity (C4, C26)** — real map, colored accept/decline icons.
10. **Clarify (C22, C23, C27)** — see §7. **C28 decided (2026-06-18):** no-show → collapse the "good companion" selector.

---

## 6. Refactor backlog (execute later, in this order)

### A. Starter UI Kit rules (do before building components)
- Define **Segment control** vs **Chips** as two distinct components, with the lead's rule (segment = switches content/sections, single-select, no separate heading; chips = radio/multi selection inside a view). [C5,C11,C24]
- **Modal vs full-page rule:** forms / keyboard / heavy content → full-page; results & confirmations → page or compact dialog (see B). [C10,C25]
- **Activity card:** structured key–value metadata (Date / Start / Duration / Fee). [C8]
- **Rating:** number always paired with a star glyph. [C9]
- **Icons (Lucide):** filter, settings-gear, back — semantically correct. [C2,C21]
- **Empty state:** must include a primary CTA. [C18]
- Add a **Chips** component (single + multi select, states). [directive #3]

### B. Modal → full-page / page conversions (13 modals)
- **→ full-page (forms / content):** Login, Signup [+chips], Filters [+chips, +F/S refactor], Member, Cover letter, Member profile (C), Published, Rate, Report.
- **→ full page (result):** Signup success.
- **Review — keep compact dialog?** SOS Confirm, Block Confirm, Login Error (yes/no confirmations & errors; full-page may be overkill — confirm with owner).

### C. Segmented → chips (5 controls)
Signup · Filters (×2) · Profile (Verified) · Create. Replace each Segmented with the new Chips component, applying the segment-vs-chips semantics from A.

### D. Filter + Search full UX refactor [directive #4]
- **Filters screen:** modal → full page; "Type" segmented → chips (decide single vs multi select); move **Clear** to bottom, grouped with a primary **Apply**; group related controls; ensure result count feedback. [C5,C6]
- **Search screen states:** (1) **active/empty** — recent searches + frequent/suggested; (2) **typing** — live suggestions; (3) **results** — hide recent, show results list + accessible filter entry; (4) **no results** (`ძიება — No results`) with suggestions. Define transitions. [C7]
- **Filtered home** (`აღმოჩენა — Filtered`) — consistent with the new filter model.
- Unify filter entry points (Home filter button + Search).

### E. Multi-state / missing screens (wireframe patch)
- **Add verification result screen(s):** success + failure. [C17]
- **Phone verify:** enter-number → SMS-code states; "Continue" disabled-until-valid; remove duplicate step indicator. [C12,C13]
- **ID verify:** front → back capture steps. [C16]
- **Search:** active vs results states (overlaps D). [C7]

### F. Home feed IA
- Curated horizontal rails ("This week" / "Popular" / "Limited spots left") + "View all"; cap full vertical cards (~2). Label the hybrid-feed blocks ("Near you" / "New across Georgia"). [C1]

### G. Misc cleanups
- One primary button per screen. [C15]
- Map: "Return to list" → top **Back**. [C3]
- Profile: settings **gear** icon (not burger). [C21]
- Manage: accept/decline → colored check/X icon buttons. [C26]
- Create gate: action-first + empty state; remove "Later". [C19,C20]
- Day-of: clarify the `Note` copy. [C23]

---

## 7. Open questions for the lead (3 open · 1 decided)
- **C10** — Confirm scope of "full-page": all of Login + Signup + Signup-success? (pin was in the section gutter.)
- **C19** — Confirm target is the **Create gate** (pin landed near My-activities tab bar).
- **C27** — Confirm you mean **own-message vs others-message** bubble states in the group chat.
- **C28** — ✅ **DECIDED (2026-06-18):** keep the no-show flag mandatory; make "good companion" **optional / collapsed** for a no-show member. _(Was: should "good companion" be optional + a per-member no-show toggle? The no-show marker already exists in the wireframe; "optional" is now resolved to collapse-on-no-show. Corroborated by the Track A re-verification + the Impeccable audit.)_
- *(C22 — do you want a stated rejection reason on the Rejected screen? · C23 — now narrowed: the `Note` element on Day-of.)*

---

## 8. Reproducibility — raw pin data
For each comment: `node_id @ (offset_x, offset_y)` → resolved element (from §4). A new session can re-derive mapping without re-fetching by re-running the resolver (`/tmp/resolve_pins.py` logic) against `get_metadata` for file `YD52gh0Ej1Vv3HZGwcbMZH`.

| C | node_id | offset | resolved element |
|---|---|---|---|
| 1 | 88:367 | 148,368 | Event Card (inside) |
| 2 | 88:367 | 359,77 | Filter Button (inside) |
| 3 | 93:486 | 191,812 | "≡ სიაში დაბრუნება" (inside) |
| 4 | 93:486 | 244,460 | map frame (inside) |
| 5 | 91:477 | 380,254 | Field Group / Type (6px) |
| 6 | 91:477 | 317,181 | "გასუფთავება" Clear (inside) |
| 7 | 91:443 | 177,253 | Event Card / results (6px) |
| 8 | 88:380 | 230,279 | meta placeholder (3px) |
| 9 | 64:60 | 161,201 | Member Row (inside) |
| 10 | 57:2 | 1348,2744 | section-A gutter → auth sheets (351px) |
| 11 | 85:404 | 384,419 | Signup control (10px) |
| 12 | 66:194 | 270,125 | Field Group / indicator (3px) |
| 13 | 66:194 | 389,378 | resend/SMS area (43px) |
| 14 | 66:263 | 303,127 | Note (1px) |
| 15 | 57:3 | 464,1831 | Verify-2 sticky footer (25px) |
| 16 | 57:3 | 909,1378 | Verify-3 ID photo ph (57px) |
| 17 | 57:3 | 911,1424 | Verify-3 end / result-page gap (99px) |
| 18 | 67:236 | 196,215 | State Box / empty (inside) |
| 19 | 57:3 | 1356,1772 | Create/My-activities gutter (16px) |
| 20 | 67:294 | 389,368 | Button (19px) |
| 21 | 67:418 | 363,72 | Header (inside) |
| 22 | 111:507 | 178,149 | State Box / Rejected (inside) |
| 23 | 111:561 | 154,369 | Note / Day-of (inside) |
| 24 | 116:806 | 220,560 | Segmented / Create (inside) |
| 25 | 115:778 | 135,337 | Published event text (5px) |
| 26 | 116:855 | 386,257 | Member Row / Manage (12px) |
| 27 | 116:900 | 156,250 | chat 3-day banner (24px) |
| 28 | 115:794 | 385,688 | Rate member row (11px) |

*Translations by gemini CLI (`gemini-2.5-flash`), **independently re-verified 2026-06-18** (no gemini) — 27/28 faithful, C28 corrected; see `Figma_Comments_Verification.md`. Pin→element mapping by coordinate resolution over `get_metadata`.*
