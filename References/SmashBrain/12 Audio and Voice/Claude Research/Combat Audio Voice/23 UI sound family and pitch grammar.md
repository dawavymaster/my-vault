---
title: UI sound family and pitch grammar
tags: [research, audio, ui, menus, feedback]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# UI sound family and pitch grammar

**Purpose:** define one coherent set of interface sounds for SMASH menus (shop, hero select, map vote, settings, pack reveal) that players understand without thinking.

## Mechanism
Players already carry a UI sound grammar from years of games and phones:
- **Rising pitch = yes / forward / success**; a two-note rise (a major third or a fifth upward) is the classic confirm.
- **Falling pitch = no / back / cancel**, usually softer and lower.
- **Flat, dull or slightly detuned tone = denied / error** (can't afford, locked).
- **A short neutral tick = navigation / tab change.**
- **Hover = near silent or nothing**, because it fires constantly.

Practitioner guides recommend building the whole family from **one patch or source**, varying only pitch and envelope, so the menu feels like one object. Audiokinetic's UI audio series describes buttons as modular events (press, release, and a "cancel" when the pointer slides off before release), and argues menus should let players recover from mistakes (cancel an accidental purchase) without punishment. Mortal Kombat 1 used organic recordings (wood, fire, metal) for UI instead of synthetic beeps to fit its world.

## Application to Smash Universe
SMASH's UI direction is Theme089 chrome with an Inked Steel skin (comic-ish but realistic-ish). The matching sound palette: **inked steel** - short metal taps, a tight latch click, a paper/ink flick, a soft brass ring for rewards. Avoid generic phone "bloops" that clash with the steel look.

| Event | Sound | Shape |
|---|---|---|
| Navigate / tab | small steel tick | flat, 40-80 ms |
| Confirm / select hero | latch click + rising two-note metal ping | rising, 120-250 ms |
| Back / close | soft lower tick, falling | falling, 80-150 ms |
| Error / locked / can't afford | dull double-thunk | flat or detuned, 150 ms |
| Ready (PLAY marks ready) | firmer latch + small brass ring | rising, 300 ms |
| Map vote cast | ink stamp | percussive, 100 ms |
| Countdown ticks (15 s) | quiet tick per second, last 3 brighter | 50 ms each |
| Purchase complete | see [25 Reward and shop sounds](25%20Reward%20and%20shop%20sounds%20without%20manipulation.md) | |

UI sounds are 2D, routed to a UI group with its own fader so players can lower them ([31 Mix bus hierarchy](31%20Mix%20bus%20hierarchy%20for%20SMASH.md)).

## Failure checklist
- [ ] Hover sounds on every element.
- [ ] Confirm and back sound alike.
- [ ] UI family mixes sources (one synth bloop, one metal clang, one cartoon pop).
- [ ] Error sound harsh or loud (it fires when players are already annoyed).
- [ ] UI sounds play during matches where the M menu is blocked (owner: no M menu during a match).

## Sources
- [Violet Recording: How to design UI sounds](https://violetrecording.com/how-to-design-ui-sounds/): read via fetch (rising confirm, falling cancel, one patch).
- [Audiokinetic: Approaching UI audio from a UI design perspective, part 2](https://www.audiokinetic.com/en/approaching-ui-audio-ui-design-perspective-2): search-result summary only (fetch blocked): modular press/release/cancel, tolerance.
- [bugnet: UI sound design for indie games](https://bugnet.io/blog/ui-sound-design-for-indie-games): search-result summary only (fetch returned a blog index); lead.
- [A Sound Effect: Mortal Kombat 1](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary (organic UI materials).
- Vault: [UI direction - Inked Steel](../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md).

## Evidence limits
Pitch grammar is convention, not a standard. The Inked Steel palette is an adaptation proposal.

## Next exercise
Make a one-page UI sound sheet: event, source, pitch shape, duration, peak level. Audition all of them back to back; any sound that stands out as from a "different game" gets replaced.

Related: [Index](INDEX.md) · [24 UI levels and durations](24%20UI%20sound%20levels%20durations%20and%20tactility.md) · [25 Reward and shop sounds](25%20Reward%20and%20shop%20sounds%20without%20manipulation.md) · [UI style guide](../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md)
