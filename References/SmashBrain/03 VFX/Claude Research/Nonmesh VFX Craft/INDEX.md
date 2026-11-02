---
title: "Track D: spatial non-mesh VFX craft"
tags: [index, research, vfx, non-mesh, campaign]
date: 2026-10-25
---
# Track D: spatial non-mesh VFX craft

Part of the [Claude research campaign 2026-10-25](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md). This track gathers professional VFX principles (Riot's League style guide, VFX Apprentice, realtimevfx critique, anime effects animation) and Roblox engine facts (pinned official docs), and turns them into **exact Roblox recipes**: property values, layer stacks and timings in seconds. Project rule: every effect is non-mesh (ParticleEmitter, Beam, Trail, flipbook), with a real origin, depth, direction and readable phase timing. Only Green Lantern constructs may be mesh.

It builds on, and doesn't repeat, the [Non-mesh VFX production atlas](../../Non-mesh%20Production/INDEX.md) (prose recipes and lifecycle contracts), the [R6 animation and non-mesh VFX research](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md) and the [Cinematic VFX atlas](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/INDEX.md). All recipes here are **untested proposals**: nothing was built in Studio and no footage was watched in this track. Follow the [reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) before authoring.

## Principles (read before designing)
- [Visual impact must equal gameplay impact](01%20Visual%20impact%20must%20equal%20gameplay%20impact.md): pick a tier (T0-T4) and its size, duration and particle ceilings first.
- [Shape language for effects](02%20Shape%20language%20for%20effects.md): choosing textures and silhouettes per hero.
- [Timing: anticipation, impact, dissipation](03%20Timing%20anticipation%20impact%20dissipation.md): the phase sheet and NumberSequence curve rules.
- [Value and colour hierarchy](04%20Value%20and%20colour%20hierarchy.md): setting Color, Brightness, Bloom; avoiding white blobs.
- [Gameplay restraint versus cinematic excess](05%20Gameplay%20restraint%20versus%20cinematic%20excess.md): deciding which rule set applies.
- [Motion and the leading edge](06%20Motion%20and%20the%20leading%20edge.md): projectiles, sparks, anything travelling.
- [Flipbook authoring for Roblox](07%20Flipbook%20authoring%20for%20Roblox.md): making animated particle textures.
- [Erosion and dissolve without shaders](08%20Erosion%20and%20dissolve%20without%20shaders.md): exits that break apart instead of fading.

## Anime and combat feel
- [Anime impact frames and screen punctuation](09%20Anime%20impact%20frames%20and%20screen%20punctuation.md): heavy hits and ultimates; flash and invert rules.
- [Speed lines, smears and directional streaks](10%20Speed%20lines%20smears%20and%20directional%20streaks.md): fists, dashes, launches.
- [Anime smoke, debris and dust](11%20Anime%20smoke%20debris%20and%20dust.md): ground contact and explosions.
- [Shockwaves and rings](12%20Shockwaves%20and%20rings.md): the four ring constructions, including the beam semicircle math.
- [Punch checklist from professional VFX critique](13%20Punch%20checklist%20from%20VFX%20critique.md): the 12-point review pass for any effect.
- [Hit-stop and impact spacing](14%20Hit-stop%20and%20impact%20spacing.md): syncing VFX with freezes and combos.

## Roblox engine craft
- [ParticleEmitter property atlas](15%20ParticleEmitter%20property%20atlas.md): every property, gotcha and starting range.
- [Emission shapes and spatial distribution](16%20Emission%20shapes%20and%20spatial%20distribution.md): auras, rims, cones, inward gathers.
- [Particle motion controls](17%20Particle%20motion%20controls.md): attached versus shed versus thrown; LockedToPart and inheritance.
- [Blending, brightness and render order](18%20Blending%20brightness%20and%20render%20order.md): the standard layer stack.
- [Orientation and Squash for directional particles](19%20Orientation%20and%20Squash%20for%20directional%20particles.md): breaking the sticker look.
- [Beams: curves, segments and texture scrolling](20%20Beams%20curves%20segments%20and%20scrolling.md): beams, swirls, rings.
- [Trails for swings and dashes](21%20Trails%20for%20swings%20and%20dashes.md): smears, wakes, contrails.
- [Attachments as VFX rigs](22%20Attachments%20as%20VFX%20rigs.md): the R6 socket set.
- [Emit burst and sequencing pattern](23%20Emit%20burst%20and%20sequencing%20pattern.md): attribute-timed layers and the client/server split.
- [Pooling, cleanup and lifecycle](24%20Pooling%20cleanup%20and%20lifecycle.md): repeated effects, cancellation.
- [Performance budget and mobile limits](25%20Performance%20budget%20and%20mobile%20limits.md): documented caps, budgets, quality tiers.
- [Lights, post-processing and camera effects](26%20Lights%20post-processing%20and%20camera%20effects.md): flash lights, shake, Bloom, Highlight limits.
- [Engine changes 2025-2026 relevant to VFX](27%20Engine%20changes%202025-2026%20for%20VFX.md): what changed recently, and how sure we are.
- [VFX Forge and the community tool landscape](28%20VFX%20Forge%20and%20community%20tool%20landscape.md): mapping recipes onto Forge; other tools as leads.

## Worked recipes
- [Punch impact (M1)](29%20Recipe%20punch%20impact.md)
- [Heavy haymaker shockwave](30%20Recipe%20heavy%20haymaker%20shockwave.md)
- [Air / force charge (no fire)](31%20Recipe%20air%20force%20charge.md)
- [Ground slam dust and debris](32%20Recipe%20ground%20slam%20dust%20and%20debris.md)
- [Energy beam](33%20Recipe%20energy%20beam.md)
- [Speed dash trail](34%20Recipe%20speed%20dash%20trail.md) (with Iron Man, Thor, Superman and Batman swaps)
- [Aura without an outline](35%20Recipe%20aura%20without%20outline.md) (the owner's Green Lantern request)
- [Gold shine and glare (Superman-Prime)](36%20Recipe%20gold%20shine%20and%20glare.md) (owner request 2026-10-25)
- [Lantern energy (non-construct)](37%20Recipe%20lantern%20energy.md)
- [Lightning](38%20Recipe%20lightning.md)
- [Ice and frost](39%20Recipe%20ice%20and%20frost.md)

## Using it
- [Claude VFX prompt and self-review pack](40%20Claude%20VFX%20prompt%20and%20self-review%20pack.md): paste into any VFX task; the review table is mandatory.
- [Source ledger and gaps](41%20Source%20ledger%20and%20gaps.md): what was read, at what depth, and what's missing.

Related: [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Research library](../../../90%20Research%20Archive/Campaigns/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Forge playbook](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20non-mesh%20authoring%20playbook.md)
