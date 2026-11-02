---
title: Reduced-motion presentation equivalents
date: 2026-10-24
tags: [smash, professional-library, accessibility, camera, vfx]
type: applied-study
implementation: false
---

# Reduced-motion presentation equivalents

Evidence context: [Microsoft XAG 117](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117) (primary accessibility guideline text); [Roblox particle emitter documentation](https://create.roblox.com/docs/effects/particle-emitters) (primary technical text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Reducing motion should preserve meaning rather than simply remove everything animated. Some movement communicates an attack direction or a state change; other movement adds intensity without being essential. Build an equivalent-presentation plan that separates those roles. This is a scoped design exercise informed by accessibility guidance, not a medical assurance or a claim that the resulting game is universally comfortable.

Inventory camera shake, automatic camera movement, field-of-view changes, speed lines, screen distortion, moving UI backgrounds, and text motion. For each, identify its purpose and whether a quieter alternative can communicate the same information. Do not assume a single slider controls every relevant behavior. A user may want clear attack motion while avoiding repeated camera displacement or distracting menu animation.

For a hypothetical Hulk impact, compare the full presentation with an option that reduces camera movement while retaining a readable contact pose, directional effect, and sound cue. The alternative should not make the attack seem weaker in a way that conceals its gameplay importance. It should also not add a compensating flash that creates another unwanted presentation burden. Review the complete combination rather than each setting in isolation.

Preserve competitive information. An option should not remove the only warning of an incoming threat or reveal hidden information unavailable in the standard presentation. If an effect's meaning depends on a dramatic camera event, redesign the communication so it can survive a quieter presentation. This may improve the baseline as well. The current combat rules and approved UI remain unchanged unless separately authorized.

Test configuration transitions and persistence. A setting that works in the menu but resets during a cinematic is unreliable. A user should understand what changed, and the game should apply the preference consistently where intended. Record exceptions explicitly rather than hiding them. Do not claim that the setting covers every motion-sensitive player; appropriate participant review and additional options may still be needed.

Pass when the alternative retains essential information and the chosen preference remains consistent through the tested flows. Fail when reduced motion means missing danger, when a cinematic ignores the setting, or when the alternative introduces equally disruptive effects. Document the tested content and unresolved cases so new abilities receive the same review before release.

**Prompt:** Separate essential motion from optional intensity. Design a quieter equivalent for one encounter, preserve threat information, and test preference persistence through a cinematic and respawn. Report scope and limits without promising universal comfort.

Related:
- [[15 VFX degradation ladders]]
- [[12 Camera collision and composition bailout]]
- [[27 Modal interfaces and focus recovery]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
