---
title: "Mobile and console parity"
tags: [research, battlegrounds, genre, mobile, console, input, accessibility, deep-dive]
date: 2026-10-25
---
# Mobile and console parity

**Purpose.** Collect what the genre does so phone and controller players can compete, since every leader advertises "all devices". Read this before any HUD, button or input change.

## Mechanism, in my words
Every game in the comparison lists PC, mobile and console in its description. What they built to make that real:
- **Customisable touch layouts:** JJS lets mobile players move and resize every button, with "Lock Layout" and "Reset Layout" in a top-bar menu. HBG added draggable mobile buttons in its first update (v1.1) and saved positions later (v2.6). TSB's KJ update added pinch-to-resize per button and an on-screen shift-lock toggle.
- **Missing inputs are added explicitly:** HBG added the uppercut to mobile (v2.5) and to Xbox (v2.6) separately, which shows that "jump + hold" inputs don't translate automatically.
- **Console mappings:** JJS maps skills to shoulder buttons and triggers, the special and awakening to the d-pad, and adds lock-on ([37](37%20Lock-on%20shift%20lock%20and%20camera.md)).
- **UI scaling:** JJS has separate UI scaling and menu scaling sliders, and a toolbar offset.
- **Mobile QTEs:** JJS beam clashes move the button to a new spot after each press on mobile instead of asking for keyboard keys.
- **Tap targets for meters:** JJS and HBG let mobile players tap the awakening bar itself to activate.

## Application to Smash Universe
SMASH's tutorial already shows touch chips (ATTACK / BLOCK / DASH / ULT / MOVE 1-4) through Keybinds310.
- **Proposals:** (1) movable and resizable combat buttons with lock and reset; (2) tap the ultimate bar to activate G; (3) separate HUD and menu scale sliders; (4) an audit of every hold, double-tap or jump-combined input for touch and gamepad equivalents before it ships.
- Mobile performance matters for spectacle: pair this with the "reduce effects" setting ([39](39%20Expected%20settings%20and%20accessibility%20toggles.md)).

## Failure checklist
- [ ] A new input (hold, double press, jump + attack) has no touch equivalent.
- [ ] Touch buttons cover the character or the target.
- [ ] Layout changes don't save between sessions.
- [ ] A QTE asks mobile players for keyboard letters.

## Sources
- JJS Quality-of-Life tabs (screen layout, lock-on) and Settings (UI and menu scaling): https://jujutsu-shenanigans.fandom.com/wiki/Template:QoLTabs , https://jujutsu-shenanigans.fandom.com/wiki/Settings
- JJS Mechanics tab (mobile beam clash input): https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- HBG update log v1.1, v2.5, v2.6: https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- TSB KJ update notes (mobile customisation): https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- SMASH: [Tutorial](../../SMASH%20Systems/Tutorial.md), [Menus and UI](../../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md)

## Evidence limits
Feature lists only; no mobile playtest was done.

## Next exercise
Run SMASH in the Studio device emulator at a phone resolution and screenshot the combat HUD; mark every button that overlaps the character or the centre of the screen.

Related: [Track G index](INDEX.md) · [03 Controls matrix](03%20Matrix%20-%20controls%20and%20input%20layout.md) · [37 Lock-on](37%20Lock-on%20shift%20lock%20and%20camera.md) · [39 Settings](39%20Expected%20settings%20and%20accessibility%20toggles.md)
