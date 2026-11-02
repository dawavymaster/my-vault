---
title: "Comeback mechanics without resentment"
tags: [research, design, balance, comeback]
date: 2026-10-25
status: research-complete-implementation-false
---
# Comeback mechanics without resentment

**Purpose.** Keep losing players engaged with a real chance to recover, without making winners feel robbed or making losing on purpose a strategy.

## Mechanism
A comeback mechanic is any system that helps the losing side more than the winning side (Infil glossary). Examples:
- **Smash Bros. Rage**: attacks launch farther as the attacker's own damage rises. In Smash 4 the multiplier went up to 1.15x between 35% and 150%; Ultimate cut the maximum to 1.1x and removed it from fixed-knockback moves, because some heroes could land absurdly early KOs at high rage. SmashWiki also notes Rage helps the leader too, since a less-damaged player's finishers stay weaker.
- **Marvel vs Capcom 3 X-Factor**: once per match, stronger the fewer team members you have left.
- **Tekken Rage**: small damage boost and a special move at low health.

Common failure: a strong comeback rewards the loser so much that the earlier lead stops mattering, or turns into an exploit.

## Application to Smash Universe
SMASH is round-based FFA with respawns (5:00 rounds), so comebacks are about **round score**, not one life. Options, from mildest to strongest:
1. **Faster ultimate charge while behind on round KOs.** Mild, uses an existing system. Must stay modest because G is the only knockdown.
2. **Leader visibility**: mark the current leader on the HUD so others can focus them. Social comeback; no stat changes.
3. **Leader bounty**: a small extra Credit or score reward for KOing the round leader (watch the kingmaking issue in [07](07%20Local%20versus%20global%20balance%20in%20FFA.md)).
4. **Respawn grace**: the existing 2.5 s spawn protection prevents spawn camping, which is the most resented "anti-comeback".
Avoid: damage or defence boosts tied to low health that are invisible, since they make results feel random.

Any comeback system should be visible (a HUD tag or effect), modest (single-digit percent where numeric), and capped.

## Failure checklist
- [ ] Losing deliberately (dying early to charge G) becomes optimal.
- [ ] The comeback effect is hidden, so players blame luck or hitboxes.
- [ ] The leader cannot escape a whole-lobby focus, so leading feels bad.
- [ ] A comeback boost stacks with other boosts into a one-shot.
- [ ] Bots exploit the comeback rule better than humans.

## Sources
- SmashWiki, Rage (formulas and the Ultimate nerf): https://www.ssbwiki.com/Rage. Read in full.
- Infil glossary, Comeback Mechanic, X-Factor, Rage: https://glossary.infil.net/
- Sirlin, Part 2 (lame-duck endings and X-Factor): https://www.sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options.
- Local: [Match flow](../../SMASH%20Systems/Match%20flow.md), [Ultimates and cutscenes system](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md).

## Evidence limits
Rage numbers are community-measured values quoted on SmashWiki, not official Nintendo documentation. SMASH options are untested proposals.

## Next exercise
Simulate, on paper, a round where one player has 6 KOs at 2:30 and others 0-2, under options 1-3, and judge whether the remaining time stays meaningful.

Related: [Track L index](INDEX.md) · [06 Checkmate and lame-duck](06%20Checkmate%20lame-duck%20and%20the%20G%20ultimate.md) · [33 Rubber-banding](33%20Rubber-banding%20and%20adaptive%20difficulty.md) · [Make a setback preserve a useful next decision](../../Studio%20Mastery/Player%20Experience%20and%20Production/30%20Make%20a%20setback%20preserve%20a%20useful%20next%20decision.md)
