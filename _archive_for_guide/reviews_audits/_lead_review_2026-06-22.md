# Lead review — 2026-06-22 (Mikheil Gogiberidze) · extracted from Figma comments

> Source: Figma REST `GET /files/YD52gh0Ej1Vv3HZGwcbMZH/comments`, filtered to 2026-06-22/23.
> 28 comments on the **UI · Screens** page (239:954). Anchors resolved to exact elements.
> Status: QUESTIONNAIRE stage — NO decisions yet. Discuss → answers → update plan.

Legend: ✅ = already RESOLVED in Figma.

## THEME A — Spacing / grouping standardization (label↔content vs between-groups)
- **A1 · Filter** (`670:1571` content) — "ყველაფერი 16px არის… არ არის დაჯგუფებული. Label→content 8px, შემდეგ ჯგუფამდე 24/32." → all gaps are a flat 16px; wants label→content tight (8) and between groups wide (24/32).
- **A2 · Search overlay** (`670:1662`) — "აქ 8px გაქ, იგივე კომპონენტია რაც ტიპი/მანძილი." → suggestion rows are 8px & reuse the meta-row component; note spacing + reuse.
- **A3 · Search overlay** (`670:1662`) — "დაშორებებს ცოტა მეტად დავაბალანსებდი." → balance the spacings.
- **A4 · (page, F1 area)** (`239:954` loose pin) — "ამათი დაშორებებია დასაბალანსებელი." → some F1 screens' spacings need balancing (loose pin — which?).
- **A5 · Activity gated** (`673:1765` content) — "აქ დაშორება 4 გაქვს." → a 4px gap here.
- **A6 · Activity gated** (`673:1765` sticky) — "აქ დაშორება 16 გაქვს." → a 16px gap here.
- **A7 · Signup** (`681:1805` content) — "14px გაქ… ცვლადებში 14 დაამატე თუ გაგემაზა?" → a non-standard 14px gap; is 14 a real token or a slip?
- **A8 · Rate** (`687:1750` rrow) — "დაშორებას დავაბალანსებდი." → balance roster-row spacing.
- **A9 · Notifications** (`692:1865` content) — "padding-top ძალიან მიტყეპებულია ზედა ნავიგაციას." → content is jammed against the top nav.
→ QUESTION: define the spacing TOKEN scale + the grouping RULE (label→content vs between-groups vs section), to apply across all screens. Is 14px valid?

## THEME B — Bottom "indicator" (missing everywhere)
- **B1 · Home** (`656:1641`, pinned to **TabBar**) — "Indicator გაკლია ყველგან." 
- **B2 · thread** ✅ (Search empty) — mariami: "ინდიკატორში რას გულისხმობ?" → Mikheil: "FB მოგწერე" (sent feedback separately).
- Owner note: "an indicator popping up from the bottom."
→ QUESTION: is "indicator" a transient bottom **toast/snackbar**, a persistent **bottom bar/home-indicator**, or the **active-tab** indicator? Trigger / content / which screens?

## THEME C — Form errors & a consistent "Feedback" component
- **C1 · Login error** (`681:1764` login form) — "თუ არ ვიცით რომელია ერორი → ორივე გააწითლე; თუ მარტო პაროლი → Helper text-ში უთხარი. Input-ს Helper text უნდა ჰქონდეს."
- **C2 · Member** (`676:1673`) — "შეფასება და Feedback კომპონენტი ერთმანეთს ძალიან გავს." → rating vs feedback component look alike.
- **C3 · Signup success** (`681:1857` Note) — "ესეც Feedback კომპონენტია (იმეილი/პაროლი არასწორია; პირადი ისტორია სხვას არ უჩანს)… შექმენი კონსისტენტური Feedback კომპონენტი სტატუსებით და გამოიყენე."
- **C4 · Create error** (`690:1812`) — "მხოლოდ აღწერის ერორი → Feedback კომპონენტი არ გჭირდება; Textarea-ს Helper text უნდა ჰქონდეს. მოარისერჩე inputs."
→ QUESTION: define the architecture — field-level Helper/error text vs a separate Feedback banner (info/success/error/warning); when each; statuses; copy.

## THEME D — Accessibility & 320px
- **D1 · My activities joining** (`686:1610`) — "სხვა გადაწყვეტილება; ტექსტები ვერ იკითხება; 320-ზე გატესტე; accessibility-ზე ტექსტი არ გამოჩნდება."
- **D2 · Manage** (`691:1618` reqcard button) — "ღილაკები ვერ გაივლის accessibility ჩექს, 320px-ზე დაინგრევა. small button (პატარა ფონტი) ან ვერტიკალურად გადაწყე."
→ QUESTION: targets (min width 320? WCAG AA contrast? min font? 44px tap?); button-overflow fix preference (small button vs vertical stack); is this per-screen or component-level?

## THEME E — Real images / maps (placeholders) + avatar bug
- **E1 · Search results** (`670:1727` cover) — "ჩასვი სურათები."
- **E2 · Map denied** (`671:1684` maparea) — "ჩასვი რუკა… ტექსტი ბექგრაუნდის გარეშე რამდენად კითხვადია."
- **E3 · Activity anon** (`673:1571` mapprev) — "რუკა ჩასვი რეალური… ამ სიმაღლეზე აღქმადია? გასაზრდელი ხომ არაა?"
- **E4 · Day-of** (`687:1618` avatar stack) — "სურათები ჩასვი; +8 იგივე სიმაღლის უნდა იყოს რაც ავატარები." (concrete bug: +8 chip height ≠ avatar height)
→ QUESTION: are real image/map ASSETS available to embed? (env note: `figma.createImageAsync` is unsupported here — current covers/avatars are gray placeholders, owner-accepted earlier.) Should hero/map heights change? Fix +8 height now (independent of images)?

## THEME F — "Research a better UI" / consolidation
- **F1 · Member** (`676:1673`) — "უკეთესი გადაწყვეტილება მოიფიქრე — დაარისერჩე, შემომთავაზე." (whole member-profile UI)
- **F2 · Verify phone** (`682:1571` vdots) — "Step-ერები მოარისერჩე, მეტი შეგიძლია." (step indicator)
- **F3 · Rate** (`687:1750`) — "3 რაღაცას აფასებ (organizer–activity): დაყავი სთეფებად ან სექციებად (organizer: სათაური+ნინო+კომენტარი; activity: სათაური+კითხვა; ქვევით ჯგუფის წევრები)."
→ QUESTION: appetite (full redesign vs polish)? reference patterns? For Rate: steps vs sections?

## THEME G — Specific element bug
- **G1 · Attendees** (`676:1571` organizer row) — "შეფასება გასულია კონტეინერიდან." → the organizer's ★rating overflows its row container (same class as the scard overflow already fixed).
→ QUESTION: confirm target = organizer row ★4.9 overflow; fix by truncating the sub-line / reserving space?

## ✅ RESOLVED — confirm we skip
- **R1 · (all screens)** ✅ (`239:954`) — "ყველა სქრინს მოუშალე Dropshadow." NOTE: phone frames still carry a device drop-shadow effect. Resolved how — already done / agreed to keep / still remove the device shadow?
- **R2 · Search empty** ✅ — mariami's own question (Theme B thread).
- **R3 · SOS fail** ✅ (`696:1674` dicon alert) — "ეს რატოა ჩამქრალი?" (why is the icon dimmed/grey?) — confirm no action needed.
