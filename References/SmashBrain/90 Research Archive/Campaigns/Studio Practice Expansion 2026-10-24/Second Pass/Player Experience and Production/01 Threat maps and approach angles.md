---
title: Threat maps and approach angles
date: 2026-10-24
tags: [smash, studio-methods, combat, spacing, affordances]
type: applied-study
source_mode: primary-article-text
implementation: false
---

# Threat maps and approach angles

This is an original SMASH design exercise grounded by the historical professional discussion in [Riot's 2XKO balance article](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/). Its bounded factual capsule is in [Sources](SOURCES.md). The proposed measurements below are not Riot measurements, current Roblox guarantees, or changes to the live game. The problem is specific: a move can look fair directly in front of an opponent while making an implausibly broad promise from the side, above, or beside cover.

Build a threat map before tuning damage. Give the move an intent sentence: a short forward strike should dominate a narrow approaching lane after a readable commitment. Draw its useful space in plan view, then record vertical assumptions separately. Avoid describing everything as one radius. Reach, width, turn allowance, travel, elevation, and obstruction are different design variables. A spectacular cone of light does not establish that every illuminated surface belongs to the damaging volume. Document which visible element makes the actual contact promise.

The authoring packet should contain a reference pose, the attacker origin convention, intended facing, startup cue, active interval, and recovery destination. Add a small set of observer positions: frontal, diagonal, perpendicular, behind, elevated, and partly obscured. At each position ask what an unfamiliar defender should predict before activation. This is a perception hypothesis, not a statement about actual player understanding. A reviewer must be able to say which observation would disprove it. For example, if the shoulder points one way but the attack can rotate freely afterward, the anticipation may not communicate commitment.

For a hypothetical Wolverine lunge, start with an opponent just outside standing claw reach. Compare straight approach with a diagonal interception. The interesting decision is whether Wolverine commits to the lane early enough for a sidestep to matter. It is not automatically better to make the lunge home perfectly. Prepare three proposed variants: narrow fixed commitment, limited steering during anticipation, and broader sweep with a larger visible preparation. Keep damage unchanged during this comparison. Otherwise reviewers may prefer the harder-hitting variant without learning anything about its spatial honesty.

Use pairwise scenarios rather than an enormous grid immediately. Begin with the normal case, then add the condition most likely to break the promise: a wall corner, a small height difference, or a second opponent crossing the lane. For each test record requested move, facing at commitment, target location, cue visible to the defender, expected legal contact, and observed outcome. Until runtime inspection is performed, the outcome column stays untested. A source screenshot or written proposal cannot fill that column. Preserve the approved movement system, including BZ1 walking and running and unchanged fliers; an attack study is not permission to replace locomotion.

Common failure signatures identify different fixes. Repeated side hits with an honest forward pose suggest geometry or turn-policy mismatch. Correct hits that feel too wide may need a clearer attack silhouette or camera framing. Misses at small height differences may reveal an unstated vertical contract. An effect clipping through a wall can imply reach even when collision is correct. Do not solve all four by enlarging the hit volume. Ask whether the shape, facing rules, visual explanation, or environmental interaction is responsible, and change one family at a time.

Pass the review only when every selected approach angle has a written prediction and the visual explanation agrees with the intended rule. A second reviewer should mark ambiguous views without being told which variant the author prefers. Fail if the author relies on invisible exceptions, uses camera shake to hide disagreement, or declares the entire move balanced from one frontal duel. A good result may deliberately leave a side weakness; that weakness is part of the hero's identity. Record the weakest readable view so later cosmetic or camera changes can revisit it.

**Claude production prompt:** Define the move's spatial promise before generating effects. Give me three competing explanations for any unfair-looking contact. Produce a compact approach-angle table, one decisive experiment per explanation, and a recommendation that preserves the approved movement and combat rules. Label untested outcomes. Stop before damage tuning if the pose, visible effect, and legal contact area disagree.

## Related

- [Whiff punishment](02%20Whiff%20punishment%20and%20reachable%20recovery.md) turns spatial commitment into a real response opportunity.
- [Crowded fight ownership](03%20Crowded%20fights%20and%20target%20ownership.md) adds a third actor to the same promise.
- [First-pass counterplay contract](../../../../../14%20Studio%20Production/Studio%20Practice/Player%20Experience%20and%20Production/02%20Counterplay%20as%20a%20defender%20contract.md) supplies the broader defender question.
- [Index](INDEX.md)
