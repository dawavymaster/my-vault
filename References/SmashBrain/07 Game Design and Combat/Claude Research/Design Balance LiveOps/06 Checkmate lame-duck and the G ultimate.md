---
title: "Checkmate, lame-duck and the G ultimate"
tags: [research, design, balance, ultimate, pacing]
date: 2026-10-25
status: research-complete-implementation-false
---
# Checkmate, lame-duck and the G ultimate

**Purpose.** Decide what an ultimate is allowed to do to a round, so cinematic G moves feel huge without leaving victims thinking "nothing I could have done".

## Mechanism
Sirlin names two end-states:
- **Checkmate situation**: one player has effectively won before the game is over (a guaranteed corner loop). It can be acceptable if reaching it was very hard, but it removes choices for both sides during it.
- **Lame-duck situation**: the same, stretched out in time. The real climax happens mid-match and the remaining time is a dull formality. Marvel vs Capcom 2's last-character endgame is his example; MvC3 added X-Factor (stronger the fewer characters you have left) partly to fix it.

He reports Rob Pardo's GDC point (Blizzard) that "super weapons" feel bad unless they carry visible weaknesses. StarCraft's nuke shows a red targeting dot, announces itself and depends on a ghost unit that can be killed, so the victim always has a response window.

## Application to Smash Universe
The G ultimate is SMASH's super weapon: a full cinematic, and by owner rule the **only** source of knockdown or long stun. Apply Pardo's test:
- **Warning**: the charge state should be readable on the attacker (HUD meter for self, a visible aura or audio sting for others) so opponents can play around a full meter.
- **Response window**: the trigger should have a short, avoidable start (dodge, Q dash, break line of sight) before the cinematic locks in. Once locked, the cinematic is a checkmate by design, so the entry must be fair.
- **Cost**: a missed G should cost the full charge.
- **No lame duck**: rounds are 5:00 (owner 2026-10-24). In FFA, a far-ahead leader mostly creates a lame duck for the field. Consider showing the leader on the minimap or giving a small KO bonus for defeating the leader (see [13](13%20Comeback%20mechanics%20without%20resentment.md)).
- Victims of cinematics keep their rig until the finisher ends ([Arena AI](../../SMASH%20Systems/Arena%20AI.md)), so the cinematic length itself is downtime for the victim. Keep G cinematics short in play even if the trailer version is long.

## Failure checklist
- [ ] A G can be triggered instantly from neutral with no avoidable start.
- [ ] Ultimate charge builds so fast that several Gs land per life.
- [ ] Victims sit in a cinematic longer than the respawn wait.
- [ ] One player's early lead makes the remaining minutes meaningless for others.
- [ ] Knockdowns appear from non-G sources (breaks an owner rule).

## Sources
- Sirlin, Part 2: Viable Options (checkmate and lame-duck situations, Pardo on super weapons, X-Factor): https://www.sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options. Read in full.
- Infil glossary, X-Factor, Touch of Death: https://glossary.infil.net/
- Local: [Ultimates and cutscenes system](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md).

## Evidence limits
Pardo's talk is reported through Sirlin, not watched. Current G charge rates and trigger windows were not measured.

## Next exercise
Time five existing G cinematics from trigger to victim control returning; compare each to the respawn delay and list any that are longer.

Related: [Track L index](INDEX.md) · [13 Comeback mechanics](13%20Comeback%20mechanics%20without%20resentment.md) · [03 Risk and reward](03%20Risk%20and%20reward%20ledger%20for%20every%20move.md) · [Make a setback preserve a useful next decision](../../Studio%20Mastery/Player%20Experience%20and%20Production/30%20Make%20a%20setback%20preserve%20a%20useful%20next%20decision.md)
