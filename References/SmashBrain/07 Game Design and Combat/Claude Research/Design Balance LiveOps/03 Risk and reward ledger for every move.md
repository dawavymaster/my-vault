---
title: "Risk and reward ledger for every move"
tags: [research, design, balance, risk-reward]
date: 2026-10-25
status: research-complete-implementation-false
---
# Risk and reward ledger for every move

**Purpose.** Give each SMASH move a short ledger of what it costs to try and what it pays when it works, so tuning changes one side on purpose instead of nudging numbers blindly.

## Mechanism
Sakurai's *Creating Games* episodes, as reported, frame good play around risk against reward: a more dangerous choice should pay more. His Space Invaders example (going for valuable targets while the threat closes in) and the Kid Icarus Uprising difficulty cauldron (bet more for better rewards, with automatic easing after losses) both show it. In fighting games the idea becomes concrete:
- **Risk** = startup (time the opponent can interrupt), recovery on whiff, minus on block, cooldown spent, position given up, exposure to other players.
- **Reward** = damage, follow-up, stun, knockback, space gained, ultimate charge, information.

A healthy kit has a spread: cheap low-reward pokes, middle options, and a few expensive high-reward commitments. Problems appear when a move has high reward *and* low risk, or when its risk is invisible to the opponent (no tell, so no counter).

## Application to Smash Universe
Ledger columns per move (they also live in the [spreadsheet](27%20Balance%20spreadsheet%20template.md)):

| Field | M1 1-3 | M1 4 finisher | Typical X/C/V | G ultimate |
| --- | --- | --- | --- | --- |
| Startup tell | short | short | readable wind-up | cinematic trigger |
| Whiff cost | small | medium | cooldown lost (cooldowns +20% per owner) | charge lost |
| Block cost | slightly minus | punishable | depends on type colour | n/a |
| Reward | builds the string | knockback, string ends | damage, pull/grab capped at 0.35 s | knockdown, the only one |
| Exposure to others in FFA | low | medium | high for long animations | protected by the cinematic |

Rules for SMASH:
- The longer an ability locks its user in place, the more it exposes them to third parties in six-player FFA. Long channels need armour or lower commitment, not both removed.
- Ability card colours already label shape: blue ranged, red close, green hold-and-release. Green holds should reward the hold with more power, because holding is visible risk.
- Spider-Man's X punch exception (about 0.6 s carry and pin, approved 2026-10-24) is high reward. Its risk must come from a readable wind-up and a long whiff recovery.
- Cooldowns should start on use, not on hit, so whiffing costs something.

## Failure checklist
- [ ] The move with the best damage also has the fastest startup.
- [ ] A long channel cannot be interrupted and is immune to third parties.
- [ ] Whiffing costs nothing because the cooldown starts only on hit.
- [ ] The opponent cannot see the risk (no wind-up, no audio cue), so there is no counterplay.
- [ ] A move was made slower to add risk, but its VFX hides the timing, so it still reads as unfair.

## Sources
- Destructoid on Sakurai's channel, including the Risk and Reward (Space Invaders) episode: https://www.destructoid.com/sakurai-youtube-success-points-to-him-living-his-best-life/ (secondary report; the video was not watched).
- Nintendo Wire on the Kid Icarus Uprising cauldron episode: https://nintendowire.com/news/2022/11/23/sakurai-discusses-kid-icarus-uprising-difficulty-slider-idly-wonders-if-game-will-get-console-port/ (secondary).
- Infil glossary entries Unsafe, Safe, Punish: https://glossary.infil.net/
- Local: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (cooldowns +20%, colour types, Spider-Man X exception).

## Evidence limits
The Sakurai material is second-hand reporting, not verified from the videos. No SMASH move has been ledgered yet.

## Next exercise
Fill the ledger for Spider-Man's four abilities and M1 string. Flag any row where reward is high and every risk field says "low".

Related: [Track L index](INDEX.md) · [02 Frame advantage](02%20Frame%20advantage%20as%20a%20design%20lever.md) · [04 Yomi layers](04%20Yomi%20layers%20and%20counters%20for%20every%20threat.md) · [Make counterplay visible](../../Studio%20Mastery/Player%20Experience%20and%20Production/02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md)
