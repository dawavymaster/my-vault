---
title: "Graceful visual quality tiers"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Graceful visual quality tiers

Related: [Discipline index](INDEX.md) · [Transparency overlap investigation](Transparency%20overlap%20investigation.md) · [Thermal decline and device baselines](Thermal%20decline%20and%20device%20baselines.md) · [Screen occupancy and combat readability](../../../14%20Studio%20Production/Knowledge/Concepts/Screen%20occupancy%20and%20combat%20readability.md)

A lower quality setting should remove decoration before information. Create a hierarchy for each effect: primary danger shape, source and target relationship, contact confirmation, secondary energy, environmental residue and tiny detail. Decide which layers can shrink, simplify or disappear while preserving the action's meaning.

Roblox's design-for-performance guidance recommends evaluating visuals across device capabilities and graphics settings. [Design for performance](https://create.roblox.com/docs/performance-optimization/design) The SMASH proposal is a per-feature reduction plan rather than one global multiplier. Reducing every particle count equally can destroy a sparse warning while leaving a dense decorative plume unnecessarily expensive. Character silhouettes, approved UI and control feedback remain protected.

Compare the same crowded fight in each proposed tier. Ask observers to identify the attacker, attack direction and active danger interval before judging beauty. Inspect transitions between tiers during an effect so a change does not look like an early cancellation. Measure actual client cost on the baseline device; a visually simpler image is not automatically cheaper if expensive processing remains active behind it. Keep server gameplay identical across tiers. Record any presentation differences that might affect competitive readability, and revise until the essential information is equivalent even though the amount of decorative spectacle differs.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Quality tiers that preserve phase and threat meaning](../../../03%20VFX/Development%20Studies/VFX%20production/Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md) — Tier design needs both readable phase evidence and measured client cost.
<!-- /development:bridge -->
