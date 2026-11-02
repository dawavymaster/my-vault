---
title: VFX Forge and the community tool landscape
tags: [vfx, vfx-forge, plugins, community, tools]
date: 2026-10-25
---
# VFX Forge and the community tool landscape

## Purpose
Map this track's recipes onto VFX Forge (the owner's chosen effects tool) and list nearby community tools as **leads**, with their evidence state.

## Mechanism (own words)
**VFX Forge (zilibobi), itch.io listing, v2.1.0 download, "in development", minimum $16.67:**
- Effects: particles, beams, trails, mesh VFX, decal flipbooks, beam flipbooks, 3D Béziers, lightning, custom tween properties, rock effects (rings, lines, debris), spin models, camera shakes, screen effects.
- Curves: multi-point Bézier and line curves with 26 cubic presets.
- Scripting: a global Studio API (`shared.vfx`) and an emit module for games.
- Workflow: the UI appears when a VFX instance is selected; the backquote key adds an effect.
- Tools: path visualisation, a texture loader that prevents flicker, retime/resize, copier/shifter, recolour.
- User reports on the page: a C stack overflow on Emit (fixed in a Discord build), a recolour bug, a startup crash.

**Forge docs, particle:**
- attributes `EmitCount`, `EmitDelay`, `EmitDuration` (the docs' wording for EmitDuration is ambiguous);
- curves for Transparency, Size and Squash (Start/End, Envelope, Smoothness);
- a TimeScale curve with Duration, limited to 0-1 by Roblox.

**Forge docs, beam:**
- `EmitDelay` and `EffectDuration` (NumberRange);
- curves `Transparency_Base`, `Transparency_Scale` (multiplies, so set Transparency to 1), `Width0`, `Width1`, and `Speed` (negative plays animations backwards).

**Project boundary.** Forge supports mesh VFX and rock or debris models, but the owner allows mesh only for Green Lantern constructs. Physical rock debris needs an explicit owner decision ([anime smoke and debris](11%20Anime%20smoke%20debris%20and%20dust.md)). The vault's runtime note shows the installed module returns `Finished` without `Clear`.

## Roblox recipe: mapping recipe layers to Forge
| Recipe concept | Forge setting |
|---|---|
| Layer delay (t offsets in recipes) | `EmitDelay` |
| Burst count | `EmitCount` (confirm against the installed module whether it counts particles or repeats) |
| Sustained spray | `EmitDuration` > 0 (installed module branches on positive duration) |
| Hyperbolic ring growth | Size curve, Start 0.1·S, End S, an ease-out preset |
| Hit-stop freeze | TimeScale curve (Start 0, End 1, Duration 0.08), or the script in [hit-stop](14%20Hit-stop%20and%20impact%20spacing.md) |
| Beam fire-and-fade | beam `EffectDuration` (0.25, 0.25), Width0/Width1 curves 0 → full → 0, Transparency_Scale |
| Camera shake | Forge camera shake effect, at the same amplitudes as [note 26](26%20Lights%20post-processing%20and%20camera%20effects.md) |

**Other tools (community leads, not adopted):**
- **Sine VFX** (DevForum, 2026-08-11, 7 Robux, says it was built with AI help): asset library (14k+), emit window, particle counter, path visualisers, trail lightning, 3D lightning, screen effects (shake, blur, FOV, impact frames), craters. Global API `shared.sv`. "Inspired by VFX Forge and qp2".
- **Lightning Beams** (Quasiduck, 2020): Perlin-noise bolts, Bézier paths, PartCache, client-only; Sparks submodule flagged as broken by its author.
- **LightningBolt** community module: widely recommended in threads; another lightning module thread advises 6-7 bolts per profile for performance.
- **ImpactVFX** (DevForum): basic particle impact spawner by name.

## Failure checklist
- Using Forge's mesh or rock features for non-GL heroes.
- Copying the docs' EmitDuration wording into prompts (it's ambiguous).
- Adopting a new plugin without version, source and a destination witness test (tool-routing rule 2026-10-24).
- Treating Forge preview as runtime proof.

## Sources
- [VFX Forge itch.io page](https://zilibobi.itch.io/vfx-forge): read.
- [Forge particle docs](https://docs.zilibobi.dev/vfx-forge/effects/particle/) and [Forge beam docs](https://docs.zilibobi.dev/vfx-forge/effects/beam/): read.
- [Sine VFX DevForum thread](https://devforum.roblox.com/t/plugin-sine-vfx-a-vfx-plugin-for-roblox-studio/4803771): read.
- [Lightning Beams DevForum thread](https://devforum.roblox.com/t/843534): read. Lightning Module thread (devforum.roblox.com/t/lightning-module/2042587) and ImpactVFX thread (devforum.roblox.com/t/impactvfx-v100/3091746): search-result summaries.
- Vault: [Forge non-mesh authoring playbook](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20non-mesh%20authoring%20playbook.md), [Forge installed-runtime compatibility](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20installed-runtime%20compatibility.md), [Tool and integration expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md).

## Evidence limits
Forge wasn't operated in this track. The community tools are leads only, with no installation or tests.

## Next test
In Forge, author the [punch impact recipe](29%20Recipe%20punch%20impact.md) layers with the delays above. Export, emit via the installed module and record; then compare against the script sequencer timing.

Related: [Track index](INDEX.md) · [Emit burst and sequencing pattern](23%20Emit%20burst%20and%20sequencing%20pattern.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)
