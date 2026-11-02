---
title: Combat audio as gameplay information
tags: [research, audio, combat, mix, readability]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Combat audio as gameplay information

**Purpose:** set the rule every other note in this track follows. In a fighter, a sound exists first to tell a player something, and only second to sound impressive.

## Mechanism
Professional combat-audio teams write a short list of "pillars" before designing a single sound. Blizzard's Overwatch team (GDC 2016, Lawlor and Neumann) reportedly used five: hero voice-over that announces intent, a clean mix, sounds whose position can be pinpointed, sounds that carry gameplay information, and a learned stimulus-response (a cue heard often enough that the hand reacts before the brain names it). Every hero had its own footstep, so an experienced player knew *who* was around a corner, not just *that* someone was.

God of War Ragnarok's mix team pushed attacks aimed at the player forward in the mix and turned down threats aimed at companions. Mortal Kombat 1's team scaled each impact to the damage dealt and to the victim's visual reaction, so ear and eye report the same outcome.

The common idea: a cue has a **job** (warn, confirm, identify, place, close a state). If two cues have the same job they compete; if a cue has no job it is decoration and should lose every mix fight.

## Application to Smash Universe
Give every SMASH combat sound one job and write it next to the asset in the manifest ([65 Audio asset license ledger](65%20Audio%20asset%20license%20ledger.md)):

| Job | SMASH examples | Who must hear it |
|---|---|---|
| Warn | G ultimate start, enemy charge-up, grab wind-up | the threatened player most |
| Confirm | M1 contact, ability hit, block, parry | attacker and victim |
| Identify | hero footsteps/flight loop, signature whoosh | everyone nearby |
| Place | 3D emitters on the attacker, never on the camera | everyone nearby |
| Close a state | KO sting, round win, ultimate end | everyone |
| Decorate | debris tails, ambience, cloth | nobody strictly needs it |

Decorations get the lowest priority and the shortest tails ([13 Choke and cut-off rules](13%20Choke%20and%20cut-off%20rules.md)). Confirmations play only on server-confirmed contact, never on a predicted swing ([11 Audio sync](11%20Audio%20sync%20with%20hitstop%20and%20confirmation.md)). This also respects the owner's G-only stun/knockdown rule: only a G may *sound* like a knockdown.

## Failure checklist
- [ ] A cue has no written job.
- [ ] Two cues on the same event share a job (double confirmation).
- [ ] A decoration is louder than a warning.
- [ ] A hit sound plays on a whiff or before the server confirms.
- [ ] An X/C/V hit uses a knockdown-weight sound.
- [ ] A hero cannot be identified with eyes closed from its movement or signature sound.

## Sources
- [PCGamesN on the Overwatch GDC 2016 talk](https://pcgamesn.com/overwatch/overwatch-devs-on-creating-a-game-you-can-play-by-sound-and-announcing-dolby-atmos-support): read via fetch summary (pillars, threat points, per-hero footsteps, path-length occlusion).
- [GDC Vault: Overwatch - The Elusive Goal: Play by Sound](https://gdcvault.com/play/1023010/Overwatch-The-Elusive-Goal-Play): listing seen in search results; talk not watched.
- [A Sound Effect: God of War Ragnarok audio](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (threat focus, player-first priority).
- [A Sound Effect: Mortal Kombat 1 audio](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary (impact scaled to damage and reaction).
- Existing vault study: [Combat cue priority and masking](../../Development%20Studies/Audio/Combat%20cue%20priority%20and%20masking.md).

## Evidence limits
Pillars come from interview and press summaries; the Overwatch pillar wording was not read from the original slides. Nothing here was listened to in SMASH.

## Next exercise
Take ten current SMASH combat sound IDs (Cues135F, Sound135) and label each with one job. Any sound you cannot label is a removal candidate.

Related: [Index](INDEX.md) · [33 Threat-weighted mixing](33%20Threat-weighted%20mixing.md) · [04 Outcome vocabulary](04%20Outcome%20vocabulary%20hit%20whiff%20block%20parry.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
