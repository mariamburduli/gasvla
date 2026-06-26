# Figma Lead-Designer Review — Audit & Verdict

> ⚠️ **HISTORICAL (2026-06-19).** Reviews the **v5 — 52-screen, state-based** Figma wireframe (`YD52gh0Ej1Vv3HZGwcbMZH`). The current canonical wireframe is **v7 (~68 screens, flow-based F1–F11)**: `08_Final_Working_on_Wireframes_&_Ui/Wireframes_All_Screens.html`. The newer flow-based critique/cases live in `08_Final_…/phase1_review/`. Kept for the lead-comment history.

> Source: Figma file `YD52gh0Ej1Vv3HZGwcbMZH` (Gasvla — Wireframes). **28 comments, all from lead designer Mikheil gogiberidze, all open/unresolved, dated 2026-06-18.** Fetched via Figma REST API (`/v1/files/:key/comments`); node→screen mapping via `get_metadata`; Georgian→English translation via **gemini CLI** (`gemini-2.5-flash`; the default `gemini-3-flash-preview` was capacity-exhausted/429). Analysis by Claude.

**Priority key:** 🔴 act before hi-fi (shapes UI kit / fixes missing logic) · 🟡 fold into hi-fi build · 🟢 auto-resolves at hi-fi fidelity · ❓ needs the lead to clarify.

---

## 1. All 28 comments (screen · translation · read · priority)

### Discovery / Home — `aღმოაჩინე — Home` (88:367)
| # | Translated (gemini) | My read | Pri |
|---|---|---|---|
| 1 | "Discover" replaces the main page — shouldn't it be split into sections with horizontal scrolls? You have categories on top (Hiking/Sports/Music) but you can also group into sections like "This week", "Popular", "Limited spots left" with a "View all". So the user sees a lot in one viewport. In the UI, max ~2 full activities on the main page. | Add curated **horizontal rails** + "View all" above/around the vertical feed; cap full cards. IA upgrade. Reinforces the earlier audit note that the two hybrid-feed blocks aren't labeled. | 🔴 |
| 2 | The filter icon isn't perceived (read) correctly. | The 3-line glyph reads as a menu, not "filter". Icon semantics. | 🟢 |

### Map — `რუკა — Map` (93:486)
| 3 | If I read it right, this is the map page; I'd move "Return to list" up as a **Back** button — most reachable spot, user may close the map by accident. | Map exit → top Back, not a bottom pill. Nav pattern. | 🟡 |
| 4 | Just insert the (real) map. | Grayscale placeholder → real map tiles at hi-fi. Fidelity. | 🟢 |

### Search & Filters — `ძიება — Search` (91:443) · `ფილტრები — Filters` MODAL (91:477)
| 5 | Is this a **segment control or chips**? If segment control → no "Type" heading, put it at the top and content changes by it. If chips → each individually selectable. Segment control = content/sections change; chips = radio-type selection that drives a change in a section. | **The most important comment.** A precise component-semantics correction — and it lands exactly on what the Starter UI Kit must define. | 🔴 |
| 6 | Move "Clear" to the bottom — it's also a button; group it with the primary button. | Filter modal footer layout. | 🟡 |
| 7 | Search has two states: focused/active → show recent + frequent searches; but on the **Results** state, stop showing recent searches (user already searching). Different states. | Missing state split: empty/active vs results. | 🔴 |

### Activity detail — `აქტივობა — Activity` (88:380)
| 8 | The texts are vague. Show structured: Date: Tomorrow / Start: 10:00 / Duration: 3h / Fee: Free. "Tomorrow · 10:00 · 3 hours · Free" is confusing. | Structured key–value metadata instead of a dot-joined string. Affects the activity card in the UI kit. (Fee stays informational per our no-payment model.) | 🔴 |

### Who's going — `ვინ მიდის — Attendees` (64:60)
| 9 | GEO/RUS is redundant here; just show the name. Show verification info + max rating (4.6) etc.; 4.9 still needs a **star** (4.6 alone is confusing); spoken languages can move into the profile. | Reduce attendee-row density; add star to rating; move language flags to profile. | 🟡 |

### State A (whole section) — `A · არაავტორიზებული` (57:2)
| 10 | I'd move these into a **full-page modal / separate page** — too much info for an action sheet, especially once the keyboard opens; the user sees very little. | Login/signup = full page, not bottom sheet. Pattern rule for the UI kit. | 🟡 |

### Signup — `რეგისტრაცია — Signup` MODAL (85:404)
| 11 | I left comments on the segment control above; **use chips here**. | Consistency with #5. | 🔴 |

### Verify phone — `ვერიფიკაცია 1 (ტელეფონი)` (66:194)
| 12 | "Step 1/3" is already the step indicator; the dots below are redundant — two unlinked indicators in two places. | Remove the duplicate step indicator. | 🟡 |
| 13 | Two states: enter phone → then SMS-code fields appear. Don't put both on one page; "Confirm and continue" isn't needed — "Continue" alone, and it can be **disabled** until valid. Or split: Step 1 phone+send → 1.2 SMS code → then Step 2. | Phone verification must be multi-state, not one page. Missing logic. | 🔴 |

### Verify ID — `ვერიფიკაცია 3 (ID)` (66:263)
| 14 | Already left comments on the steps. | Pointer to #12/#13. | ➡️ |

### State B (whole section) — `B · არავერიფიცირებული` (57:3)
| 15 | Two primary buttons. | One-primary-per-screen violated somewhere. Fix. | 🟡 |
| 16 | The ID photo is always two parts: front then back — so these are different steps too. | ID capture needs front/back steps. Missing logic. | 🔴 |
| 17 | After I finish the steps, I'm **missing a result page** — "You registered successfully" / "Registration failed", etc. | **Genuine gap:** verification has no success/failure result screen. The pre-Figma audit checked for dead-ends but missed this terminal state. | 🔴 |
| 19 | When the user starts "create activity", the "verification required" info is redundant here — make them tap the button, take them to the create page, and present that page as an **empty/locked state** that explains it. | Rework the create-gate: action-first, explain on arrival. | 🟡 |

### My activities (B) — `ჩემი აქტივობები (B)` (67:236)
| 18 | A button is missing — you say "Explore discovery" etc., so there should be an **action** that sends them straight there. | Empty state needs a real CTA, not just text. Ties to "no dead-ends". | 🔴 |

### Create gate — `აქტივობის შექმნა (gate)` (67:294)
| 20 | What does "Later" mean? If they're unverified you show nothing anyway, so this button isn't needed — they'll just go Back. | Remove the redundant "Later" button. | 🟡 |

### Profile (B) — `პროფილი (B)` (67:418)
| 21 | If these are settings, give them a proper icon so they're legible — a burger menu means something else. | Settings ≠ hamburger; use a gear. Icon semantics. | 🟡 |

### State D — errors / dialogs
| 22 | `Rejected` (111:507): "Why didn't it get in / why rejected?" | Possibly: the rejection screen should state a reason. **Ambiguous.** | ❓ |
| 23 | `Day-of` (111:561): "What information is this?" | An element on the day-of screen is unclear. **Ambiguous.** | ❓ |
| 24 | `Create` (116:806): "Chips." | Category (or similar) selector in the create form should be chips. | 🟡 |
| 25 | `Published` MODAL (115:778): Make it a full-page modal — better. | Publish confirmation = full page. Consistent with #10. | 🟡 |
| 26 | `Manage requests` (116:855): Use check / X icon buttons here, differentiate by color, more info fits. | Accept/decline as colored icon buttons. Hi-fi. | 🟡 |
| 27 | `Chat` (116:900): "How does your own written text appear?" | Group chat needs own-message vs others-message states. **Ambiguous.** | ❓ |
| 28 | `Rate` MODAL (115:794): If "good companion" isn't selected/doesn't come up, do I need a selector? | Questions the per-member "good companion" rating control. **Ambiguous.** | ❓ |

---

## 2. Thematic synthesis

1. **Segment control vs chips (×3: #5, #11, #24)** — the single most-repeated note. His rule: *segment control switches content/sections; chips are (multi/single) radio-style selections within a view.* This must be defined precisely in the Starter UI Kit and then re-mapped across every toggle (filter type, signup, create category, list↔map).
2. **Missing multi-state logic (#7, #13, #16, #17)** — flows collapsed onto single screens. Search (active vs results), phone verify (enter vs SMS), ID (front vs back), and a **missing verification result page**. #17 is a real screen gap the prior audit didn't catch.
3. **Information architecture / density (#1, #8, #9)** — feed needs curated horizontal rails + "View all"; activity metadata should be structured key–value; attendee rows are over-loaded (drop language flags, add a star to ratings).
4. **One-primary + de-duplication (#12, #15, #20)** — duplicate step indicators, two primary buttons, redundant gate button.
5. **Empty-state & gate UX (#18, #19)** — empty states need action CTAs; the create-gate should be action-first then explain on arrival.
6. **Full-page vs sheet, + icon semantics (#2, #3, #10, #21, #25)** — heavy/keyboard content → full page, not action sheet; filter and settings need correct, legible icons.
7. **Hi-fi fidelity (#4, #26)** — real map, colored accept/decline icon buttons — natural at hi-fi.

---

## 3. Verdict

**Accept and act — this is a strong, expert review, and the timing is ideal.**

- **Quality:** ~20 of 28 are concrete, correct, and high-value; 4 are pure hi-fi fidelity (auto-resolve); 4 need a one-line clarification from the lead.
- **No conflict with locked decisions.** Nothing challenges registration-free discovery, Trust & Safety, the hybrid feed, the no-payment model, or GEO-default language. The notes are about UI execution, component semantics, state completeness, and IA — not product direction. ("Fee: Free" in #8 stays informational, fully compatible with decision #10.)
- **Two findings change the plan and should be handled *before* drawing hi-fi:**
  1. The **segment-control-vs-chips** distinction (#5/#11/#24) must be baked into the Starter UI Kit before components are built — otherwise they'll be built wrong and re-mapped later.
  2. The **missing verification result page** (#17) plus **empty-state CTAs** (#18) are genuine logic gaps — the wireframe needs a small **v5.1 patch** before it's a faithful base for hi-fi.
- **Everything else folds cleanly into the hi-fi build** as per-screen tasks.

So: not a blocker to the overall plan, but it **re-sequences** the immediate next step — patch the kit + a thin wireframe pass first, then hi-fi.

---

## 4. Brainstorm / action plan

**A. Fold into the Starter UI Kit prompt (before building it):**
- Define **Segment control** and **Chips** as two distinct components with the lead's rule written in (segment = content/section switch, single-select, no separate heading; chips = radio/multi selection inside a view). [#5, #11, #24]
- Add a **modal vs full-page rule**: forms with keyboards / heavy content → full-page; only light, quick choices → bottom sheet/action sheet. [#10, #25]
- **Activity card**: structured key–value metadata (Date / Start / Duration / Fee) rather than a dot-joined line. [#8]
- **Rating**: always pair the number with a star glyph. [#9]
- **Icons (Lucide)**: filter, settings-gear, back — each semantically correct. [#2, #21]
- **Empty state**: must include a primary CTA, not just copy. [#18]

**B. Wireframe v5.1 patch (thin, structural — keep it GO):**
- Add **verification result screen(s)** — success + failure. [#17]
- Split **phone verify** into enter-number → enter-SMS states; remove the duplicate step indicator; "Continue" disabled-until-valid. [#12, #13]
- Add **ID front → back** capture steps. [#16]
- Split **search** into active (recent/frequent) vs results states. [#7]
- Add **curated horizontal rails + "View all"** to Home; cap full cards. [#1]
- Give **My activities / create gate** empty states real CTAs; remove "Later"; move the "verification required" message onto the create page itself. [#18, #19, #20]
- Fix the **two-primary-buttons** screen. [#15]

**C. Clarify with the lead (4 quick questions):**
- #22 `Rejected`: do you want a stated rejection *reason* on this screen?
- #23 `Day-of`: which element is unclear?
- #27 `Chat`: confirm you mean own-message vs others-message bubble states.
- #28 `Rate`: should "good companion" be optional, and do you want a no-show toggle per member instead?

**Recommended next step:** update `07_UI_Kit/Starter_UI_Kit_Prompt.md` with the A items, then do the B patch on the wireframe, then start hi-fi. Send the 4 C questions to the lead in parallel.
