---
title: "VFX and camera readability conventions in the genre"
tags: [research, battlegrounds, genre, vfx, camera, readability, deep-dive]
date: 2026-10-25
---
# VFX and camera readability conventions in the genre

**Purpose.** Summarise how the genre signals threats and impacts with effects and camera, and where its habits clash with SMASH's taste rules. Read this before authoring combat VFX or camera shake.

## What the sources show, in my words
- **Effects are tells, not decoration.** HBG counterplay notes key off glowing fists and particles; JJS's Plant Guidance shows a spot only the caster can see "before an ability is used" (a deliberate private tell); True Cannon's held beam "now warns the enemy before firing" (V1.81.2), a patch that added a tell because a move was unfair.
- **Impact frames and flashes are common** (JJS has a setting to remove "screen flashes and impact frames"), as is camera shake (both JJS and HBG added toggles).
- **State outlines:** white outline for burst, white highlight on get-up invulnerability, aura colours for awakened players (TSB sells aura cosmetics; HBG VIP lets players recolour effects and killstreak colours).
- **Effects are budgeted:** JJS added "universal limits to visual effects" and hides other players' effects out of range in some modes.
- **Customisable effect colour (HBG VIP)** shows players like owning their colour, but it also means colour can't be the only threat signal.
- The vault's sampled-frame study of creator showcases found that broad effects read first by their enclosing arc, then the energy mass, then sparks, and that small bright signals survive best against muted environments.

## Where SMASH differs
SMASH's owner rules are stricter than the genre: no blinding white or heavy bloom, nothing that blocks the screen, colours match the element, craters clear fast, and all VFX are spatial non-mesh (particles, beams, trails, flipbooks) except Green Lantern constructs. Genre-style white impact frames and full-screen flashes are mostly out.

## Application to Smash Universe
- Use **tell-first VFX**: each ability's windup effect shows origin and direction (the vault's effect-phase rules: preparation, contact, dissipation).
- Replace genre white impact frames with a short **hitstop plus a coloured contact burst** at the actual contact point (Track A and D have the recipes).
- Camera shake: short, small, scaled by hit weight, and off-able.
- Never let player-chosen colours be the only tell; add shape or sound.

## Failure checklist
- [ ] A full-screen flash or white frame plays (owner rule).
- [ ] An ability's danger zone appears only after it has already hit.
- [ ] Ten players' effects together hide the attackers.
- [ ] Effects linger after the threat ended.
- [ ] A mesh is used for an effect outside the GL exception.

## Sources
- HBG Ultimate Mode (visual cues): https://heroes-battlegrounds.fandom.com/wiki/Ultimate_Mode ; HBG VIP (custom effect colour): https://heroes-battlegrounds.fandom.com/wiki/VIP
- JJS update log V1.81-V1.83 (warning added to a beam, private tell, VFX limits): https://jujutsu-shenanigans.fandom.com/wiki/Update_Log/V1.90_to_V1.81 , https://jujutsu-shenanigans.fandom.com/wiki/Update_Log
- JJS Settings (impact frames, screen shake): https://jujutsu-shenanigans.fandom.com/wiki/Settings
- TSB KJ update (auras): https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- Vault: [showcase visual observations](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/Battlegrounds%20showcase%20visual%20observations.md), [D Non-mesh VFX craft](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/INDEX.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Evidence limits
No footage viewed in this track; descriptions and one existing vault study.

## Next exercise
Pick one SMASH ability and write its tell ledger: origin, direction, time from tell to hit, and the colour, shape and sound used. Compare against D track's VFX checklist.

Related: [Track G index](INDEX.md) · [41 Animation readability](41%20Animation%20readability%20conventions.md) · [39 Settings](39%20Expected%20settings%20and%20accessibility%20toggles.md) · [35 Destruction budget](35%20Destruction%20spectacle%20and%20its%20budget.md)
