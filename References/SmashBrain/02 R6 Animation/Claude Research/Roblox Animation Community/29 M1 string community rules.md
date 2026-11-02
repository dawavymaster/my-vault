---
title: "M1 string community rules"
tags: [research, animation, roblox, combat, m1, combo, track-h, claude-campaign]
date: 2026-10-25
---

# M1 string community rules

**Purpose:** distil what Roblox combat-animation critiques and tutorials say about punch strings, and map it to SMASH's M1 rules.

## What the community says (own words, leads)

| Source | Rule |
|---|---|
| 1044234 critique of a triple combo | Needs anticipation, the combo "comes out of nowhere"; transitions between hits were awkward (the uppercut began like a straight punch; poor transition into the kick); a critic redrew it as a better version |
| 1044234, author's reply | "A fight animation is fast, not slow." A critic had to watch at 0.25× to understand it. Both are right: strikes fast, anticipation and transitions readable |
| 1053791 | Third punch looked stiff; legs did not look planted |
| 1057538 | After the last hit, return to the original stance so the next animation starts cleanly |
| 1523778 | A single big swing looks odd while moving; inside a combo it would read well |
| 2460670 | An axe combo built to play over walking/running had legs and lower torso left to locomotion; a custom loop restarted the combo from a variable point |
| YouTube dyNbP_kV4qs (2022 combo tutorial chapters) | Punch, hook, uppercut, kick, spin kick taught as separate arcs; "spread out the frames"; "a good trick to make your kick better" |
| YouTube WZyvOpIiaYE (137k views) | "Smooth looking and powerful punches" with Moon; description only |

## Rules adopted for SMASH (proposal)

1. **Each hit owns a distinct arc** (straight, hook, uppercut, kick) so the player can count hits ([A16](../R6%20Combat%20Animation/16%20Whole-arm%20lever%20arcs%20for%20punches.md)).
2. **The end pose of hit n is the start of hit n+1's anticipation** ([chaining note](30%20Chaining%20hits%20-%20end%20pose%20becomes%20next%20anticipation.md)).
3. **Strike 3-6 frames at 60 fps; anticipation at least twice the strike.** Wave-1's timing-contrast rule.
4. **Moving strings are upper-body clips** (shoulders, neck, RootJoint yaw ≤20°) at Action2 over Movement ([per-joint priority](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md)); standing strings may key hips for weight.
5. **Final hit returns to stance** inside its recovery, then the owner's **1.1 s post-string pause** (2026-10-25) holds a readable recovery pose, not a frozen T-pose.
6. **Legs planted** on standing hits: hip counter-rotation for every torso turn ([C4](C4%20Critique%20pattern%20-%20sliding%20feet%20and%20floating.md)).
7. **Short M1 stuns are owner-approved exceptions**; knockdown remains G-only, so the M1 finisher's victim reaction must stay a stagger, not a knockdown.

## Failure checklist

- [ ] Two consecutive hits share the same arc.
- [ ] Hit n ends in a pose unrelated to hit n+1's start (a pop or a long fade).
- [ ] Final hit ends mid-air with no return to stance.
- [ ] Moving string keys the legs.
- [ ] Finisher implies a knockdown.

## Sources and what was read

- DevForum critiques (leads): 1044234, 1053791, 1057538, 1523778, 2460670 (https://devforum.roblox.com/t/ID). First posts and all replies read; videos not watched.
- YouTube descriptions/chapters: https://www.youtube.com/watch?v=dyNbP_kV4qs and https://www.youtube.com/watch?v=WZyvOpIiaYE. Read; not watched.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (1.1 s pause), [L1 jab chain](../R6%20Combat%20Animation/L1%20Pose%20ledger%20-%20jab%20chain.md).

## Evidence limits

All community items are opinions about unseen videos.

## Next exercise

Review SMASH's current M1 string for each of the seven rules and log violations with timestamps.

Related: [Track H index](INDEX.md) · [Four-hit string recipe](R3%20Recipe%20-%20four-hit%20string%20with%20return%20to%20stance.md) · [A25 combo strings](../R6%20Combat%20Animation/25%20Combo%20strings%20and%20repetition%20control.md) · [Graph state machines](21%20Animation%20Graph%20state%20machines%20for%20combo%20flow.md)
