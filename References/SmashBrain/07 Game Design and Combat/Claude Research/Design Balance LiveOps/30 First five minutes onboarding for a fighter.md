---
title: "First five minutes onboarding for a fighter"
tags: [research, design, onboarding, ftue, retention]
date: 2026-10-25
status: research-complete-implementation-false
---
# First five minutes onboarding for a fighter

**Purpose.** Design SMASH's first session so a new player lands a hit, wins a moment and understands what to chase, within the window Roblox players give a new game.

## Mechanism
Roblox's design docs repeat one point: joining and leaving are nearly free, so the first minutes decide everything.
- **Design for Roblox**: long detailed tutorials bore players; keep tutorials visual; follow genre norms so experienced players need less explanation.
- **Onboarding**: success is measured by Day 1 retention and the onboarding funnel. Teach the essentials (controls and the core loop: what to do and why), get to the fun quickly (progression, social motivators, starter items), and leave players wanting more (short, mid and long goals; a deliberate moment of joy at the end).
- **Retention analytics**: aim to get users to the fun in five minutes or less; track each step's completion and fix the biggest drop-off.
- **Engagement**: avoid locking the fun behind a tutorial; give starter items and currency.

## Application to Smash Universe
Current path: loading screen (~6 s in a Studio test, [Public release](../../SMASH%20Systems/Public%20release.md)), Hall of Justice lobby, pick a hero, PLAY marks ready, 15 s countdown and 10 s map vote, round ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Match flow](../../SMASH%20Systems/Match%20flow.md)). A [Tutorial](../../SMASH%20Systems/Tutorial.md) note exists.

Target first-session timeline (proposal):

| Time | Moment | Purpose |
| --- | --- | --- |
| 0:00-0:15 | load, lobby, hero statues | "this is a superhero fighter" |
| 0:15-0:45 | pick a free Common, one-screen controls card (M1, block, parry, X/C/V, Q, G) | essentials only |
| 0:45-1:30 | first fight against bots or practice dummy that reacts | land hits, see a KO |
| 1:30-4:00 | first real round (late join allowed) | the core loop |
| 4:00-5:00 | results: Credits earned, first daily quest progress, pack preview | goals and a moment of joy |

Specific points:
- The first opponent should be beatable: easier bot personality for players with under N rounds ([32](32%20Bot%20difficulty%20through%20tokens%20and%20accuracy.md)).
- Teach parry *after* the player has been hit a few times, contextually ([31](31%20Contextual%20and%20timed%20hints%20for%20combat%20skills.md)).
- Show the first pack goal: starting Credits are 900 and a pack is 1,750, so after one round and a daily quest the player can see progress toward a pack.
- Don't show a paid offer on the very first load (Roblox Contextual purchases guidance).

## Failure checklist
- [ ] The player waits more than about 60 s before their first hit.
- [ ] Controls explained with a wall of text.
- [ ] First opponent is a veteran human with a Mythical.
- [ ] The results screen shows nothing to work toward.
- [ ] A starter pack pop-up interrupts the first session.

## Sources
- Roblox, Design for Roblox: https://create.roblox.com/docs/production/game-design/design-for-roblox. Read in full.
- Roblox, Onboarding: https://create.roblox.com/docs/production/game-design/onboarding. Read in full.
- Roblox, Retention (improve D1; five-minute target): https://create.roblox.com/docs/production/analytics/retention. Read in full.
- Roblox, Engagement: https://create.roblox.com/docs/production/analytics/engagement. Read in full.
- Roblox, Contextual purchases (no starter pack on first load): https://create.roblox.com/docs/production/game-design/contextual-purchases. Read in full.
- Local: [Tutorial](../../SMASH%20Systems/Tutorial.md), [Match flow](../../SMASH%20Systems/Match%20flow.md), [Economy shop and skins](../../SMASH%20Systems/Economy%20shop%20and%20skins.md).

## Evidence limits
The current tutorial's actual flow and the real time-to-first-hit were not measured in this session. Timeline values are targets, not observations.

## Next exercise
Time a fresh-account first session in a published test (with authorisation) from join to first landed hit and first KO; record against the table.

Related: [Track L index](INDEX.md) · [42 Funnels](42%20Funnels%20for%20onboarding%20shop%20and%20packs.md) · [37 First-play bounce](37%20Play-through%20rate%20and%20first-play%20bounce.md) · [Test onboarding through unassisted transfer](../../Studio%20Mastery/Player%20Experience%20and%20Production/07%20Test%20onboarding%20through%20unassisted%20transfer.md)
