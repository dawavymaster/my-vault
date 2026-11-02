---
title: Non-mesh VFX production atlas
tags: [index, research, vfx, non-mesh]
date: 2026-10-16
---

# Non-mesh VFX production atlas

Focused research requested by the owner on October 16 local time. This pass connects practical non-mesh construction, actual showcase frames, engine lifecycle contracts and Claude authoring instructions. It is a research addition to SMASH Universe; no live-game changes, plugin installations or asset-pack imports were made.

## Start with the production question

| Need | Focused retrieval |
| --- | --- |
| Fire and smoke that detach correctly | [Hellfire recipe](Design%20Recipes/01%20Hellfire%20tongues%20and%20detached%20smoke.md) + [birth/carrier contract](Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) |
| A charge that leaves the fighter visible | [Charge aura](Design%20Recipes/02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md) + [Vxse phase samples](Visual%20Studies/03%20Vxse%20phase%20changes%20revealed%20by%20targeted%20samples.md) |
| A readable energy beam | [Directed beam](Design%20Recipes/03%20A%20directed%20beam%20with%20source%20travel%20and%20contact.md) + [three showcase treatments](Visual%20Studies/01%20Three%20beam%20treatments%20and%20their%20competing%20shapes.md) |
| Lightning without incoherent jitter | [Stable connections and brief branches](Design%20Recipes/04%20Lightning%20with%20stable%20connections%20and%20brief%20branches.md) |
| Magic with depth and a readable center | [Spatial magic](Design%20Recipes/05%20Spatial%20magic%20with%20an%20open%20center.md) + [Abyss background/angle study](Visual%20Studies/02%20Abyss%20Blitz%20and%20the%20camera-background%20test.md) |
| Blade wakes, contact and dust | [Blade recipe](Design%20Recipes/06%20Blade%20speed%20contact%20sparks%20and%20ground%20dust.md) + [visible Trail/Beam construction](Visual%20Studies/04%20Trail%20and%20Beam%20construction%20visible%20in%20the%20editor.md) |
| Particle properties as controlled experiments | [Emitter tutorial study](Visual%20Studies/05%20Particle%20shape%20tests%20as%20controlled%20comparisons.md) |
| Correct timing, cancellation and pooled reuse | [Lifecycle contracts](Engine%20and%20Lifecycle/INDEX.md) + [offline counterexamples](Lab/Logical%20timing%20does%20not%20guarantee%20identical%20rendering.md) |
| Forge editor/runtime uncertainty | [Version and export contract](Engine%20and%20Lifecycle/07%20Verify%20Forge%20editor%20runtime%20and%20export%20as%20separate%20contracts.md) |
| Direct Claude authoring instructions | [Non-mesh production brief](Prompts/Claude%20non-mesh%20VFX%20production%20brief.md) |

## Evidence boundaries

The six recipes are original proposed designs, grounded in documentation and creator breakdown text. Five reference videos were visually sampled; three were newly downloaded and two reused from the existing vault. Finished showcases establish appearance, while selected tutorial UI frames expose native Trail, Beam and ParticleEmitter construction. No complete showcase was certified exclusively non-mesh.

The offline Python experiment tests logical scheduling and ownership, not Roblox rendering or performance. Continuous viewing, audio review, installed Forge version verification and live implementation remain unperformed in this pass. Use the [completion audit](Completion%20and%20validation.md) for exact counts and file validation.

Non-mesh here means a visible effect need not rely on a custom imported effect mesh. Hidden primitive carriers and scene geometry can still exist. Sprites, beams and trails need spatial design; they do not automatically become volumetric. Favor appropriate non-mesh layers without inventing an absolute ban on a justified hybrid.

Preserve approved locomotion, Theme089/Inked Steel and G-only stun/knockdown/control denial. E-RIDE is outside this work. These retrieval instructions do not grant implementation authority or prove model-weight training.

Related: [Research library](../../90%20Research%20Archive/Campaigns/INDEX.md) · [Recipe index](Design%20Recipes/INDEX.md) · [Visual study index](Visual%20Studies/INDEX.md) · [Engine index](Engine%20and%20Lifecycle/INDEX.md) · [VFX workflow](../Production%20Guides/VFX%20deep%20dive.md) · [Reference-first acceptance](../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

<!-- nonmesh-expansion-02 -->
## Expanded coverage

Continue into [Expansion 02](Expansion%2002/INDEX.md) for six additional recipes, seven additional engine studies, five additional visual studies, a second authoring protocol and a second offline lab. The [cumulative audit](Expansion%2002/Completion%20and%20validation.md) compares the finished expansion with the preserved first-pass baseline.
<!-- /nonmesh-expansion-02 -->
