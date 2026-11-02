---
title: Ability verbs and implementation scope
date: 2026-10-24
tags: [smash, professional-library, characters, movesets, design]
type: applied-study
implementation: false
---

# Ability verbs and implementation scope

Evidence context: [Riot 2XKO production and balance account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) (previously read primary historical studio account); [Capcom Street Fighter 6 production account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf) (previously read primary report text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

An ability description should communicate a player decision before it becomes a list of effects. Verbs such as intercept, displace, threaten, reveal, escape, or commit describe relationships in play. A sentence like create a huge blue explosion describes appearance but leaves the decision undefined. Begin with the action's purpose, then select animation, VFX, and sound that make that purpose recognizable.

Write an ability card with actor intent, target relationship, useful situation, commitment, response opportunity, and exit. Keep fictional inspiration in a separate field. The inspiration can guide personality and motif without bypassing the gameplay contract. A character who is extraordinarily powerful in fiction still needs a playable expression that fits the current game. Do not use canon as an excuse to remove meaningful decisions from opponents.

For a hypothetical Spider-Man ability, compare pull an enemy closer, swing around an enemy, and bind an area temporarily. Each uses a web motif but creates a different decision. Choose the verb that fills a real role in the kit rather than including all three because they look impressive. Preserve current scoped limits on pulls, grabs, and control interruption. The note proposes design reasoning, not new live values or permissions.

Define scope boundaries early. An ability that needs new targeting, new traversal, a custom camera, destructible geometry, and a unique progression system is several production problems disguised as one move. Break the dependencies into a minimal playable hypothesis and optional presentation layers. This does not mean accepting a weak final result; it means learning whether the core decision works before committing to expensive detail.

Review the kit as a set of choices. If every ability is best used at the same distance, under the same conditions, with the same response, the player may have several buttons but little decision variety. Conversely, variety without a coherent character identity can feel arbitrary. Compare verbs, ranges, commitments, and motifs, and identify redundancy deliberately. Some overlap may support accessibility or reliability, but it should have a reason.

Pass when each move has a clear purpose and the kit offers meaningful, character-consistent choices. Fail when the design is only a sequence of climaxes, when a move's dependencies are hidden, or when effects are used to conceal identical behavior. The implementation brief should make the smallest useful prototype obvious while preserving the intended final quality bar.

**Prompt:** Express each move as a player verb with a target relationship, commitment, response, and exit. Map production dependencies and identify redundancy in the kit. Preserve current rules and character evidence. Prototype the core decision before expanding spectacle.

Related:
- [[19 Canon conflicts and character evidence tiers]]
- [[22 Character personality through decisions]]
- [[35 Scope cuts that preserve the intended experience]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
