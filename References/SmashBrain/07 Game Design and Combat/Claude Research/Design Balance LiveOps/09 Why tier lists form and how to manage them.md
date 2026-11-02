---
title: "Why tier lists form and how to manage them"
tags: [research, design, balance, tier-list]
date: 2026-10-25
status: research-complete-implementation-false
---
# Why tier lists form and how to manage them

**Purpose.** Accept that players will rank SMASH heroes, and use that ranking as a balancing tool instead of fighting it.

## Mechanism
**Why they form.** SmashWiki's tier-list page lists the forces:
- the overall metagame (what strategies are common);
- each character's own depth of options;
- the matchup spread, weighted by matchups against the strongest characters;
- tournament results.
Even with deliberate balancing, tiers exist because many interacting variables cannot be watched at once, and players discover strategies developers never foresaw. Lists go stale after patches and can be self-fulfilling.

**How to manage them.** Sirlin's method from Street Fighter HD Remix, Kongai and Yomi:
1. Ask testers for tiers, not a numbered ranking. A ranking hides gaps; tiers show them.
2. Use five buckets: **God** (should be empty: forced pick), Top, Middle, Bottom, **Garbage** (should be empty: unplayable).
3. Empty God tier first, then Garbage tier.
4. Then **compress**: make the gap between best and worst small. Same names can stay at the bottom; the game still improves if the gap shrinks.
5. Treat the current top tier as the target power level. Raise the bottom toward it rather than lowering everyone.
6. Let testers see each other's lists; debate surfaces hidden knowledge.

## Application to Smash Universe
- Run a monthly staff and trusted-player tier poll using the five buckets for released heroes. A simple form or Discord poll is enough.
- Pair the poll with data ([18](18%20Win%20rate%20and%20pick%20rate%20analogues%20for%20FFA.md)). Disagreement between poll and data is itself information ([10](10%20Perceived%20power%20versus%20measured%20power.md)).
- Bots are a cheap extra signal: run bot-only rounds (owner already has automatic bot-only rounds) and rank heroes by bot placement. Bot skill is uniform, so this mostly reflects kit strength, not player skill, with the caveat that bots may play some kits badly.
- Rarity: a Mythical in God tier is the worst case, because power then looks purchasable. Check rarity against tiers every poll.

## Failure checklist
- [ ] Testers asked to rank 60 heroes 1 to 60.
- [ ] A God-tier hero survives more than one patch.
- [ ] Everyone is nerfed toward the bottom instead of raising the bottom.
- [ ] Tier polls are only from the owner and friends, never real players.
- [ ] Mythical or Legendary heroes cluster in the top tiers.

## Sources
- Sirlin, Part 3: Fairness (tier list method, God and Garbage tiers, compressing tiers): https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness. Read in full.
- SmashWiki, Tier list (how tier lists are calculated; existence of tiers): https://www.ssbwiki.com/Tier_list. Relevant sections read.
- Infil glossary, Tier List, Top Tier: https://glossary.infil.net/
- Local: [Arena AI](../../SMASH%20Systems/Arena%20AI.md).

## Evidence limits
Bot-only ranking as a kit-strength signal is an original proposal and depends on bots using kits competently, which has not been checked hero by hero.

## Next exercise
Draft the five-bucket poll form with the 60 released heroes and a free-text "why" field per God or Garbage vote.

Related: [Track L index](INDEX.md) · [11 Nerf psychology](11%20Nerf%20psychology%20and%20buff-first%20tuning.md) · [29 Rarity](29%20Rarity%20is%20a%20collection%20tier%20not%20a%20power%20tier.md) · [27 Spreadsheet](27%20Balance%20spreadsheet%20template.md)
