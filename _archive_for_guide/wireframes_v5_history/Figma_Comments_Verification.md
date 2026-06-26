# Figma Comments — Independent Re-Verification (Track A)

> ⚠️ **HISTORICAL (2026-06-19).** Verifies the lead-comment ledger against the **v5 — 52-screen** Figma file (`YD52gh0Ej1Vv3HZGwcbMZH`). Current canonical wireframe = **v7 (~68 screens, flow-based)**: `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html`. Kept for the comment-translation record.

> **Purpose.** Independently re-verify [`Figma_Review_and_Refactor_Plan.md`](Figma_Review_and_Refactor_Plan.md) — re-fetch the comments live, re-map each pin to its element from scratch, **re-translate every comment directly from Georgian (no gemini)**, and diff the fresh result against the ledger on four axes (translation · mapping · coverage · priority).
> **Verdict in one line: the ledger is _accurate with minor fixes_ — not a re-issue.** Coverage and pin-mapping are perfect; 27/28 translations are faithful; **1 substantive translation correction (C28)** + 3 minor notes.
> Date: 2026-06-18 · File: `YD52gh0Ej1Vv3HZGwcbMZH` (Gasvla — Wireframes) · Verifier: independent pass, this session.

---

## 0. Method & provenance (how this was re-derived)

| Axis | This re-verification |
|---|---|
| **Fetch** | `GET /v1/files/YD52gh0Ej1Vv3HZGwcbMZH/comments` via REST + PAT → **HTTP 200, 28 comments** (token used for the read only, never written to any file; revoke after). |
| **Liveness** | All 28 authored by **`Mikheil gogiberidze`** · **0 resolved** · **0 replies** (all top-level) · all `created_at` = **2026-06-18** · no `edited` field set. → **Nothing new, resolved, edited, or replied since the ledger was written.** |
| **Translation** | **Self, directly from Georgian → English. No gemini** (gemini *is* on `PATH` at `/opt/homebrew/bin/gemini`, deliberately unused — that is the entire point of this pass). Original Georgian preserved per row. |
| **Mapping** | Independent coordinate resolver: `get_metadata(0:1)` → **958 nodes** → absolute coords by accumulating each node's parent-relative `x/y` down the ancestor chain → for each comment, `pin_abs = origin(node_id) + node_offset` → **nearest named element**, skipping generic containers (`Content`, `scroll`, `Sheet`/`Sheet body`, `msheet`, `Status Bar`, `Spacer`, borders). 4 state sections found: **A · არაავტორიზებული · B · ავტორიზებული·არავერიფიცირებული · C · ვერიფიცირებული · D · States & Errors**. |
| **Visual** | 1 screenshot taken (`Rate`, node `115:794`) to ground the C28 finding. Mapping otherwise coordinate-based — same method as the ledger, reproduced independently (see §6 Limitations). |

**Headline on the gemini question the owner raised:** the distrusted gemini translations turned out **substantially accurate** — 27 of 28 are faithful. The one real miss (**C28**) inverts the subject of a sentence; two others are minor (a compression, an inferred phrase). Details below.

---

## 1. Coverage & liveness — ✅ perfect

- **28 live comments = 28 ledger rows.** Sorting the live comments by `order_id` gives exactly `1…28`, which maps 1:1 onto **C1…C28**.
- **Every `node_id` + `node_offset` matches the ledger's §8 raw pin table exactly** (the §8 table is reproducible and correct).
- **No stale rows** (no ledger row lacks a live comment) and **no missing comments** (no live comment is absent from the ledger).

---

## 2. Pin → element mapping — ✅ 28/28 confirmed

State **28/28**, screen **28/28**, element **28/28**. Notes:

- **C16 / C17** — my resolver named the container `Field Group`; the ledger named the leaf `ph` (the ID-photo placeholder). **Same pixel location, same distance** — the ledger's leaf naming is *more* meaningful for the comment (ID-photo front/back; end-of-flow result gap). **I endorse the ledger's naming.**
- **C25 / C28** — once the `Sheet`/`Sheet body` container is excluded (per the stated skip-list), my resolver converges **exactly** on the ledger: C25 → event text **5px**, C28 → `Member row` **11px**.
- **Distance rounding** — the ledger truncates, this pass rounds, so a handful differ by 1px (C10 351→352, C13 43→44, C15 25→26, C16 57→58, C20 19→20). **Convention only, not a discrepancy.**
- **Low-confidence gutter pins** (C10 ~352px, C19 16px) confirmed exactly where the ledger says — and the ledger already flags both as open questions (§7). Agreed.

---

## 3. Full verification table (all 28)

State·screen·element confirmed for every row. `match?` reflects the **translation + priority** diff (mapping is ✅ throughout). 🇬🇪 collapsed to one line (`/` = line break).

| # | state · screen · element (conf) | 🇬🇪 original | 🇬🇧 my translation | 🇬🇧 doc's translation | match? |
|---|---|---|---|---|---|
| **C1** | A · Home · `Event Card` (inside) | „აღმოაჩინე" რადგან მთავარი გვერდის ჩამნაცვლებელია, ხომ არ უნდა დაყო სექციებად? ადრე როგორც გქონდა და ჰორიზონტალურ სქროლებში გაიტანო? კი ზევით გაქვს კატეგორიები: ლაშქრობა/სპორტი/მუსიკა… მაგრამ მაგ კატეგორიის მიხედვითაც დააჯგუფე სექციებად: „ამ კვირაში"; „პოპულარული", ან „დარჩენილია ცოტა ადგილი" და View all ქონდეს. ერთ viewport-ში ბევრ ინფოს ხედავდეს. UI-ში მაქს. 2 აქტივობა მთავარ გვერდზე | "Discover" stands in for the home page — shouldn't you split it into sections? Put them in horizontal scrolls, **like you had before**? Yes, categories are on top (Hiking/Sports/Music…), but **also group by category** into sections: "This week"; "Popular", or "Few spots left", with a "View all". So the user sees a lot in one viewport. When you build it, show **max 2** activities on the home page | "Discover" replaces the main page — split it into sections with horizontal scrolls? You have categories on top, but also group into sections: "This week" / "Popular" / "Limited spots left" + "View all". User sees a lot in one viewport. In the UI, max ~2 full activities | ⚠️† |
| **C2** | A · Home · `Filter Button` (inside) | ფილტრაციის აიქონი როა არ აღიქმება | The filter icon isn't perceived (as a filter) | The filter icon isn't read as a filter | ⚠️‡ |
| **C3** | A · Map · `≡ სიაში დაბრუნება` (inside) | ეს თუ სწორად მივხვდი რუკას რომ გახსნი ეს გვერდია და „სიაში დაბრუნება" ზემოთ ავიტანდი Back ღილაკად, რადგან ეს ადგილი ყველაზე ხელმისაწვდომია და მომხმარებელს შეიძლება შემთხვევით მოუხვდეს და დაეხუროს რუკა | If I got it right, this is the page when you open the map; I'd move "Return to list" up as a Back button, since this spot is the most reachable and the user might hit it by accident and close the map | This is the map page; I'd move "Return to list" up as a Back button — it's the most reachable spot and the user might close the map by accident | ✅ |
| **C4** | A · Map · `map` (inside) | უბრალოდ რუკა ჩასვი | Just insert a (real) map | Just insert the (real) map | ✅ |
| **C5** | A · Filters · `Field Group` (6px) | ეს სეგმენტ კონტროლერია თუ ჩიფსები? თუ Segment — „ტიპი" სათაური არ ჭირდება, თავში უნდა იყოს რის მიხედვითაც კონტენტი იცვლება. თუ ჩიფსია — ცალ-ცალკე უნდა აირჩეოდეს. სეგმენტი = კონტენტი/სექცია იცვლება/ემატება/აკლდება. ჩიფსები = radio-ს ტიპი ასარჩევი | Is this a segment control or chips? If segment → no "Type" heading, it goes on top and the content changes by it. If chips → each is individually selectable. Segment is used when content also changes (section changes/added/removed). Chips are a radio-type choice | Is this a segment control or chips? If segment control → no "Type" heading, put it on top and content changes by it. If chips → each individually selectable. Segment control = content/section changes; chips = radio-type selection | ✅ |
| **C6** | A · Filters · `გასუფთავება` (inside) | გასუფთავებას ქვევით ჩავიტანდი, ესეც რეალურად ღილაკია და Primary ღილაკთან დავაჯგუფებდი | I'd move "Clear" to the bottom — it's actually a button too, and I'd group it with the Primary button | Move "Clear" to the bottom — it's a button too; group it with the primary button | ✅ |
| **C7** | A · Search · `Event Card` (6px) | ეს ძებნა ორ სხვადასხვა სთეითს ფარავს: ერთი — ჩადექი/აქტიური: ბოლოდროინდელი ძიებები + ხშირად ეძებენ; მაგრამ „შედეგებში" ბოლოდროინდელი ძიებები აღარ უნდა აჩვენო, რადგან ძებნა დაიწყო. სხვადასხვა სთეითია | This search covers two different states: one — landed/active: recent searches + "frequently searched"; but in "Results" you should no longer show recent searches, because search has started. Different states | Search has two states: (1) focused/active → recent + frequent searches; (2) Results → stop showing recent (the user already started searching) | ✅ |
| **C8** | A · Activity · `ph` (3px) | ეს ცოტა ბუნდოვანი ტექსტებია. აქტივობას ეხება, ამიტომ უკეთ აჩვენე: თარიღი: ხვალ / დაწყება 10:00 / ხანგრძლივობა: 3 საათი / საფასური: უფასო. „ხვალ - 10:00 - 3 საათი - უფასო" დამაბნეველია | These texts are a bit vague. It's about the activity, so show it better: Date: Tomorrow / Start 10:00 / Duration: 3h / Fee: Free. "Tomorrow - 10:00 - 3h - Free" is confusing | The texts are vague. Show structured: Date: Tomorrow / Start: 10:00 / Duration: 3h / Fee: Free. The dot-joined string is confusing | ✅ |
| **C9** | A · Attendees · `Member Row` (inside) | აქ GEO/RUS ცოტა ზედმეტია. უბრალოდ სახელი; თუ ვერიფიკაციის ინფო გინდა გამოიტანე და მაქს. შეფასება (4.6)…; 4.9-სთან ვარსკვლავი მაინც უნდა, რადგან დამაბნეველია 4.6 რას ნიშნავს. ენები პროფილში შეიტანე | GEO/RUS is a bit redundant here. Just the name; if you want verification info show that, plus the max rating (4.6)…; 4.9 should at least have a star, because it's confusing what 4.6 means. Move languages into the profile | GEO/RUS is redundant; just the name; verification + max rating (4.6); 4.9 still needs a star (4.6 alone is confusing); move spoken languages to the profile | ✅ |
| **C10** | A · Signup-success · `Button` (352px, gutter → auth sheets) | ამათ Full page modal-ად / ცალკე ფეიჯად გავიტანდი რადგან ბევრი ინფოა Actionsheet-ისთვის; Keyboard-იც ამოვა, მომხმარებელი ცოტას დაინახავს | I'd move these to a full-page modal / separate page, because it's a lot of info for an action sheet; the keyboard will also come up, so the user sees very little | I'd move these to a full-page modal / separate page — too much info for an action sheet, especially with the keyboard; the user sees very little | ✅ |
| **C11** | A · Signup · women-only helper (10px) | Segment controler-ზე დაგიტოვე ზემოთ კომენტარები, Chips გამოიყენე აქ | I left comments on the segment controller above; use Chips here | I left comments on the segment control above; use chips here | ✅ |
| **C12** | B · Verify-phone · `Field Group` (3px) | „ნაბიჯი 1/3" უკვე Step-ინდიკატორია და ქვევით წერტილები საჭირო არაა — ან დააჯგუფე: გამოდის 2 ინდიკატორი სხვადასხვა ადგილას, ბმის გარეშე | "Step 1/3" is already a step indicator, and the dots below aren't needed — or group them: you end up with 2 indicators in different places, with no link | "Step 1/3" is already the step indicator; the dots below are redundant — two unlinked indicators | ✅ |
| **C13** | B · Verify-phone · `არ მოგივიდა? ხელახლა გაგზავნე` (44px) | ორი სხვადასხვა State — ნომრის შეყვანის შემდეგ SMS-კოდის ველები უნდა გამოვიდეს; ერთ გვერდზე არ გინდა. „დაადასტურე და გააგრძელე" არ გინდა — „გააგრძელე" საკმარისია და შეიძლება disable იყოს. ან: Step 1 ნომერი+გაგზავნა → 1.2 SMS კოდი → Step 2 | Two different states — after entering the number, SMS-code fields should appear; you don't want both on one page. You don't want "Confirm and continue" — just "Continue" is enough, and **it can be disabled**. Or: Step 1 number+send → 1.2 SMS code → Step 2 | Two states — after entering the phone, SMS-code fields should appear; don't put both on one page. "Confirm and continue" isn't needed — "Continue" alone, **disabled until valid**. Or split: Step 1 number+send → 1.2 SMS code → Step 2 | ⚠️§ |
| **C14** | B · Verify-ID · `Note` (1px) | Step-ებზე დაგიტოვე უკვე კომენტარი | I already left a comment on the steps | Already left comments on the steps | ✅ |
| **C15** | B · Verify-selfie · `sticky` footer (26px) | ორი ფრაიმერი ღილაკი | Two primary buttons | Two primary buttons | ✅ |
| **C16** | B · Verify-ID · `ph` (58px) | სადაც გადამიღია სურათი პირადობისთვის, ყოველთვის ორ ნაწილადაა: ჯერ წინ / მერე უკან — ესეც სხვადასხვა სთეფია | Wherever I've taken an ID photo, it's always in two parts: first front / then back — this is a different step too | The ID photo is always two parts: front then back — these are different steps too | ✅ |
| **C17** | B · Verify-ID · `ph` (99px, end of flow) | რა ხდება, სთეფებს რომ გავივლი რიზალთ ფეიჯი მაკლია: „წარმატებით გაიარეთ რეგისტრაცია" ან „რეგისტრაცია ვერ მოხერხდა"… | What happens after I finish the steps — I'm missing a result page: "You completed registration successfully" or "Your registration failed"… | After the steps, I'm missing a result page: "Registration successful" or "Registration failed" | ✅ |
| **C18** | B · My-activities · `State Box` (inside) | აქ ღილაკი აკლია — „დაათვალიერე აღმოჩენა" რომ ეუბნები, ექშენიც უნდა ჰქონდეს, რომ პირდაპირ გაუშვა | A button is missing here — when you tell them "Browse Discover", it should have an action too, to send them straight there | A button is missing — when you say "Explore discovery", there should be an action (button) that sends them straight there | ✅ |
| **C19** | B · My-activities · `Tab Bar` (16px, gutter → Create gate) | აქტივობის შექმნას რომ დაიწყებს, „ვერიფიკაცია საჭიროა" ინფო შესაქმნელ გვერდზე უნდა იყოს, აქ ზედმეტია. ღილაკზე დააჭერინე, გაიყვანე შექმნის გვერდზე და იქ empty state-ით ათქმევინე | When the user starts creating, the "verification required" info should be on the create page — it's redundant here. Make them tap the button, take them to the create page, and present it there as an empty state | When the user starts creating, the "verification required" info is redundant here — make them tap, take them to the create page, and present it as an empty state with that info | ✅ |
| **C20** | B · Create-gate · `Button` (20px) | „მოგვიანებით" რას ნიშნავს? თუ არ გაიარა ვერიფიკაცია, მაინც არაფერს აჩვენებ — ეს ღილაკი აღარ ჭირდება. Back-ით გავა და ვსო | What does "Later" mean? If they haven't verified, you show nothing anyway — this button isn't needed. They'll leave with Back, that's it | What does "Later" mean? If unverified you show nothing anyway — this button isn't needed; they'll go Back | ✅ |
| **C21** | B · Profile(B) · `Header` (inside) | ეს პარამეტრები თუა, შესაბამისი icon დაუდე რომ აღქმადი იყოს — burger menu-ს სხვა დანიშნულება აქვს | If these are settings, give it a proper icon so it's recognizable — a burger menu has a different purpose | If these are settings, give them a proper icon — a burger menu means something else | ✅ |
| **C22** | D · Rejected · `State Box` (inside) | რატო ვერ მოხვდა? | Why didn't (they) get in? | Why didn't it get in / why was it rejected? | ✅ |
| **C23** | D · Day-of · `Note` (inside) | ეს რისი ინფოა? | What information is this? | What information is this? | ✅ |
| **C24** | D · Create · `Segmented` (inside) | ჩიფსები | Chips | Chips | ✅ |
| **C25** | D · Published · event text (5px) | full page modal გააკეთე, უკეთესია | Make it a full-page modal, it's better | Make it a full-page modal, it's better | ✅ |
| **C26** | D · Manage · `Member Row` (12px) | check / X icon buttons გააკეთე, ფერებით განასხვავე, მეტი ინფო დაგეტევა | Make check / X icon buttons here, differentiate by color, and more info will fit | Use check / X icon buttons here, differentiate by color, more info will fit | ✅ |
| **C27** | D · Chat · 3-day banner (24px) | შენი მიწერილი როგორ ჩანს? | How does your own written message appear? | How does your own written message appear? | ✅ |
| **C28** | D · Rate · `Member row` (11px) | თუ არ მოვიდა „კარგი კომპანიონი" ასარჩევი მჭირდება? | **If [the member] was a no-show, do I [still] need the "good companion" selector?** | If "good companion" doesn't come up / isn't selected, do I need a selector? | ⚠️★ |

**Flag key:** ✅ faithful · ⚠️ minor note or fix needed · ❌ wrong (none). † C1 compression · ‡ C2 priority · § C13 inference · ★ C28 subject misread (the only substantive one).

---

## 4. Discrepancy list (only the rows that differ)

### ★ C28 — translation correction (substantive) · **screenshot-grounded**
- **Doc says:** "If 'good companion' doesn't come up / isn't selected, do I need a selector?"
- **I found:** "**If [the member] was a no-show, do I [still] need the 'good companion' selector?**" — `არ მოვიდა` = "(he/she) didn't come / didn't show up" (a **no-show**), referring to the **person**, not the option. The gemini line attaches "didn't come" to the *option* ("doesn't come up / isn't selected"), inverting the subject.
- **Evidence:** screenshot of the Rate screen (`115:794`, "როგორ ჩაიარა?") shows, per member (ანა, გიორგი): the name, an **"არ მოვიდა" (no-show) label**, and a **"კარგი კომპანიონი" (good companion) toggle**. The lead is pointing at a no-show member who still has a good-companion toggle and asking whether that selector should exist for a no-show. The section is already labeled **"არასავალდებულო" (optional)**.
- **Correction:** replace the doc's 🇬🇧 line for C28 with the no-show reading. The doc's *interpretation* note (🔎 "no-show toggle per member?") already half-captured this — only the literal line is wrong. **The §7 open question for C28 should be reframed:** not "should 'good companion' be optional" (it already is), but **"when a member is marked no-show, should the good-companion toggle be hidden/disabled for them?"**

### † C1 — translation compression (minor, meaning intact)
- The doc drops two nuances present in the original: **"like you had before"** (`ადრე როგორც გქონდა`) and the explicit instruction to **group the sections _by category_** (`მაგ კატეგორიის მიხედვითაც დააჯგუფე`). Meaning is preserved; optional to tighten. Also "Limited spots left" vs. literal "Few spots left" — equivalent.

### § C13 — inferred phrase (minor)
- The doc renders `შეიძლება disable იყოს` ("it can be disabled") as **"disabled until valid."** "Until valid" is a sensible design inference but is **not stated** in the comment. It happens to match good practice, but as a *translation* it adds specificity the lead didn't write. Optional: mark it as inference, or soften to "and it can be disabled."

### ‡ C2 — priority suggestion (🟢 → 🟡)
- The doc rates C2 (filter icon not perceived) **🟢 "auto-resolves at fidelity."** A wrong glyph (hamburger read as menu) **does not auto-resolve** — someone must deliberately swap it for a filter icon during the hi-fi icon pass. That's the definition of **🟡 "fold into hi-fi."** Recommend **bumping C2 to 🟡** (it's already in the backlog under G/A as an icon fix, so the backlog is fine — only the priority glyph is off).

### Reproducibility note (not a discrepancy)
- Pin→element distances differ by ≤1px in 5 rows (C10, C13, C15, C16, C20) purely because the ledger **truncates** and this pass **rounds**. Same pins, same elements.

---

## 5. Verdict

**Accurate with minor fixes — NOT a re-issue.** The ledger's spine is sound: coverage is perfect (28/28, nothing stale or missing, nothing changed on Figma since it was written), pin-mapping is correct 28/28, and the gemini translations the owner distrusted are 27/28 faithful.

### Exact edits in `Figma_Review_and_Refactor_Plan.md` (✅ ALL 6 APPLIED 2026-06-18, owner-approved — inline traceability markers added)
1. **C28 §4 🇬🇧 line** → replace with: *"If [the member] was a no-show, do I [still] need the 'good companion' selector?"* (subject = the no-show person).
2. **C28 §7 open question** → **SETTLED (owner, 2026-06-18):** keep the no-show flag mandatory; make "good companion" **optional/collapsed** for a no-show member. (The screen already labels the section `არასავალდებულო`/optional, so the question is now resolved, not merely reframed.)
3. **C2 priority** → changed 🟢 to 🟡 (a wrong icon is a deliberate hi-fi fix, not auto-resolving). *Correction:* C2's priority glyph lives **only at §4 (line 109)**; §5/§6 reference C2 without a color, so the earlier "§3/§5" note was over-stated — one change sufficed.
4. *(Optional)* **C1 §4 🇬🇧** → add the dropped nuances ("as you had before"; "group by category").
5. *(Optional)* **C13 §4 🇬🇧** → flag "until valid" as an inference, or soften to "it can be disabled."
6. *(Optional)* **§1 provenance** → note that the gemini translations were independently re-verified this session and found 27/28 faithful (1 corrected: C28).

> Applied 2026-06-18 after owner approval (all 6, inline-marker style); the C28 product question was settled (no-show → collapse the selector). Original gemini wordings are preserved inside the markers for traceability.

---

## 6. Limitations (stated explicitly)

- **Mapping is coordinate-based**, the same method as the ledger — but **independently reproduced** here (fresh `get_metadata`, own resolver, 958 nodes). It is not a per-pin *visual* check, except **C28**, which I screenshotted because it carried the one substantive translation flag. The coordinate match to §8 is exact, so confidence is high regardless.
- **Clarify-type comments (C22, C23, C27)** were not screenshotted; their Georgian is short and unambiguous, and my translation matches the doc's, so visual grounding wasn't needed.
- **Token** was used only for the live REST read and is **not written anywhere**; please revoke it now (Track A's fetch is complete).
- This report covers **Track A only**. Track B (Impeccable audit) and Track C (hands-on refinement) are separate and not started — per the agreed serial-with-review-gates sequence.
