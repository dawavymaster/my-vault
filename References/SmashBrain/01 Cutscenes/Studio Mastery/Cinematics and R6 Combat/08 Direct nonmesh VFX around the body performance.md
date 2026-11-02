---
title: "Direct nonmesh VFX around the body performance"
date: 2026-10-25
type: study
tags:
  - smash-universe
  - cinematics
  - r6-animation
  - studio-mastery
---

# Direct nonmesh VFX around the body performance

## Give each effect an editorial job

For a cutscene, an effect is directed well when its formation, motion, emphasis, and disappearance support the audience's understanding. Adding every available layer at impact creates a bright event but may erase the character action that earned it. Begin with a body-only cut and assign each proposed layer one job: announce intent, show travel, locate contact, reveal released force, or settle the environment.

The current SMASH rule favors spatial non-mesh effects: ParticleEmitters, Beams, Trails, authored flipbooks, and related native presentation. Green Lantern constructs are an explicit exception; physical props and sets can use meshes. This is not a rule that effects must look flat. Their origins, directions, depth ordering, and lifetimes can make them occupy space without decorative effect meshes.

## A haymaker effect score

For the owner's air/force version, propose a restrained white fist trail during delivery, skid dust where the receiving support moves, radial impact lines at the contact event, and a wind/dust response that expands into the surrounding space. Small red or blue accents may carry character identity. These are the requested vocabulary, not an implementation claim or permission to restore fire.

Write the onset and ending condition of each layer relative to named action events. A trail should follow a documented attachment path and stop generating when the delivery ends; its residual segments can decay afterward. Contact lines should originate at the visible contact location. Ground dust should respect the ground plane and the point of support rather than follow the fist through the air.

Distinguish formation from motion. A ring that simply scales up is not automatically a convincing pressure front. Define whether its leading edge accelerates, fades, breaks, or changes thickness, and how those changes support the moment. Use a few readable stages rather than many unrelated emitters. If a textured billboard reveals its plane from the final camera, adjust its role or orientation strategy instead of hiding it beneath more layers.

## Occlusion rehearsal

Capture a body-only diagnostic, then add the travel layer, then contact, then aftermath. At each stage, mark whether the viewer can still identify the striking hand, torso orientation, target response, and landing. The exact screen-coverage budget should come from the shot and target display; no universal percentage is asserted here.

Use a dark and a bright background test in a future isolated scene. A white force streak may disappear against sky or dominate a dim interior. Check reduced effects settings as well. If removing a secondary layer changes the apparent direction of the strike, that layer has become essential information and needs a more reliable representation.

## Forge and timing boundaries

Forge remains the primary effect authoring tool. The earlier source audit found version and export-contract questions, so a proposed sequence must record the plugin asset, exported data, runtime revision, and cleanup behavior separately. Do not assume that a method signature alone proves a parameter affects playback. Do not clear global runtime state merely to end one cutscene.

Eclipse should supply named animation/camera events to the effect score; a Blender interchange pass must preserve those event times or explicitly remap them. If the contact event moves, regenerate dependent timing rather than manually nudging only the brightest layer. A visually attractive preview is not evidence that cancellation, actor removal, or skipped playback cleans up correctly.

## Acceptance and limits

The final effect should make the body's direction easier to read and leave enough visual space for consequence. Confirm lifecycle behavior in a later authorized test. This batch read the existing Forge dossier and proposes a directed score; it did not run Forge, export an effect, or measure GPU cost. The source anchor is the earlier creator/runtime audit, not a fresh claim about the active installed version.

## Sources

- [S08 — Existing Forge creator and runtime contract dossier](https://github.com/zilibobi/forge-vfx)

Related:

- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/02 Build anticipation apex and aftermath with different jobs](02%20Build%20anticipation%20apex%20and%20aftermath%20with%20different%20jobs.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/03 Camera coverage that proves height and direction](03%20Camera%20coverage%20that%20proves%20height%20and%20direction.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/06 Two actor causality before impact spectacle](06%20Two%20actor%20causality%20before%20impact%20spectacle.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/10 One timing contract across Eclipse Blender and Forge](10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/INDEX](INDEX.md)
- [Rules/Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
