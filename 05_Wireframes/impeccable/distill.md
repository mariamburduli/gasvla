# Distill audit — "Gasvla" wireframes (ruthless subtraction)

> **Method:** Impeccable `distill` — bias toward REMOVAL. Every element must earn its place. Each item is classified **(a)** redundant/duplicated affordance · **(b)** decoration, no info value · **(c)** detail that belongs one level deeper · **(d)** premature / unneeded-in-v1.
> **Source audited:** `05_Wireframes/Wireframes_All_Screens_v2.html` (52 screens, states A/B/C/D). Cited by visible screen title.
> **Isolation:** audited BLIND. Did not open `critique.md` or any Figma_* / impeccable/ review files.
> **Grayscale caveat:** color/contrast checks are out of scope here (DEFER TO HI-FI). This pass is about element count, redundancy, and altitude — not pixels.
> **Locked decisions respected:** Trust & Safety affordances (verification badges, Share my plan, SOS, Report/Block, women-only, no-show history), registration-free discovery, no-dead-ends, hybrid feed are CORE and are NOT proposed for removal. Where something looks redundant but serves T&S, it is kept with a note.

**The ONE goal of this product (from PRODUCT.md):** Discovery → attendance. Loneliness never becomes a reason not to go out. Every screen is judged against: does this element move the user toward discovering and attending, or does it add load?

---

## Cross-cutting subtractions (apply across many screens — highest leverage)

### X1 — `.muted` helper subtitle under almost every sticky CTA `(a) redundant` — **P0**
A recurring pattern: a primary button, then a small grey caption that restates what the button does.
- `აღმოჩენა (Home) — ანონიმური` / `აქტივობის დეტალები — ანონიმური`: button **"გაწევრიანების მოთხოვნა"** + caption **"დაჭერისას გაიხსნება შესვლის ფურცელი"**.
- `ჯგუფური აქტივობა — ვერიფიკაცია საჭიროა`: button **"გაიარე ვერიფიკაცია"** + caption **"ჯგუფში შემოსაერთებლად საჭიროა"** — and the same sentence already appears verbatim in the `.note` block right above the sticky ("ჯგუფში შემოსაერთებლად, ჯერ ვერიფიკაცია უნდა გაიარო"). Said **three times** on one screen (note + button + caption).
- `ჯგუფური აქტივობა — ვერიფიცირებული`: button + **"ორგანიზატორი დაადასტურებს შენს მოთხოვნას"**.
- `აქტივობის შექმნა — დაკეტილია` (myact): button + **"შესაქმნელად საჭიროა ვერიფიკაცია"**.
- `ღია ღონისძიება`: button "დაინტერესება" + **"9 დაინტერესებულია · სტატუსი არასავალდებულოა"**.

**WHY removable:** the caption duplicates information the user gets from the button label + the act of tapping. Anthropic-grade product UI (the register target) says it once. **Recommendation:** keep ONE locus of explanation per screen. Where a gate exists, the `.note` block is the right home — then the button caption goes. Where there is no note, a verb-clear button label ("შესვლა და გაწევრიანება") removes the need for a caption entirely.
**What's lost:** nothing functional. Slightly less hand-holding; recovered by clearer button verbs.

### X2 — "ვინ მიდის (N)" duplicated header + "ნახე ყველა →" on every activity screen `(a) redundant` — **P1**
On `აქტივობის დეტალები — ანონიმური`, `ჯგუფური აქტივობა` (B and C), and `აქტივობა — დადასტურებული წევრი (day-of)`, the block is: a label **"ვინ მიდის (12)"**, a separate underlined **"ნახე ყველა →"** link on the same row, then the avatar stack, **and** the avatar stack ends in a **"+8"** chip — which is itself a "see all" affordance. Three ways to reach the same list.
**WHY removable:** the avatar stack + "+N" chip is already a complete, tappable "who's going / see all" control (it's the pattern users know from group chats). The separate "ნახე ყველა →" link is redundant with it. **Recommendation:** make the whole "ვინ მიდის (12)" row tappable (the count IS the link), drop the standalone "ნახე ყველა →". Keep the "+8" chip.
**What's lost:** one explicit affordance; the row + chip remain, so reachability is unchanged. (This is a T&S surface — transparency stays fully intact, only the redundant link goes.)

### X3 — "ღია" (open) cards show "N დაინტერესებულია" but T&S transparency is group-only `(d)` — **P2 / DEFER decision to owner**
Feed cards for open events render a social-proof line (`9 დაინტერესებულია`). For the **Solo** persona (Sandro), the explicit point in PRODUCT.md is that he trusts *information* (time/price/address), not people, and the social layer must never intrude. "9 interested" on an open public event (sourced externally, no group, no request) is social noise for exactly the user who came for the facts.
**WHY potentially removable:** open events have no membership and no trust gate; the "interested" count adds a column of meaning the Solo user didn't ask for and that doesn't aid an external-ticket decision. **Recommendation:** ask the owner — either drop "N დაინტერესებულია" from open-type cards (keep it group-only, where it is genuine trust signal), or demote it. This is a judgment call about the Solo experience, not a clear win → flagged, not asserted.
**What's lost:** a soft popularity signal on open events. Group cards (where it matters for trust) keep it.

### X4 — Repeated full `.tabbar` markup is fine in a spec, but the per-screen `.note` "this also appears in X" lines are not `(c)` — **P2**
Several screens carry a meta-note pointing the user to where else a thing lives:
- `სტატუსი — მოლოდინი`: **"ამას ასევე ნახავ განყოფილებაში „ჩემი აქტივობები"."**
- `წევრის პროფილი — მოდალი`: **"პირადი მონაწილეობის ისტორია … სხვას არ უჩანს — მხოლოდ თავად პიროვნებას."** (this one is a *spec annotation to the designer*, not UI copy the end-user needs).
**WHY removable:** these are wayfinding/redundancy notes that explain the IA to the reader, not information the user needs in the moment. The privacy guarantee in the member modal is a system behavior, not a label to show the *viewer* of someone else's profile.
**Recommendation:** drop the "ამას ასევე ნახავ…" note (the user will find their requests in "ჩემი" naturally). Treat the privacy sentence as a designer annotation, not shipped copy — it does not belong on the viewer's screen.
**What's lost:** nothing for the user. Cleaner status/profile screens.

---

## Per-screen subtractions (densest screens first)

### Home / feed — `აღმოჩენა (Home)` (states A & B, identical)
1. **Both `.mappill` ("რუკა") AND the implied map entry point** `(a) redundant` — **P3 / DEFER TO HI-FI.** The floating "რუკა" pill is the map toggle; fine. But note the feed also lives next to a dedicated `რუკა` PAGE reachable the same way. Only one persistent map affordance is needed. Low priority — the pill is the standard pattern; flag only to avoid adding a *second* map button later.
2. **5 category `.ttab` chips (ყველა · ლაშქრობა · სპორტი · მუსიკა · ღვინო) immediately above a search + filter row** `(a) partial overlap` — **P2.** Category is also selectable inside `ფილტრები` (the filter sheet has type, location, distance, price, time — and category is the natural sibling). Two parallel taxonomies (inline tabs + filter sheet) for narrowing the same feed. **Recommendation:** keep the inline category rail (it's the fast path and good for discovery), but do NOT duplicate a "category" control inside the filter sheet — let the rail own category. Verify they aren't both present at hi-fi.
3. **Decorative `.ti` empty squares inside each category tab** `(b) decoration` — **P2 / DEFER TO HI-FI.** In the wireframe each category tab has a 20×20 bordered placeholder box (icon slot). If at hi-fi the categories ship with text labels that are already clear ("ლაშქრობა"), per-category icons are decoration that widens the rail and costs horizontal scroll. **Recommendation:** decide at hi-fi — text-only chips are lighter; if icons stay they must add scanning value, not just fill the slot.

### Activity detail — `აქტივობის დეტალები` (anon / B-group / C-verified)
4. **The standalone `.tag` "ჯგუფური" + `.badge` "მხოლოდ ქალებისთვის" both top-right of the title, PLUS "ხარჯი: ჯგუფი ერთად აფასებს" in the meta line** — the type ("ჯგუფური") is communicated **twice**: once as the corner tag and again implicitly by the whole group-only UI (organizer, who's-going, request button) `(a)` — **P3.** Keep the women-only badge (T&S, core). The "ჯგუფური" tag is low-cost; flag only because on the **feed card** the same tag already appeared — by the time the user is on the detail page the type is self-evident from the screen's structure. Minor; P3.
5. **"მეტის ნახვა" (read more) link under a 2-line description** `(c) detail one level deeper` — fine, this is correct progressive disclosure; **KEEP.** (Noting it as a *positive* example of distill done right.)
6. **`რუკა · მიმართულებები` placeholder shown on the anon/open detail but the full day-of screen ALSO has "მისამართი / რუკა"** `(a)` — **P2.** The pre-join detail shows an inline map strip; the post-confirm `day-of` screen has a separate "მისამართი / რუკა" button. For a user who joined, the address is now in two places (detail map + day-of button). **Recommendation:** before joining, the inline map teaser is good (information-first, helps the decision). After joining, day-of owns address. Ensure the *same* activity screen doesn't render both the inline strip AND the button simultaneously — pick per state.

### Attendee list — `ვინ მიდის — სია` (the densest trust surface)
7. **Per-row trailing `›` chevron on EVERY member row** `(b) low value` — **P3.** Every row already reads as tappable (avatar + name + "›"). The chevron is a weak convention here because the whole row opens the member modal. Keep if it aids discoverability of tap-to-open; it's cheap. P3, lean keep.
8. **Language pairs in the member meta (`GEO/ENG`, `GEO`, `GEO/RUS`)** `(c) detail one level deeper` — **P2.** In the attendee LIST, each row carries: verification word + rating + spoken languages. Languages are useful for "can I talk to this person," but in a scannable list they compete with the trust signals (verified, rating) that the list exists to surface. **Recommendation:** move language to the member *modal* (where `26 · GEO/ENG · წევრი 2024 წლიდან` already shows it) and keep the list row to the two highest-value trust signals: verified state + rating. Lighter rows, faster scan, trust still front-and-center.
   - **Note (T&S):** "ახალი წევრი" (new-member marker) and "დადასტურებული" STAY — those are core trust signals, explicitly locked.

### Member profile modal — `წევრის პროფილი — მოდალი`
9. **Both "შეფასება" section header AND two full meta lines AND a "რას ამბობს ხალხი" sub-block AND two example review cards AND a "ნახე ყველა შეფასება →" link** — the modal stacks five layers of the same concept (reputation) `(c) detail one level deeper` — **P1.** The two review cards (`„დროულად მოვიდა…"`, `„კარგი კომპანიაა…"`) are *examples* that belong behind "ნახე ყველა შეფასება →", not inline. **Recommendation:** show the numeric reputation (as member / as organizer) + the "ნახე ყველა" link; drop the two inline sample-review cards from the modal. They are detail one level deeper.
   **What's lost:** an at-a-glance flavor quote. Recovered in one tap. The trust *signal* (rating, no-show count) is unchanged and stays.
10. **The `.note` "პირადი მონაწილეობის ისტორია … სხვას არ უჩანს"** — see **X4**; this is a designer annotation, not viewer-facing copy `(b)` — **P2.** Remove from the shipped viewer screen.

### Create activity — `აქტივობის შექმნა`
11. **Placeholder example text inside the description `.ta` that duplicates the real description used elsewhere** `(b)` — **P3.** The textarea placeholder is a full paragraph ("მაგალითად: მარტივი ლაშქრობა მთაწმინდაზე…"). A shorter prompt ("აღწერე აქტივობა — სად ხვდებით, რა წამოიღონ") is enough; the long placeholder is mild decoration that the user must read past. Minor; P3.
12. **`ადგილები` + `კატეგორია` on one row, `როგორ შემოგიერთდნენ` segmented below** — this is appropriately minimal per locked decision #9; **KEEP all fields.** No subtraction (form is already at the floor: title, date, place, description, seats, category, join-mode). Flagging as *correctly distilled* so a later pass doesn't try to cut a locked field.

### Rate — `შეფასება` (modal, 3 sections)
13. **Two separate comment textareas + per-member toggles + per-member "არ მოვიდა" links — three rating mechanics in one modal** `(c) + (d)` — **P1.** The modal asks for: organizer stars + organizer comment, activity stars, and per-member ("კარგი კომპანიონი" toggle / "არ მოვიდა"). That is a lot of obligation on a post-event screen where completion rate is fragile. **Recommendation (subtract to the load-bearing minimum):** keep organizer stars + activity stars + the **"არ მოვიდა"** flag (no-show is core T&S, it must be capturable). Make the **organizer free-text comment** and the **per-member "კარგი კომპანიონი" toggles** clearly optional / collapsed behind a "დაამატე კომენტარი" affordance. The no-show flag is the only member-level input that feeds the trust system; "good companion" is nice-to-have in v1.
   **What's lost:** richer peer feedback in v1. The safety-critical signal (no-show + organizer/activity quality) is fully preserved.
   - **(d) premature:** per-member positive tagging ("კარგი კომპანიონი") is reputation-enrichment that can ship post-v1; it is not required for the discovery→attendance loop.

### Profile — `ჩემი პროფილი — ვერიფიცირებული`
14. **"ნახე ყველა შეფასება →" link sits on the "წინა აქტივობები" row, but the section below is a `seg` (შევუერთდი / დავაორგანიზე) with activity cards** `(a) mislabeled / redundant` — **P2.** The link says "see all *reviews*" but it's anchored above a *past-activities* list, and reviews-per-activity are shown as "★5 / ★4.7" on the cards. Two overlapping ideas (reviews vs activity history) share one header. **Recommendation:** pick one: either this section is "წინა აქტივობები" (history, with ratings inline — drop the "ნახე ყველა შეფასება" link) OR it's a reviews list. Don't label it as both.
15. **Profile shows verification badges (✓ ტელეფონი ✓ ფოტო ✓ ID) AND the dual history AND past-activities seg AND cards** — dense but each is distinct (identity / reputation / history). **KEEP**; no cut. (The badges are core T&S.)

### Status screens — `მოლოდინი` / `უარყოფილი` / `დადასტურდა`
16. **`სტატუსი — მოლოდინი`: the `.note` "ამას ასევე ნახავ…"** — remove (see X4) `(c)` — **P2.**
17. **`სტატუსი — დადასტურდა` is a full PAGE that exists between the "მოთხოვნა დადასტურებულია ✓" moment and the `day-of` page** `(a) possible merge` — **P2.** It offers "ჯგუფური ჩატის გახსნა" + "აქტივობის ნახვა". The `day-of` activity page already has both chat and full context. The confirmed-status page is a thin interstitial. **Recommendation:** consider merging "დადასტურდა" into a toast/inline confirmation that lands the user directly on the `day-of` activity page (which has chat, Share-my-plan, address, who's-going). Saves one screen and one tap on the *happy path* — the core loop. Flag for owner: the confirmation moment may be wanted as a deliberate beat, so this is a merge proposal, not a forced cut.
   - **No dead-end rule:** respected — the merge target (day-of) is richer, not a dead end.

### Notifications — `შეტყობინებები — სრული`
18. **Seven notification rows, two of which are near-duplicate cancellation events** (`ღონისძიება გაუქმდა` + `ჯგუფური აქტივობა გაუქმდა`) and two are reputation/rating reminders `(a) in the sample)` — **P3 / spec-only.** This is a *demo* list showing every notification type; not a real subtraction target (real lists are time-ordered and variable). Flagging only so the hi-fi build doesn't treat "show all 7 types stacked" as a layout requirement. No user-facing cut.

### Map — `რუკა`
19. **`მოძებნე ამ არეალში` top pill + `≡ სიაში დაბრუნება` bottom pill + `mloc` locate button + search/filter row** — four chrome elements over the map `(b) partial)` — **P2 / DEFER TO HI-FI.** The search bar at top and "მოძებნე ამ არეალში" pill both address "search here." **Recommendation:** on the map view, the "search this area" pill is the map-native pattern; the full search field may be redundant on top of it. Decide at hi-fi whether the map needs both the persistent search field AND the in-map "search this area" pill.

---

## Items that LOOK removable but must STAY (guardrails for later passes)

- **SOS button repeated on `ჩატი` and `day-of`** — NOT redundant. Each is a distinct context where an emergency can happen; both must carry SOS. **KEEP both** (locked T&S).
- **"Share my plan" note explaining what it does** — KEEP on day-of; it is a safety primitive a first-time user must understand before tapping. (Contrast with X1 captions, which restate obvious button actions — this one teaches a non-obvious safety behavior.)
- **women-only filter appearing for logged-out users AND in settings** — different jobs (content filter vs. account preference). KEEP both.
- **Verification badges on profile AND in member modal AND in attendee rows** — trust must be visible at every point of contact (locked principle "ნდობა ჩანს"). KEEP. (X2/#8 trim *links and language*, never the trust badges.)
- **"ახალი წევრი" / no-show counts** — core trust signals. KEEP everywhere they appear.
- **All empty/error/cancelled screens' forward CTA** ("აღმოჩენაზე დაბრუნება", "ფილტრების გასუფთავება", alternatives lists) — locked "no dead-ends." KEEP.

---

## TOP 5 HIGHEST-IMPACT SUBTRACTIONS

1. **(X1) Kill the redundant grey caption under sticky CTAs across ~6 screens.** Say each gate/action once — in a `.note` where a gate exists, or in a clear button verb. On `ჯგუფური აქტივობა — ვერიფიკაცია საჭიროა` the same instruction currently appears three times. *Lost:* nothing.
2. **(#13) Cut the rate modal to its load-bearing core.** Keep organizer stars + activity stars + **"არ მოვიდა"** (no-show, core T&S); make the organizer free-text comment and per-member "კარგი კომპანიონი" toggles optional/collapsed or defer to post-v1. *Lost:* richer peer feedback; safety signal fully preserved.
3. **(#9) Remove the two inline sample-review cards from the member profile modal;** keep numeric reputation + "ნახე ყველა შეფასება →". Example quotes are detail one level deeper. *Lost:* a flavor quote, recovered in one tap; trust signal unchanged.
4. **(X2) Collapse the triple "who's going" affordance** (label + standalone "ნახე ყველა →" link + "+N" avatar chip) into one: make the "ვინ მიდის (12)" row itself the link, keep the avatar stack + "+N". Repeats on 4 activity screens. *Lost:* one redundant link; transparency intact.
5. **(#8) Move spoken-language tags out of the attendee list rows into the member modal,** leaving list rows to the two highest-value trust signals (verified + rating). Faster-scanning trust surface. *Lost:* nothing — language still one tap away in the modal.

---

**Total discrete subtractions proposed:** 19 (4 cross-cutting X1–X4 + 15 per-screen #1–#19, several marked DEFER TO HI-FI or owner-decision). Five guardrail items explicitly protected from removal.
