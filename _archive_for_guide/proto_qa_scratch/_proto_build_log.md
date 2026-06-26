# Gasvla Figma Prototype — build log (in progress)

File `YD52gh0Ej1Vv3HZGwcbMZH` · page **UI · Screens `239:954`** (NOT Wireframes `396:54`).

## Key API facts (verified)
- `await node.setReactionsAsync([reaction])`. Reaction = `{trigger:{type:'ON_CLICK'}, actions:[{type:'NODE', destinationId, navigation, transition, preserveScrollPosition}]}`.
- navigation: `NAVIGATE` | `CHANGE_TO` (variant). **BACK is its own action shape: `{type:'BACK'}`** (NOT `{type:'NODE',navigation:'BACK'}`). CLOSE = `{type:'CLOSE'}`.
- **Transition type enum here = only `DISSOLVE | SMART_ANIMATE | SCROLL_ANIMATE`** (MOVE_IN/PUSH/SLIDE rejected). Use SMART_ANIMATE for list→detail/step→step, DISSOLVE for everything else incl. modals. transition `{type, easing:{type:'EASE_OUT'}, duration}`.
- **Overlay props (`overlayPositionType/Background/Interaction`) are READ-ONLY via API** → modals use NAVIGATE (MOVE_IN/BOTTOM for sheets, DISSOLVE for dialogs) + ✕/cancel → BACK. (§9 adaptation — modals are full opaque 390×844 frames, so NAVIGATE looks correct.)
- Destination must be a **different top-level frame on the SAME page**. Self-target → skip.
- Instance-child nodes (e.g. TabBar cells) CAN be reaction sources.
- A use_figma call that THROWS rolls back ALL its writes → wrap risky writes in try/catch.
- `figma.currentPage` was Wireframes; `clone()` appends to currentPage. Set `setCurrentPageAsync(239:954)` before cloning/placing.
- `loadAllPagesAsync` NOT supported here.

## Created
- **AUTHED Home clone = `961:1676`** ("[აღმოჩენა] Home · AUTHED") on 239:954 @ x=5220. Cards `961:1690/1691/1692/1693`, TabBar `961:1697`, search `961:1681`, searchrow `961:1680`, iconbtn(filter) `961:1682`, chips `961:1684-1688`, mappill `961:1698`, loadmore `961:1694`.

## Done
- Task1 setup/explore. Task2 clone. Task4 global TabBar (16 frames): guest→Auth wall `681:1571`; auth wall→Login `681:1713`; authed→ home=clone, ჩემი→686:1610, შეტყობინებები→692:1865, ჩატები→692:1571, პროფილი→694:1571.

## ✅ COMPLETE (all F1–F11 + interactive + flows + verified)
- 73 frames, 0 dead-ends, 0 unreachable, 373 reactions (264 nav/63 back/43 change/3 timeout), 16 flow starts, spine 19/19. Full report: `Figma_Prototype_Build_Report.md`.
- **AUTHED Home clone was deleted mid-build → re-created as `983:4877`** (old 961:1676 is gone). All inbound edges re-pointed. Don't delete 983:4877.

## Card routing plan
- GUEST Home `656:1641` cards → [anon 673:1571, open 673:1685, anon 673:1571, open 673:1685].
- AUTHED Home `961:1676` cards → [gated 673:1765, open 673:1685, verified 674:1571, full 674:1663] (makes all 5 variants reachable by browsing).
