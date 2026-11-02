---
title: Audio design document for SMASH
tags: [research, audio, design-document, pillars, production]
date: 2026-10-25
status: proposal
implementation: false
---

# Audio design document for SMASH

**Purpose:** propose SMASH's audio pillars and a feature-document format, so all future audio work (Claude or helpers) aims at the same target.

## Mechanism
A Sound Effect's guide to audio design documents recommends: 3-5 **audio pillars** in evocative language that the whole team relates to; an **audio target** (a reference collage, a post-scored video or a small prototype) because showing beats describing; and one short **feature document** per system, each with a name, a vision statement (emotional goal), technical design with goals and parameters, and event design (create, play, stop, destroy events), plus optional references. Mix rules should be defined early by an owner, not fixed at the end.

## Proposed SMASH audio pillars
1. **Every hit tells the truth.** Sound reports the confirmed outcome and its weight; nothing sounds bigger or smaller than it is (tiers matched to hitstop; G-only knockdown sounds).
2. **Heroes are heard before they are seen.** Each hero's movement and signature cue identifies them.
3. **Clear in the crowd.** In a 12-player brawl the sounds that matter to *you* are in focus; decoration yields.
4. **Big moments earn their size.** Ultimates get contrast (silence, ducking, aftermath), not just volume.
5. **Easy on the ears.** No obnoxious, harsh or repetitive sounds; measured loudness; works on a phone.

## Proposed audio target
A 60-second post-scored capture of one SMASH fight (owner-recorded gameplay) with a reference sound pass: M1 strings, a block, a parry, one X/C/V, one G activation, a KO and the handback. Every future change is compared against it.

## Feature document template
```
Feature: <name>  (e.g. "M1 combat audio")
Vision: <one sentence of feeling>
Pillars served: <1-5>
Events: create / play / stop / destroy, with the game event that triggers each
Categories and buses: <from the bus tree>
Assets: <ledger groups and variant counts>
Parameters: <tier, material, intensity, threat score>
Rules: <chokes, caps, cooldowns, ducks>
Failure checks: <from the relevant notes>
Evidence: <what was listened to, on which devices, measured numbers>
```

## Application to Smash Universe
Write feature documents in this order: M1 combat audio, hero identity (per hero, using [R2](R2%20Hero%20sound%20identity%20template.md)), gameplay VO system, ultimate audio, music states, UI audio, mix and loudness. Store them under the hero/system notes they touch, per the vault's record-every-change rule.

## Failure checklist
- [ ] Pillars written but not used to judge changes.
- [ ] No audio target (debates by adjectives).
- [ ] Feature documents without event design (lifecycle bugs).
- [ ] Mix rules decided after assets exist.

## Sources
- [A Sound Effect: Game audio design document](https://www.asoundeffect.com/game-audio-design-document/): read via fetch summary.
- [A Sound Effect: Game audio mixing demystified](https://www.asoundeffect.com/game-audio-mixing-demystified/): read via fetch summary.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
Pillars are a proposal pending owner approval.

## Next exercise
Show the five pillars to the owner and ask him to rank them; rewrite the lowest-ranked one in his words.

Related: [Index](INDEX.md) · [C1 Combat mix checklist](C1%20Combat%20mix%20checklist.md) · [P1 Claude audio prompt pack](P1%20Claude%20audio%20prompt%20pack.md) · [31 Mix bus hierarchy](31%20Mix%20bus%20hierarchy%20for%20SMASH.md)
