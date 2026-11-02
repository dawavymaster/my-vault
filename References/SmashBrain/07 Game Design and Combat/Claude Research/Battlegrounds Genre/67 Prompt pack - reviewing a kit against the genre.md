---
title: "Prompt pack: reviewing a kit or combat change against the genre"
tags: [research, battlegrounds, genre, prompt-pack, review, claude, checklist]
date: 2026-10-25
---
# Prompt pack: reviewing a kit or combat change against the genre

**Purpose.** A scored review that Claude or a reviewer runs on any SMASH combat proposal or implemented kit, so "does this feel like a battlegrounds game and obey our rules?" gets a repeatable answer. Read this when accepting a combat handoff.

## Review prompt
```
Review the attached SMASH combat proposal or kit (<NAME>). Read Track G notes 01, 61, 62, 63 and 65 and SmashBrain/99 Vault Administration/Rules/Owner preferences.md first.
Score each item 0 (missing or broken), 1 (partly), 2 (fully). For every score under 2, quote the exact part of the proposal and propose a fix. Separate "rule violations" (any one fails the review) from "genre-feel gaps".
Report what you actually inspected (document, config, footage at normal speed, stills). A design document can't pass items marked [motion]; those need captured motion.
```

## Scorecard (40 points; rule violations are pass/fail)
**Rule gates (any fail = reject)**
- G1 No stun or knockdown outside G.
- G2 Control loss inside caps (0.3 s M1, 0.35 s parry/grab; named exceptions only).
- G3 Q never damages; grapple and speedster Q rules intact.
- G4 No RMB ability.
- G5 VFX non-mesh (GL exception only); no blinding white or screen-blocking effects.
- G6 Approved locomotion untouched.

**Genre feel (2 points each)**
1. Every threat has a readable windup at combat distance. [motion]
2. Every option has a counter (block-beater, dodge, punish).
3. Blocking earns a punish or costs the attacker something.
4. Kit covers approach and block-beating roles.
5. Number table complete (startup, active, recovery hit/miss/block, cooldown, tag, armor).
6. A bread-and-butter combo exists and links inside 0.3 s hitstun. [motion]
7. Hit, block, parry, armor and whiff outcomes look and sound different. [motion]
8. State changes (armor, burst, wake-up) are visible to all players.
9. G startup is answerable (tell, dodge direction, interrupt rule).
10. Ganging in FFA is addressed or explicitly out of scope.
11. Spectacle has a budget (emitter counts, debris, duration) and settings respect it.
12. Mobile and gamepad inputs exist for every new input.
13. No copied text, names, music or assets from other games.
14. Balance changes record old and new values with a reason.
15. A test is defined that could prove the design wrong.
16. Owner-decision items are flagged, not assumed.
17. Hero identity: the kit couldn't be swapped onto another hero unchanged.
18. Damage: no non-G sequence kills from full health.
19. Bots can use the kit without exploiting it (and don't farm it).
20. Sources: each genre claim cites a Track G note and its evidence label.

**Bands:** 34-40 accept; 26-33 revise named items; below 26 redesign.

## Failure checklist
- [ ] A rule gate failed but the review still scored the proposal.
- [ ] [motion] items were passed from stills or code alone.
- [ ] The reviewer didn't say what was actually inspected.
- [ ] Scores were given without quoting the proposal.

## Sources
Built from Track G notes and [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md); acceptance wording follows the vault's [visual acceptance workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) and [F 30 pre-ship checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/30%20Pre-ship%20visual%20acceptance%20checklist.md).

## Evidence limits
The scorecard is untested; its weights are judgement.

## Next exercise
Score the current Spider-Man kit with this card (design items only, motion items marked unverified) and record the score in the Spider-Man hero note as a baseline.

Related: [Track G index](INDEX.md) · [66 Design prompt pack](66%20Prompt%20pack%20-%20designing%20genre-correct%20combat.md) · [62 Avoid](62%20What%20Smash%20Universe%20should%20avoid.md) · [F Prompting and review](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/INDEX.md)
