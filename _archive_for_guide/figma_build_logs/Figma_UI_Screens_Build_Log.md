# Figma "UI · Screens" — Hi-Fi build log

> Source of truth: `ui_screens.html` (69 screens, F1–F11, native 390×844). Target: Figma file
> `YD52gh0Ej1Vv3HZGwcbMZH`, NEW page **UI · Screens**. Account: burdulimariami4@gmail.com.
> Method: native assembly from the existing kit (page **UI Kit · Components** `200:954`, master `309:1222`)
> — component INSTANCES + file-level VARIABLES. NOT html.to.design (owner-consent-only, owner asleep).
> Started 2026-06-22 (autonomous overnight run).

## Ground truth established (Phase 0)
- whoami ✓ burdulimariami4@gmail.com ("mariami burduli", Pro team).
- Figma file pages BEFORE: only `396:54 Wireframes` + `200:954 UI Kit · Components`.
  → **No "UI · Screens" page** (creating it) · **no separate "Foundations" page** (variables are file-level, usable).
- Kit state: `Figma_UIKit_Final_Audit.md` (06-22 03:15) declares UI-kit phase COMPLETE — consolidated,
  variable-bound, auto-layout, property-driven. Supersedes older "awaiting sign-off" memory.
- figma-use skill: official skill/resource NOT available in this env (`server does not support resources`).
  Proceeding per the prompt's embedded HARD RULES (faithful condensation) + verified-by-screenshot.

## use_figma gotchas confirmed
- Throw ⇒ FULL rollback. Write calls must not throw. Read calls CAN throw to exfiltrate JSON (`throw 'DUMP::'+...`).
- `figma.currentPage=` forbidden ⇒ `await figma.setCurrentPageAsync(page)`.
- No normal return output; verify via get_metadata / get_screenshot.

## Kit component node IDs (sets unless noted)
Button 568:2146 (Style{Primary,Secondary,Dashed,Danger}×State{Default,Pressed,Disabled}) ·
IconButton 592:1975 (Style{Plain,Bordered,Solid}×State) · Input/Text 586:1864 · Input/Select 586:1865 ·
Input/Textarea 586:1866 · OptionList 587:1882 · Search 260:1012 (State{Default,Focus}) · OTP 587:1864 ·
Stepper 587:1871 · Chip/Category 260:1067 (State{Default,Selected,Disabled}) · Chip/Filter 260:1074 ·
Segmented 262:1067 (Options{2,3}) · Toggle 261:1036 (State{Off,On-brand,On-women,Disabled}) ·
Tag 260:1029 (Variant{group,open}) · StatusBadge 260:1039 (Variant{pending,confirmed,rejected,closeout}) ·
Badge/Women 260:1040 · Badge/Verified 260:1046 · Radio 578:1858 · Rating 578:1837 · StepDots 578:1859 ·
Avatar 261:1080 (Size{26,40,46}×Ring{Off,On}) · AvatarStack 261:1081 · status-bar 546:2522 ·
EventCard 561:1957 (Type{Group,Open,Full}) · ListCard 267:1094 (Variant{pending,confirmed,rejected}) ·
Note 265:1069 (Variant{brand,safe,center}) · Statebox 265:1083 (Variant{success,neutral}) ·
Skeleton 579:1852 · Toast 604:1930 · Tabs 265:1090 · SectionHeader 265:1091 · PersonRow 267:1095 ·
KVStrip 579:1857 · SettingRow 580:1876 · Review 580:1883 · StatCard 604:1935 ·
ChatBubble 265:1102 (Variant{them,me}) · MapPin 265:1111 (Variant{brand,alt}) ·
TabBar 269:1312 (Active{1..5}) · TopNav 269:1337 (Config{back-title-sos,plain-menu,back-title}) ·
FooterCTA 270:1231 · ChatBar 270:1235 · BottomSheet 270:1242 · Icons 252:954.. (Icon/<name>, ~57).

## Key variables (file-level, bind by name)
Text/{Primary,Secondary,Muted,Brand} · Primary/{Default,Pressed,On,Ink,Soft} ·
Surface/{Page,Card,Sunken,Raised} (NB: HTML --screen has no exact var → use Surface/Card or add Surface/Screen) ·
Border/{Default,Strong,Subtle,Focus} · Negative/{Default,Pressed,On} · Positive/{Default,Ink,Soft} ·
Warning/{Default,Ink,Soft} · Women/{Default,Ink,Soft} · Info/{Default,Soft} · Rating/Default ·
Space 8/12/16 · radius 12/14/18/24 · full(99999) · Elevation 1/2/3 · type styles Title/Screen,Body/Default,Body/Meta,Label/Section,Action/Button,Badge/Tag.

## Screen inventory (69) & status  — legend: ⬜ todo · 🔧 building · 📸 built-unverified · ✅ verified
### F1 აღმოჩენა & ძიება (11)
⬜ home ⬜ home-filtered ⬜ home-empty ⬜ home-loading ⬜ home-offline ⬜ filter ⬜ search ⬜ search-results ⬜ search-empty ⬜ map ⬜ map-denied
### F2 აქტივობის დეტალები (5)  ⬜ a-activity ⬜ b-activity-open ⬜ b-activity-group ⬜ c-activity ⬜ activity-full
### F3 ხალხი & ნდობა (5)  ⬜ a-attendees ⬜ member ⬜ report ⬜ report-reason ⬜ report-sent
### F4 ავტორიზაცია (5)  ⬜ a-wall ⬜ login ⬜ login-error ⬜ signup ⬜ signup-success
### F5 ვერიფიკაცია (10)  ⬜ v1-phone ⬜ v1-sms ⬜ v1-error ⬜ v2-selfie ⬜ v2-processing ⬜ v2-error ⬜ v3-id-front ⬜ v3-back ⬜ verify-success ⬜ verify-fail
### F6 join→status→day-of→rate (8)  ⬜ cover ⬜ c-myact ⬜ waiting ⬜ rejected ⬜ confirmed ⬜ activity-joined ⬜ cancelled ⬜ rate
### F7 ორგანიზება (9)  ⬜ create ⬜ rate-host ⬜ c-myact-host ⬜ b-create-gate ⬜ create-gate-closeout ⬜ create-error ⬜ published ⬜ manage ⬜ manage-after
### F8 ჩატები (4)  ⬜ chats ⬜ chats-empty ⬜ chat ⬜ chat-closed
### F9 შეტყობინებები (2)  ⬜ notifications ⬜ notifications-lite
### F10 პროფილი & პარამეტრები (4)  ⬜ profile ⬜ b-profile ⬜ settings ⬜ signout-confirm
### F11 უსაფრთხოება (6)  ⬜ sos-confirm ⬜ sos-active ⬜ sos-fail ⬜ share-plan ⬜ share-plan-sent ⬜ block-confirm

## Kit fixes applied (log every one)
- (none yet)

## Progress notes (newest last)
- Phase 0 grounding complete; page creation + discovery in progress.
