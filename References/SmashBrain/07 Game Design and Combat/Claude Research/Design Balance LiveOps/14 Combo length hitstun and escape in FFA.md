---
title: "Combo length, hitstun and escape in FFA"
tags: [research, design, balance, combo, stun]
date: 2026-10-25
status: research-complete-implementation-false
---
# Combo length, hitstun and escape in FFA

**Purpose.** Set how long one player can keep another under control, which is the single biggest driver of "fun versus frustrating" in a battlegrounds fighter.

## Mechanism
Genre vocabulary (Infil glossary):
- **Infinite**: a loop that never ends unless someone errs.
- **Touch of death (TOD)**: a combo that kills from full health once started.
- **Damage scaling**: later hits in a combo do less.
- **Burst**: a once-per-round escape from a combo.
Modern fighting games mostly remove practical TODs and add scaling, because a single mistake ending a match removes decisions for both sides (Sirlin's checkmate idea).

## Application to Smash Universe
Current rules ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)) already define the control budget:
- M1 hitstun 0.3 s per hit, finisher on the 4th hit, then 1.1 s before the attacker can start again.
- X/C/V pulls and grabs freeze for at most 0.35 s (Spider-Man's X punch is the approved 0.6 s exception).
- Parry stun 0.35 s.
- Only G knocks down; no endless lock when attackers alternate.

Derived numbers to keep in view:
- A full single-attacker string controls the victim for roughly 4 x 0.3 s = 1.2 s plus finisher knockback.
- The worst FFA case is two or three attackers chaining. Without a shared budget, three attackers each with a 0.35 s grab and an M1 string could keep someone stunned for several seconds. The alternating-attacker rule exists for this; the proposed per-victim stun budget in [05](05%20Self-balancing%20failsafes%20in%20the%20combat%20system.md) generalises it.
- Suggested design target: no victim should spend more than about 2 s in a row unable to act from non-G sources, from any number of attackers.

Measure it: log the longest uninterrupted no-control interval per victim per round (server-side) and track the 95th percentile.

## Failure checklist
- [ ] Any non-G sequence controls a victim for longer than about 2 s.
- [ ] A grab ends with the grabber plus enough to start an M1 string that cannot be blocked.
- [ ] Knockback from the finisher sends the victim straight into another player's ability.
- [ ] Combo damage from full health to KO is possible without G.
- [ ] Bots chain with each other on one human (anti-dogpile failing).

## Sources
- Infil glossary, Infinite, Touch of Death, Damage Scaling, Burst, Hitstun: https://glossary.infil.net/
- Sirlin, Part 2 (checkmate situations): https://www.sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options.
- Local: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Track A 20 Knockback and knockdown](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/20%20Knockback%20knockdown%20and%20get-up.md).

## Evidence limits
The 2 s target is a proposal, not a measured player-comfort threshold. Multi-attacker durations are arithmetic, not observed.

## Next exercise
Specify the server-side "no-control interval" counter: which states count (StunnedUntil, grab freeze, cinematic victim), when it resets, and where it is logged.

Related: [Track L index](INDEX.md) · [02 Frame advantage](02%20Frame%20advantage%20as%20a%20design%20lever.md) · [05 Failsafes](05%20Self-balancing%20failsafes%20in%20the%20combat%20system.md) · [Skill depth without control denial](../../Development%20Studies/Game%20design/Skill%20depth%20without%20control%20denial.md)
