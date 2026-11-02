---
title: "Flash frames and whiteouts on a budget"
tags: [research, cinematography, transition, flash, accessibility, claude-campaign, track-j]
date: 2026-10-25
---

# Flash frames and whiteouts on a budget

**Purpose:** decide when a full-screen flash or whiteout is the right transition, and how to cap it so it respects the owner's "no blinding white" rule and basic photosensitivity caution.

## Mechanism (own words)

A whiteout floods the frame with light, then reveals a new state. It does three jobs:
- **Hides a cut** between incompatible spaces, such as a remote set back to the arena.
- **Marks the climax**, as in "the explosion".
- **Resets attention** before an aftermath.

Measured uses in the vault media:
- *Injustice 2 Flash super:* a full white frame at about 61.6 s is the **return gate**. The very next sampled frame (61.9 s) is the fight line with both fighters repositioned. One flash covers the jump from prehistory back to the arena.
- *Sukuna showcase (Roblox):* a 0.23 to 0.28 s white frame at 4.72 to 5.0 s ends the impact-frame flurry, followed by a red domain shot.
- *Asta Evo (Roblox):* the climax ends in a bright whiteout (10.5 to 12.1 s, about 1.6 s) fading into orange embers.
- *Marvel Rivals trailer:* a 0.33 s white frame at 9.5 s opens the hook, and a white logo card at 22.2 s closes it.

So flashes are short (under about 0.3 s) when used as gates, and long only as the climax image.

## SMASH budget
The owner explicitly forbade blinding white and heavy bloom. Translate flashes into **element-coloured, partial-intensity** versions:
- **Gate flash:** 2 to 4 frames. Use a ScreenGui frame in the hero's element colour at 0.35 to 0.6 opacity, not pure white at full opacity. Or use a ColorCorrection brightness bump of at most +0.3 (note 15).
- **Climax bloom-out:** at most 0.5 s rising to 0.7 opacity of a *tinted* colour, then cut to aftermath. Never a pure white field.
- **Count limit:** no more than 3 full-screen flashes in a 40-second cutscene, and never more than 3 in any 1-second window (photosensitivity caution).
- **Use flashes for return gates.** They're the cleanest way to hide repositioning on the way back to the fight line (note 30).

## Failure checklist
- [ ] A pure white full-opacity frame longer than 2 frames.
- [ ] A rapid strobe of flashes.
- [ ] Bloom raised to make flashes "glow".
- [ ] A flash covering the actual contact, so the hit is never seen.
- [ ] The gate flash leaves a UI frame visible after the cutscene (cleanup).

## Sources (what was read)
- Vault media sampled for this track: Injustice 2 Flash trailer ([sheet](Media/Injustice2%20Flash%20super%20frames%2050.5-62.5s.jpg)), Sukuna, Asta and Marvel Rivals sheets in [Media](Media).
- Owner preferences (no blinding white or heavy bloom; nothing blocks the screen).
- The photosensitivity cap is a general accessibility caution and wasn't checked against a specific Roblox policy.

## Evidence limits
Frames were sampled, so flash durations are bounded by the sample step for the official supers (±0.3 s).

## Next exercise
Replace one existing SMASH white flash with an element-tinted 3-frame gate and ask the owner if the transition still feels powerful.

Related: [Impact frames measured](15%20Impact%20frames%20measured%20and%20translated.md) · [Landing the super back on the fight line](30%20Landing%20the%20super%20back%20on%20the%20fight%20line.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [INDEX](INDEX.md)
