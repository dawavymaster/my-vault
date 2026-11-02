---
title: "Perfect block, parry and counter moves compared"
tags: [research, battlegrounds, genre, parry, perfect-block, counter, deep-dive]
date: 2026-10-25
---
# Perfect block, parry and counter moves compared

**Purpose.** Separate three timed-defense ideas the genre mixes up, so SMASH picks the right one for each situation. Read this before tuning the parry window or adding a counter move.

## The three ideas, in my words
| Idea | Input | Risk if mistimed | Reward | Genre example |
|---|---|---|---|---|
| **Perfect block / just defend** | Press block just before the hit | Low: you still block normally | Small: less damage, sometimes required to stop special moves | TSB "critical/perfect block"; JJS moves that "can only be perfect-blocked" |
| **Parry** | A dedicated timing press | Medium: a whiffed parry has a cooldown or leaves you exposed | Large: attacker stunned, your defense refreshed | Deepwoken parry: tap F, 1.2 s cooldown, success resets the cooldown and grants 0.3 s auto-parry |
| **Counter move** | A character ability with a stance window | High: a missed counter is a long whiff with cooldown | Largest: i-frames plus an automatic strike, often disabling the attacker's escape | JJS Manji Kick (0.6 s window, 20 s cooldown), Mahoraga's Parry, TSB Hero Hunter's Prey's Peril |

The glossary frames the trade-off well: a just-defend-style input is safer than a parry because a miss still blocks, so the reward is smaller. Games balance risk against reward rather than giving one option everything.

## How SMASH maps today
SMASH's parry happens on block timing (0.18 s window) and stuns the attacker for 0.35 s. A miss still blocks. That is a **perfect block with parry-sized rewards**, which is generous: low risk, high reward.

## Application to Smash Universe
- Keep it; it is owner-approved and players already learn it in the tutorial. But be aware it is the safest defense in the genre comparison, so attackers need tools that beat it: grabs (0.35 s cap), unblockable abilities with clear tells, and feints ([28](28%20Feints%20and%20cancels.md)).
- **Proposal to test:** a short parry lockout after a successful parry (e.g. 0.5 s before another parry can trigger), so alternating attackers in FFA can't be parried endlessly by one player, and to stop auto-parry exploits. Note: a DevForum lead describes servers giving a short-lived parry flag after pressing block to prevent auto-parry; SMASH should verify its parry window is server-checked.
- Reserve true counter moves (stance plus automatic strike) for a few heroes whose identity fits (Daredevil, Captain America, Black Panther), with attack-type restrictions ([17](17%20Counter%20moves%20and%20attack-type%20tables.md)).

## Failure checklist
- [ ] Holding block with a macro gets perfect-block results (the window is checked only on the client).
- [ ] Parry beats every move in the game.
- [ ] A counter move's window is longer than the typical move's startup, making it a safe "press and wait".
- [ ] Parry stun on the attacker exceeds 0.35 s.

## Sources
- JJS combat and mechanics tabs (perfect block, counters table): https://jujutsu-shenanigans.fandom.com/wiki/Template:CombatTabs , https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS Vessel page (Manji Kick stats): https://jujutsu-shenanigans.fandom.com/wiki/Vessel
- TSB guide (critical/perfect block) and Hero Hunter (Prey's Peril): https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/ , https://the-strongest-battlegrounds.fandom.com/wiki/Hero_Hunter
- Deepwoken Combat page (parry): https://deepwoken.fandom.com/wiki/Posture
- Glossary: Parry, Just Defend, Reversal: https://glossary.infil.net/
- DevForum lead (server parry flag): thread "Parry system wont work?" https://devforum.roblox.com/t/1857247 (seen as a search summary only)
- SMASH: [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md), [Tutorial](../../SMASH%20Systems/Tutorial.md)

## Evidence limits
SMASH's parry implementation wasn't read for this note; the server-check point is a risk to verify, not a found bug.

## Next exercise
Read-only audit: find where `ParryWindow 0.18` is evaluated and confirm the decision is made on the server with the server's timestamps. Record the answer in [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md).

Related: [Track G index](INDEX.md) · [05 Defense matrix](05%20Matrix%20-%20defense%20options.md) · [15 Block](15%20Block%20-%20frontal%20guard%20and%20its%20costs.md) · [17 Counter tables](17%20Counter%20moves%20and%20attack-type%20tables.md)
