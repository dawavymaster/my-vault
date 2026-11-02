---
title: "Forge non-mesh authoring playbook"
tags: [plugins, eclipse, vfx-forge, production]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Forge non-mesh authoring playbook

Related: [Plugin training](INDEX.md) · [Studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)


## Art brief before controls

Use VFX Forge to author and time native spatial ParticleEmitters, Beams, Trails and flipbooks. The only current mesh-VFX exception is Green Lantern constructs; physical weapons, props, costumes and scenery are a separate category. Forge supporting mesh effects does not expand the owner's allowed representations. Its purpose here is to coordinate a clear effect, not to hide weak animation behind more layers.

Start each effect with five decisions: what caused it, where it originates, which direction the force travels, what the player must read, and when it ends. Choose the carrier from those needs. A narrow energy connection needs endpoints; a transient impact needs a localized burst; a moving hand can leave a brief trail; a dissipating volume needs particles distributed in depth. Design front, side and gameplay-distance views. A large face-camera card alone can lose the spatial quality the owner wants.

## Original impact study to author in Forge

This is a proposed exercise, not a built preset. Let t=0 be the visible contact chosen from Eclipse. Create independently switchable layers:

| Layer | Proposed carrier and job | Timing question |
|---|---|---|
| Contact accent | Small particle burst at the actual strike location | Is it visible at contact rather than before the limb arrives? |
| Direction streak | Short beam or aligned particles | Does its axis agree with the punch/kick force? |
| Residual motion | Brief trail attached to the moving limb/prop | Does it end before obscuring recovery? |
| Expanding air/dust | Sparse spatial particles with a clear distribution | Does it reveal the surface and scale? |
| Secondary sparks | Lower-priority particles, material-dependent | Are they subordinate to the main silhouette? |

Author the core contact without camera shake, bloom tricks or a full-screen cover. Then add secondary layers one at a time. Compare the version with effects off. If the strike only reads when the whole screen flashes, improve the animation/contact/camera first. A useful effect can be small and precise; large transparent coverage has both readability and performance costs.

## Forge controls with verified meaning

The official Attributes page says changes affect currently selected effects. Confirm selection before applying a preset or batch operation. The Curve Editor documentation describes normalized curves; start/end inputs and duration map them to a specific property and time interval. Curve presets replace one property's curve, while effect presets can replace multiple curves and authored inputs. The shifter helps maintain point timing after changing duration. These are documented editor concepts; the installed UI has not been operated in this pass. [Attributes](https://docs.zilibobi.dev/vfx-forge/tutorial/attributes/), [curves](https://docs.zilibobi.dev/vfx-forge/tutorial/curve_editor/).

For particles, distinguish burst count, initial delay, emission duration and particle lifetime. The old particle page inaccurately describes EmitDuration as another delay; current read-only game-source inspection separately reads EmitDelay, EmitCount and EmitDuration and branches on positive duration. Do not copy the prose typo into a production prompt. A burst setup and a sustained spray must be checked as different cases. [Particle documentation](https://docs.zilibobi.dev/vfx-forge/effects/particle/), [installed-runtime evidence](Forge%20installed-runtime%20compatibility.md).

The beam page documents delay, a duration range and width/transparency/speed curves. For a precisely timed cinematic contact, use a deterministic duration before adding secondary random variation. Check both endpoints, attachment orientation and whether they should follow actors or remain at the impact site. A source attached to a moving fist should not drag a supposedly stationary explosion around the arena. [Beam documentation](https://docs.zilibobi.dev/vfx-forge/effects/beam/).

## Authoring and runtime budgets

Check the selected effect at its expected screen occupancy and in a deliberately crowded encounter. Count active layers, emission/lifetime overlap, transparent area and repeated effects, not just particle count. Keep a reduced-cost tier that preserves the main cue and direction. Test distant visibility and occlusion; making every effect visible through everything destroys spatial interpretation.

Treat time retiming as a coordinated edit. Changing a Forge curve or emission duration can detach it from the Eclipse contact frame. Update the shared cue sheet and recheck the complete motion, not only the standalone effect preview. Keep original templates immutable when experimenting with resize/recolor/retime; work on task-owned candidates and prove what the local API actually supports.

Use cancellation, repeated playback and long-session residue checks before production acceptance. A pleasing editor preview does not establish cleanup, multiplayer correctness or device performance. Detailed earlier material remains in the [VFX deep dive](../../03%20VFX/Production%20Guides/VFX%20deep%20dive.md) and [non-mesh lifecycle guide](../../03%20VFX/Non-mesh%20Production/Engine%20and%20Lifecycle/07%20Verify%20Forge%20editor%20runtime%20and%20export%20as%20separate%20contracts.md).
