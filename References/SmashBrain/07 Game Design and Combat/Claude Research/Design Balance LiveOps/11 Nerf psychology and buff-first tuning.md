---
title: "Nerf psychology and buff-first tuning"
tags: [research, design, balance, tuning, community]
date: 2026-10-25
status: research-complete-implementation-false
---
# Nerf psychology and buff-first tuning

**Purpose.** Choose the direction and size of balance changes knowing how players react to them, so the right fix does not cause a community backlash or a dead hero.

## Mechanism
From Sirlin's balancing of Street Fighter HD Remix, Kongai and Yomi:
- **Players overreact to nerfs.** Take a move from 9/10 to 8/10 power and testers call it worthless and drop the character a tier, even when it is still too strong. First reactions to nerfs should be discounted; collect feedback again after players adapt.
- **Start uncertain moves too strong** (reported from Rob Pardo's GDC lecture). A too-weak move gets ignored, and later small buffs go unnoticed because players already wrote it off. A too-strong move gets attention, shows where the ceiling is, and can be trimmed. Sirlin did this with three characters, each of which was the best in the game at some point in testing.
- **Raise the bottom toward the top tier** rather than lowering the top ([09](09%20Why%20tier%20lists%20form%20and%20how%20to%20manage%20them.md)).

Heroes of the Storm devs add a pace rule: changing too many heroes at once makes it impossible to tell which change caused what, so batches stay moderate.

## Application to Smash Universe
Default policy proposal for SMASH:
1. **Buff first.** For a Bottom or Garbage tier hero, buff. For a slightly strong Top hero, often do nothing.
2. **Nerf only God tier and frustration sources.** When nerfing, pair it with a small compensation that keeps the hero's identity (Overwatch's Reinhardt example: change in the direction of the fantasy).
3. **New heroes launch slightly strong, never God tier.** Then trim in the first minor patch. This must not become paid power creep: if a new hero is pack-only and rare, launching strong looks like pay-to-win. Prefer launching new heroes as free trials or in bot-only rounds first ([28](28%20Power%20creep%20and%20the%20new-hero%20launch%20window.md)).
4. **Five to eight heroes changed per patch at most,** so effects stay readable.
5. **Re-poll a week after a nerf** before deciding it overshot.

The owner's own history fits this: the 0.6 s post-combo pause was "too short", 1.6 s was "too long", and 1.1 s was chosen. Small reversible steps converge.

## Failure checklist
- [ ] A nerf is reverted the next day because of complaints, before any play data.
- [ ] Twenty heroes change at once.
- [ ] A weak hero gets three tiny buffs nobody notices.
- [ ] A new paid hero launches far above the field.
- [ ] Nerfs strip a hero's signature move instead of trimming its numbers.

## Sources
- Sirlin, Part 3: Fairness (nerf overreaction, Pardo's "make it too powerful", adjusting tiers): https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness. Read in full.
- Blizzard Watch, Heroes of the Storm devs on balance changes: https://blizzardwatch.com/2018/05/16/heroes-storm-devs-explain-make-balance-changes (summary).
- Overwatch Director's Take (hero identity in changes): https://overwatch.blizzard.com/en-us/news/24107495 (summary).
- Local: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (post-combo pause history).

## Evidence limits
The 5-8 heroes per patch cap is a proposal derived from the HotS cause-and-effect point, not a published number.

## Next exercise
Write a one-paragraph "balance direction policy" for the owner to approve, using points 1-5.

Related: [Track L index](INDEX.md) · [25 Patch cadence](25%20Patch%20cadence%20hotfix%20minor%20and%20major.md) · [26 Patch notes](26%20Patch%20notes%20that%20explain%20intent.md) · [Design change records that preserve intent](../../Development%20Studies/Game%20design/Design%20change%20records%20that%20preserve%20intent.md)
