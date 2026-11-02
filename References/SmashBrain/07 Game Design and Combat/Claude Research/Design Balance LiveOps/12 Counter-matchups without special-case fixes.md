---
title: "Counter-matchups without special-case fixes"
tags: [research, design, balance, matchup]
date: 2026-10-25
status: research-complete-implementation-false
---
# Counter-matchups without special-case fixes

**Purpose.** Fix a hero that is fine overall but hopeless against one or two specific heroes, without hidden rules that break player intuition.

## Mechanism
Sirlin's Guile example: Guile sat in a respectable second tier, yet lost badly to Vega and Dhalsim. Because a fighting-game character is locked in before the match, being hard-countered is a real fairness problem, even when overall tier is fine. His fix changed a hitbox so one interaction (Dhalsim's low punch versus Guile's projectile) traded instead of winning cleanly, which barely affected other matchups. He warns against the "cop-out": special-case code such as extra health only in that matchup, or a giant unit-versus-unit damage table. Those feel artificial and make the game unpredictable.

Smash's tier analysis echoes this: one bad matchup rarely moves a character's tier, but a bad matchup against a very common top character does.

## Application to Smash Universe
In six-player FFA a hard counter matters less than in 1v1 (you rarely fight only your counter). It matters more in:
- **Duels** ([Duels](../../SMASH%20Systems/Duels.md)), the 2D Injustice mode, currently staff-only;
- **2v2** when released;
- **FFA against a very popular hero**: if half the lobby picks the same hero, its counters matter.

Approach:
1. Identify interactions, not heroes: which move beats which move with no answer?
2. Fix the interaction (hitbox, projectile priority, block property), not health or damage multipliers per opponent.
3. Keep "type" rules universal: if projectiles can be blocked, all can; if grabs beat block, all do.
4. Avoid per-hero exceptions in code such as `if attacker == "Superman" and target == "Batman"`.

## Failure checklist
- [ ] A matchup is fixed with an invisible per-pair damage multiplier.
- [ ] A projectile class ignores block for one hero only, with no visual cue.
- [ ] A counter matchup is ignored because overall stats look average.
- [ ] A fix to one interaction silently changes a dozen others (regression not checked).

## Sources
- Sirlin, Part 3: Fairness (counter matches; avoiding cop-out special cases): https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness. Read in full.
- SmashWiki, Tier list (matchup spread section): https://www.ssbwiki.com/Tier_list.
- Infil glossary, Matchup and Counterpick: https://glossary.infil.net/
- Local: [Duels](../../SMASH%20Systems/Duels.md).

## Evidence limits
No SMASH matchup data exists. FFA reduces matchup importance, but by how much has not been measured.

## Next exercise
Once 2v2 or Duels open, log pairwise results for the top ten picked heroes and list any pair above a 65/35 split.

Related: [Track L index](INDEX.md) · [04 Yomi layers](04%20Yomi%20layers%20and%20counters%20for%20every%20threat.md) · [17 Roster math](17%20Roster%20size%20and%20matchup%20math.md) · [Review ability footprints](../../Studio%20Mastery/Player%20Experience%20and%20Production/58%20Review%20ability%20footprints%20and%20environment%20openings%20as%20one%20encounter%20contract.md)
