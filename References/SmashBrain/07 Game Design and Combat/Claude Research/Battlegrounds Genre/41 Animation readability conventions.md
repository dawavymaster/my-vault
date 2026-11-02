---
title: "Animation readability conventions in the genre"
tags: [research, battlegrounds, genre, animation, readability, r6, deep-dive]
date: 2026-10-25
---
# Animation readability conventions in the genre

**Purpose.** Gather what the genre's sources say about how attacks and states must look, without duplicating Track A's R6 craft notes. Read this when reviewing a combat animation against "genre feel".

## What the sources show, in my words
Footage wasn't watched in this track, so this is built from how wikis and patch notes describe animations, plus the vault's existing sampled-frame study.
- **Each phase must be visible.** The JJS wiki describes moves by their windup ("winds their arm back", "charges cursed energy", "hand sign windup") because players dodge on the windup. HBG counterplay guides refer to visual cues ("when the attacker's fist glows", "when the attack releases glowing particles").
- **States have poses:** block is a "defensive stance" entered swiftly; counters show "a special stance"; Deepwoken's shaky block shows arms shaking and hands over the head; burst shows an outline.
- **Variants need distinct silhouettes:** uppercut versus downslam versus neutral 4th hit; air variants of abilities. TSB added an indicator for variants because players couldn't tell.
- **Developers reanimate, and players notice:** JJS logs list "reanimated Big Shoe", "added new animations for running and stabbing", "improved visuals" on many updates. HBG retouched finishers and redid ultimate animations.
- **Idle between fights:** a DevForum reviewer noted the transition from a fighting animation back to standing straight looked odd and suggested a combat idle.
- **Animation speed is felt:** wave-1 leads (Track A note 28) record community advice that fighting animations must be fast and that some motions should be near-instant.

## Application to Smash Universe
- Use Track A's frame-data notes and pose ledgers for the craft; this note only adds the genre checklist:
  1. Every ability windup must read at combat distance (6.5-11.5 zoom) within its first 0.1 s.
  2. Block, parry success, guard break (if added) and burst (if added) each need a unique pose or effect.
  3. The 4th M1 and any variant must differ in silhouette, not just VFX.
  4. A combat idle (brief) between strings and normal locomotion.
- Approved locomotion (BZ1 Movement Pack defaults, flying characters unchanged) is not touched by combat animation work.

## Failure checklist
- [ ] A windup only reads in close-up.
- [ ] Block and idle look the same from behind.
- [ ] Effects carry the windup tell while the body doesn't move.
- [ ] Combat work changes approved walk or run cycles.

## Sources
- JJS Vessel and Characters (windup descriptions): https://jujutsu-shenanigans.fandom.com/wiki/Vessel
- HBG Ultimate Mode (visual cues for dodging): https://heroes-battlegrounds.fandom.com/wiki/Ultimate_Mode
- JJS update log V1.82-V1.83 (reanimations): https://jujutsu-shenanigans.fandom.com/wiki/Update_Log/V1.90_to_V1.81
- TSB KJ update (variant indication, retouched finishers): https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- Deepwoken Combat page (shaky block pose): https://deepwoken.fandom.com/wiki/Posture
- DevForum lead (combat idle): https://devforum.roblox.com/t/1999076
- Vault: [A 28 battlegrounds leads](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/28%20Battlegrounds-genre%20conventions%20as%20leads.md), [showcase visual observations](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/Battlegrounds%20showcase%20visual%20observations.md)

## Evidence limits
No footage viewed in this track; descriptions of animations, not the animations.

## Next exercise
Using vault footage only, pick one TSB/JJS clip already in the Deep Archive and one SMASH ability; compare the first 0.1 s of windup at equal camera distance in a side-by-side contact sheet, following the reference-first workflow.

Related: [Track G index](INDEX.md) · [42 VFX readability](42%20VFX%20and%20camera%20readability%20conventions.md) · [A R6 combat animation](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/INDEX.md) · [B Acting and locomotion](../../../02%20R6%20Animation/Claude%20Research/Acting%20Locomotion%20Cinematic%20Motion/INDEX.md)
