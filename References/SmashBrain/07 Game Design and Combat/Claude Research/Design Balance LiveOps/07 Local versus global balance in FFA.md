---
title: "Local versus global balance in FFA"
tags: [research, design, balance, ffa, multiplayer]
date: 2026-10-25
status: research-complete-implementation-false
---
# Local versus global balance in FFA

**Purpose.** Separate "this fight felt unfair" from "this hero is unfair", and add the FFA-specific problems (third parties, kill stealing, dogpiles) that 1v1 balance theory skips.

## Mechanism
Sirlin's distinction:
- **Global balance** is the overall chance of winning from a given starting choice. This must be fair.
- **Local balance** is a particular moment. It does not need to be fair. Two Zealots beating eight Zerglings is fine if Protoss and Zerg are fair overall.

FFA adds effects absent from 1v1:
- **Third-party punishment**: any long commitment exposes you to everyone else.
- **Kill stealing**: the last hit takes the credit while someone else did the work.
- **Dogpiling**: several players focus one target, which can produce stun loops no single attacker could.
- **Kingmaking**: a losing player's choices decide which of two others wins.
- **Turtling**: waiting while others fight can be the best strategy, and boring.

## Application to Smash Universe
SMASH's public mode is FFA only (six slots filled with bots, [Public release](../../SMASH%20Systems/Public%20release.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)). Rules of thumb:
- Judge heroes on **global** FFA results (placement, KO share, survival time), not on clips of one lopsided exchange.
- **Assists**: TAB already lists vanquishes *and* assists (owner 2026-10-11). Give assists a scoring role (Credits or ultimate charge) so kill stealing hurts less.
- **Dogpile protection** is a global failsafe: the alternating-attacker rule plus the proposed per-victim stun budget in [05](05%20Self-balancing%20failsafes%20in%20the%20combat%20system.md). Bots already use anti-dogpile scoring.
- **Anti-turtle**: rewards for round completion need 45 s of participation ([Match flow](../../SMASH%20Systems/Match%20flow.md)). Consider a damage-dealt or engagement condition rather than time alone, so idling to the end is not optimal.
- **Kingmaking** is mostly acceptable in casual FFA; avoid systems that turn a hopeless player into a pure spoiler (for example, huge bounties on the leader that only one player can claim).

## Failure checklist
- [ ] A hero is nerfed because of one viral clip of a dogpile.
- [ ] Assists earn nothing, so supportive heroes look useless in KO data.
- [ ] Standing at the edge until two others fight is the winning plan.
- [ ] A long channel is strong in 1v1 tests but suicidal in six-player rounds (test in real FFA, not duels).
- [ ] Bots all target the same human (anti-dogpile disabled).

## Sources
- Sirlin, Part 2: Viable Options (local vs global balance): https://www.sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options. Read in full.
- Local: [Match flow](../../SMASH%20Systems/Match%20flow.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Public release](../../SMASH%20Systems/Public%20release.md).

## Evidence limits
The FFA effects listed are general multiplayer design knowledge synthesised for this note, not from a single cited FFA study. No SMASH assist or turtling data exists yet.

## Next exercise
Add "assist" and "time spent within 30 studs of an enemy" to the telemetry plan in [22](22%20Balance%20telemetry%20with%20AnalyticsService.md) and decide how each would be shown in results.

Related: [Track L index](INDEX.md) · [01 Balance definition](01%20Balance%20means%20viable%20options%20and%20fair%20starting%20picks.md) · [18 FFA metrics](18%20Win%20rate%20and%20pick%20rate%20analogues%20for%20FFA.md) · [Participation and contribution rewards](../../Development%20Studies/Game%20design/Participation%20and%20contribution%20rewards.md)
