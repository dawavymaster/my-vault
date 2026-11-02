---
title: "Baking physics into keyframes"
tags: [research, animation, roblox, physics, baking, cutscene, track-h, claude-campaign]
date: 2026-10-25
---

# Baking physics into keyframes

**Purpose:** record community tools that turn a physics simulation into an editable animation, and when that is better than live physics for SMASH cutscenes.

## Mechanism (own words)

A simulation is not repeatable: the same collapse plays differently every time and costs CPU live. Baking records the result once as keyframes, which then play identically and can be hand-edited.

Routes seen:
- **Simulation Baker** (2026 paid plugin, lead): select loose parts or rigged models in edit mode, press Start; it detects when the simulation rests (or uses a fixed time) and writes an animation that opens directly in the native Animation Editor. Originals are untouched. Simulation rates 6-480 Hz; the author says 24 Hz looks smooth for most scenes and higher is not always better. Version 1.0.2 added correct baking of rope, ball-socket, weld and hinge constraint assemblies.
- **Recordable Ragdoll** (2026 resource, listing only): ragdoll to keyframes.
- **Blender rig exporter** (Den_S, 2017, 732k views): one listed use case is recording physics simulations in Blender into an animation that plays reliably in Roblox.

## Application to Smash Universe

| Use | Fit | Note |
|---|---|---|
| Set destruction in a cutscene (wall collapse, car flip) | Good | Physical props and sets remain meshes (owner rule) |
| Cape/cloth settle in a cutscene | Possible via constraint chains | Check against the cape-fit rules |
| Hit debris and dust in gameplay | Not this route | VFX must be non-mesh particles, beams, trails or flipbooks (owner rule); debris chunks as meshes need an owner decision |
| Victim body in a G cinematic | Possible (bake a ragdoll, then polish) | Combine with authored drive frames |

Baked clips should be authored at a stated rate: 24-30 Hz for slow settling, 60 Hz for fast tumbles ([authoring FPS](11%20Authoring%20FPS%2030%20versus%2060%20and%20key%20density.md)).

## Failure checklist

- [ ] Live physics used where a repeatable cutscene beat is needed.
- [ ] Mesh debris added as "VFX" without owner approval.
- [ ] Bake rate too low for fast motion (corner cutting).
- [ ] Baked clip edited without keeping the original bake.
- [ ] Paid plugin bought without owner authorization (never buy).

## Sources and what was read

- DevForum resource (lead): "[Simulation Baker] Bake Roblox physics into editor-ready animations", https://devforum.roblox.com/t/4684412. First post and changelog read.
- DevForum resource (lead): "Blender rig exporter/animation importer", https://devforum.roblox.com/t/34729. First post read (use cases).
- DevForum listing (lead): Recordable Ragdoll, https://devforum.roblox.com/t/4476565. Title only.

## Evidence limits

Neither tool was used. Purchase is not authorized.

## Next exercise

Describe one SMASH cutscene beat where a bake would help, with rate, duration and which parts are physical props versus VFX, for the owner to approve.

Related: [Track H index](INDEX.md) · [Hit reactions and ragdoll](34%20Hit%20reactions%20deaths%20and%20ragdoll%20handoff.md) · [Blender routes](45%20Blender%20to%20Roblox%20animation%20routes.md) · [D11 anime smoke, debris and dust](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/11%20Anime%20smoke%20debris%20and%20dust.md)
