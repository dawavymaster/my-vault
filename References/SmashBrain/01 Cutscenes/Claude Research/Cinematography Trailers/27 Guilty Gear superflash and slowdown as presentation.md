---
title: "Guilty Gear superflash and slowdown as presentation"
tags: [research, cinematography, super-move, guilty-gear, timing, claude-campaign, track-j]
date: 2026-10-25
---

# Guilty Gear superflash and slowdown as presentation

**Purpose:** use Guilty Gear Strive's documented timing systems (superflash freezes, Roman Cancel slowdowns, wall break) as precise models for SMASH's activation and time-manipulation camera beats.

## Mechanism (own words, from community frame data)

Dustloop is the community wiki where players record frame data. These values are community measurements, not Arc System Works documentation.
- **Superflash / super freeze.** When an Overdrive (super) starts, the game freezes while the character poses or a cut-in plays. Inputs are buffered during the freeze. Dustloop notes Overdrives are therefore easy to *react* to and not good surprise attacks. The freeze is a readability device that tells the opponent.
- **Roman Cancel freezes** (a meter-spending cancel) have exact lengths: Blue 20 frames, Red 25, Purple 20, Yellow 12 (at 60 fps, 0.20 to 0.42 s).
- **Roman Cancel slowdown:** after the shockwave the *opponent* is slowed. With no cancel, Blue slows 59 frames, Red 39, Purple 19 and Yellow 10. Slowdown ends on hit or block. That's a "slow motion for one character" presentation that also has a gameplay function.
- **Burst hitstop:** Gold Burst 16 frames, Blue Burst 15.
- **Wall Break** (Wikipedia): a corner combo breaks the wall and triggers a stage transition. Spectacle is tied to a gameplay event, and the camera follows both fighters into a new area.
- **Art direction** (director Akira Katano, Invenglobal interview): the Overdrive presentation focused on facial acting and combining several emotions into one action, and Strive continued Xrd's "artist intention" philosophy. That philosophy means deliberately authored, non-physical choices over simulation.

## Translation to Smash Universe
- **Activation freeze budget:** 12 to 25 frames (0.2 to 0.42 s) of freeze plus pose at ultimate start, matching GG's freeze range. During it, every player in the arena sees a world-space flash in the hero's colour, which is SMASH's equivalent of telling the opponent.
- **Asymmetric slow motion:** for time-manipulation heroes (Doctor Strange's Eye of Agamotto, Flash), slow *only the victim and environment* while the hero moves at full speed. The camera follows the hero at normal speed. GG's Roman Cancel slowdown shows the readability of a one-sided slowdown: viewers instantly read who controls time.
- **Stage transition on a big hit:** Wall Break suggests an ultimate can physically break through an arena landmark into a new space. SMASH Destruction and CineSet can stage this. Keep the owner's "craters and cracks clear fast".

## Failure checklist
- [ ] Activation with no freeze or signal, so other players don't know what happened.
- [ ] Freeze over about 0.5 s on activation (it drags).
- [ ] Asymmetric slow motion where the hero is also slowed (the power fantasy is lost).
- [ ] Stage transition that leaves permanent damage in the live arena.

## Sources (what was read)
- Dustloop Wiki, "GGST/Mechanics" (super freeze, Roman Cancel freeze and slowdown tables, burst hitstop): https://www.dustloop.com/w/GGST/Mechanics (community wiki, first 100,000 characters read).
- Wikipedia "Guilty Gear Strive" (Wall Break stage transitions): https://en.wikipedia.org/wiki/Guilty_Gear_Strive (secondary).
- Invenglobal interview with Akira Katano: https://www.invenglobal.com/lol/articles/14229/exclusive-a-glance-into-guilty-gear-strives-art-with-director-akira-katano (press interview).

## Evidence limits
No Strive footage in the vault was measured. The Overdrive camera shot structure could not be analysed (the Unreal Engine developer interview returned 403, and the GDC PDF host refused the connection).

## Next exercise
Prototype asymmetric slow motion: victim animations at AdjustSpeed 0.25 and the hero at 1.0 for 1 s. Check readability from the cutscene camera and from a bystander's gameplay camera.

Related: [Speed ramps](09%20Speed%20ramps%20and%20time%20remapping%20at%20runtime.md) · [Hitstop freeze and held camera frames](19%20Hitstop%20freeze%20and%20held%20camera%20frames.md) · [Doctor Strange shot list](62%2040-second%20shot%20list%20Doctor%20Strange%20Eye%20of%20Agamotto.md) · [INDEX](INDEX.md)
