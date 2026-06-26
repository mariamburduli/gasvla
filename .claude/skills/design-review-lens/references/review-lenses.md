# Review lenses — worked examples from the lead's real review

This catalog is the evidence base for the skill. Each lens lists **what he looks for**, **why he
cares**, **what trips the comment**, and **paraphrased real comments** from his review of a mobile
app (an activity-discovery product). Read these to calibrate the *voice* — notice how often he
opens with a question, names the principle, and hands over a concrete better pattern. The examples
are paraphrased from the original (Georgian) into English; keep that conversational, mentoring tone.

## Contents
1. Components & systems
2. Flows & states completeness
3. Right control for the interaction
4. Information architecture & content volume
5. Clarity of data
6. Spacing as hierarchy + tokens
7. Containment & craft
8. Affordance & iconography
9. Feedback & error patterns
10. No dead-ends & no-op actions
11. Accessibility & responsive (320px)
12. Redundancy
13. Real content to test perception
14. Push to explore & propose better

---

## 1. Components & systems
**Looks for:** repeated/near-identical elements that should be one component with variants; missing
states; a bespoke element where a component already exists.
**Why:** a design that isn't a system won't stay consistent and will rot at scale. A component
without its states is an unfinished component.
**Triggers:** two things that look the same but aren't one instance; an interactive element with
only a default state; three buttons that are really one button with a swapped icon.
**Real comments:**
- "These should live under one component."
- "There are three icon-buttons here — it should really be one, and you swap the icon."
- "Is this an icon-button or a checkbox? A checkbox has its own states; an icon-button has its own
  states. Either make one with a Style property (Outline / Fill), or separate primary/secondary
  icon-buttons, each with its states."
- "Navigation should also be one component with different states."
- "This should be one component — and it's missing states."

## 2. Flows & states completeness
**Looks for:** a flow missing intermediate or terminal states. He mentally walks the flow and finds
the gap.
**Why:** users hit the unhappy paths. A flow without its success/failure/loading/empty states isn't
designed, it's sketched.
**Triggers:** a multi-input step crammed onto one screen; a process with no confirmation/result
screen; a two-sided thing (ID front/back) shown as one.
**Real comments:**
- "These are two different states — you enter the phone number, then the SMS-code fields appear. You
  don't want them on one screen. Step 1 = enter mobile & send; 1.2 = enter SMS code; then move to
  step 2."
- "Photographing an ID is always two parts — front, then back — so these are separate steps."
- "After I finish the steps, I'm missing a result page: 'You registered successfully' or 'It
  didn't work'."

## 3. Right control for the interaction
**Looks for:** the control matching the interaction model — segmented control vs chips vs tabs vs
checkbox vs toggle; action sheet vs full-page modal.
**Why:** the wrong control miscommunicates how the thing behaves and how many choices are allowed.
**Triggers:** a chip group used where the whole content swaps (should be a segmented control), or a
segmented control used for independent multi-select (should be chips); a content-heavy form in an
action sheet that a keyboard will swallow.
**Real comments:**
- "Is this a segmented control or chips? If it's a segment, you don't need the 'Type' title — the
  thing it switches sits right at the top. If it's chips, each is independently selectable, a
  radio-type choice that something in the section depends on. You use a segment when the *content*
  changes."
- "I'd move these into a full-page modal — there's too much information for an action sheet, and
  once the keyboard comes up the user sees almost nothing."

## 4. Information architecture & content volume
**Looks for:** the right surface and the right *amount* on it; long flat lists that should be
sectioned so more is visible; extraneous information.
**Why:** density and structure decide how much a user grasps in one viewport, and how fast.
**Triggers:** a "home" that's just one long list; data fields that don't earn their place.
**Real comments:**
- "'Discover' is the replacement for the main page — shouldn't you break it into sections? Like you
  had before, in horizontal scrolls. You've got categories up top, but you can *also* group by
  section: 'This week', 'Popular', 'Few spots left', each with a View-all — so the user sees a lot
  of information in one viewport. When you build the UI, show at most ~2 activities on the main
  page."
- "GEO/RUS is a bit of extra information here. Just the name — plus verification info and the rating
  (4.6) if you want — and move the languages into the profile."

## 5. Clarity of data
**Looks for:** information a user can parse at a glance; labeled fields over dense combined strings;
numbers that carry their unit/symbol.
**Why:** a riddle of concatenated values raises cognitive load and erodes trust.
**Triggers:** "tomorrow · 10:00 · 3h · free" as one run-on; a bare "4.6" with no ★.
**Real comments:**
- "These texts are a bit murky. Since it's about activities, show it better: Date — tomorrow; Start
  — 10:00; Duration — 3 hours; Price — free. 'tomorrow-10:00-3h-free' is confusing."
- "4.9 should at least have a star next to it, because otherwise it's confusing what 4.6 means."

## 6. Spacing as hierarchy + tokens
**Looks for:** gaps that encode grouping (label→content tight, between-groups wide, sections
widest); every gap bound to a spacing variable; values on the scale.
**Why:** uniform spacing means nothing reads as grouped — the designer hasn't told the eye what
belongs together. Off-grid values are usually mistakes.
**Triggers:** a flat 16px between everything; a stray 14px; content jammed against the nav;
unbalanced gaps.
**Real comments:**
- "Type (select) / Location (select) etc. — everything is 16px, so it isn't grouped. If it's
  [title + select], make the gap before the next group 24/32; or if the title is a label, make it
  8 so it groups correctly with its field."
- "You've got a 14px gap here — did you actually add 14 to your variables, or did it just slip in?"
- "The padding-top is way too tight against the top nav."
- "I'd balance these gaps a bit more."

## 7. Containment & craft
**Looks for:** content staying inside its container; paired sizes that match; clean alignment.
**Why:** overflow and mismatched sizes read as carelessness and break at other data lengths.
**Triggers:** a rating spilling out of its row; text bleeding past a button edge; a "+N" chip a
different height than the avatars it sits with.
**Real comments:**
- "The rating has spilled out of its container."
- "Drop in the images — and the +8 should be the same height as the avatars."

## 8. Affordance & iconography
**Looks for:** icons that are legible *for their action*; not reusing an icon that already means
something else.
**Why:** an unrecognizable or overloaded icon makes a standard action feel like a guess.
**Triggers:** a filter icon nobody reads as "filter"; a hamburger used for settings.
**Real comments:**
- "The filter icon isn't readable as filtering."
- "If this is Settings, give it the proper icon — a burger menu means something different."

## 9. Feedback & error patterns
**Looks for:** one consistent Feedback component with statuses (info/success/warning/error);
field-level errors via Helper text, banners for form/screen-level; the error shown at the right
level; different things not made to look alike.
**Why:** inconsistent, ad-hoc feedback is the fastest way to make an app feel untrustworthy.
**Triggers:** a one-off note that's really a feedback message; a single-field error shown as a big
banner; a rating that visually resembles a feedback note.
**Real comments:**
- "If we don't know which field is wrong, redden both; if it's only the password, tell the user in
  the password's Helper text. The Input component should have Helper text."
- "This is also a Feedback component — just like 'email or password is incorrect', and like the
  'your history isn't shown to others' note. Make one consistent Feedback component with proper
  statuses and use it in the right places."
- "If it's only the description's error, you don't need a Feedback component — the Textarea itself
  should support Helper text. Re-research your inputs."
- "The rating and the Feedback component look too much alike."

## 10. No dead-ends & no-op actions
**Looks for:** a way forward from every failure; controls that actually do something; empty states
that teach; destructive/close controls not placed where a thumb lands by accident.
**Why:** dead-ends and no-op buttons drop users; an accidental close destroys their context.
**Triggers:** a rejection screen with nowhere to go; a "later" button that shows nothing; a
prominent action with no behavior; a "close" in the most tappable spot.
**Real comments:**
- "'Later' — what does it mean? If they haven't verified, you show them nothing anyway, so this
  button isn't needed; Back is enough."
- "There's a button missing here — you tell them 'browse Discover', so it needs an action that
  actually takes them there."
- "Why couldn't they get in?" (on a rejection state — is there a reason, and a way forward?)
- "'Back to list' — I'd lift that up as a Back button. This spot is the most reachable, so the user
  might hit it by accident and close the map."

## 11. Accessibility & responsive (320px)
**Looks for:** AA contrast; survival at 320px without text truncating or vanishing; tap targets
≥44px; sane minimum font sizes; a concrete fix offered.
**Why:** "looks fine on my artboard" isn't shipping-ready; real devices and real users are smaller
and more varied.
**Triggers:** text-only buttons on light fills; tight side-by-side controls; long strings in fixed
widths.
**Real comments:**
- "These buttons won't pass the accessibility check, and they'll break at 320px. Either use a small
  button with a smaller font, or lay them out vertically."
- "I'd want a different solution here — the text is hard to read; test it at 320, and on
  accessibility the text won't even show."

## 12. Redundancy
**Looks for:** two signals for the same state.
**Why:** duplicated indicators add clutter and can drift out of sync.
**Triggers:** a "1/3" label *and* a dots stepper; a status said twice.
**Real comments:**
- "'Step 1/3' is already a step indicator, and then there are dots below — that's two indicators in
  two places with no link between them. Group them, or drop one."

## 13. Real content to test perception
**Looks for:** real images/maps/text used to judge legibility and whether a size/height works.
**Why:** gray placeholders hide the exact problems (contrast over a photo, a too-short map) the
review is supposed to catch.
**Triggers:** placeholder boxes where readability or perceived size actually matters.
**Real comments:**
- "Insert the images."
- "Drop in a map — see how readable this text is over a real background, with no plain backdrop."
- "Put in a real map so you can see how perceivable it is at this height. Isn't it a bit short —
  should it be taller?"

## 14. Push to explore & propose better
**Looks for:** for rich or known-hard patterns, whether this is the first-okay solution or the best
one; an invitation to research and bring options.
**Why:** the bar for the hard, high-visibility patterns is "excellent", not "functional". This is
the mentor move — it grows the designer.
**Triggers:** a step indicator that's just dots; a profile/dashboard that's merely adequate; a
multi-target form that could be steps or sections.
**Real comments:**
- "Think of a better solution here — research it, and propose something better to me."
- "Research the step indicators; you can do more."
- "Here you're rating three things (organizer, activity, …): either split it into steps or break it
  into clear sections."

---

## Meta-notes on his style (apply throughout)

- **He leads with questions.** Roughly a third of his comments are questions, not verdicts: "Is
  this a segment or chips?", "Why couldn't they get in?", "What does 'later' mean?", "Did you add
  14 to your variables, or did it slip?". The question makes the designer reason — reach for it
  when intent is unclear or when the lesson matters more than the fix.
- **He names the principle, then hands over the pattern.** Almost never "make this 24px" alone;
  it's "these are separate groups, so they should breathe → 24/32, bound to a variable."
- **He separates registers.** Hard bugs ("the rating spilled out", "you're missing the result
  page") are stated flatly; craft suggestions are softened ("I'd balance…"); and the hard patterns
  get an open invitation ("research, you can do more").
- **He thinks in systems and flows, not pixels.** Most comments zoom out from the element to the
  component, the state, the flow, or the token behind it. When in doubt, ask "what's the *system*
  behind this element, and is it consistent and complete?"
