---
title: "Non-mesh depth and readability lab"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# Non-mesh depth and readability lab

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Grounded engine facts

Roblox particles support several orientation modes, and Size/Color/Transparency can evolve over particle lifetime. Large screen coverage and overlapping transparency can be expensive. Beams connect two attachments, with width, curvature and texture properties shaping the visible result; attachment orientation and graphics quality matter. [ParticleEmitters](https://create.roblox.com/docs/effects/particle-emitters) · [Beams](https://create.roblox.com/docs/effects/beams).

## Original experiments to run during an authorized authoring task

**Depth experiment.** Put an effect beside an untextured block target, with a floor grid and a second camera at approximately a right angle. Build a compact core using particles, one directional Beam and a brief trail attached to the moving source. Inspect where each layer sits in space from both views. A convincing front view can conceal a ribbon that disappears edge-on, a camera-facing plane that slices through the target, or an origin detached from the hand. Fix spatial anchoring before adding density.

**Timing experiment.** Write a cue ledger with preparation, release, contact and disappearance times. Use seconds as the common scheduling unit and annotate the animation FPS. Distinguish source emission duration from the lifetime of particles already spawned. Make the main cue reproducible with one seed or controlled setup where the tool permits it. Compare two versions by changing only the peak timing, then only the decay. Record which version communicates the intended event better without asserting that one duration works for all powers.

**Readability experiment.** Place the effect against a bright floor, a dark wall and a visually busy scene. View from attacker and target positions. Ask a reviewer to identify origin, direction, dangerous area and the moment the effect has ended. This is more useful than asking whether the effect is “cool.” A visually attractive false boundary is still a gameplay communication problem. Keep ornamental arcs distinct from the actual damage cue.

**Budget experiment.** Compare a high-density version with a version that retains the main silhouette but removes secondary particles. Measure the actual runtime on representative devices when implementation is in scope. Do not infer performance from a downloaded clip or its FPS. Inspect near-camera overdraw, multiple simultaneous players and repeated emissions, not only one effect in an empty scene. Make low-quality settings preserve critical direction and boundaries even if decoration is reduced.

**Identity experiment.** Design one silhouette cue and one motion cue for each character. Iron Man's focused repulsor, Hulk's mass-driven ground impact and Spider-Man's precise attachment path should not become the same circular explosion recolored. This is original art direction; inspect the relevant character sources before authoring. Preserve Green Lantern's explicit mesh-construct exception, while using non-mesh effects for ordinary energy, smoke, sparks and trails.

**Lifecycle experiment.** Trigger, interrupt and immediately trigger the candidate again in a disposable test scene. Check that old lights, delayed emissions, trails and camera changes do not survive into the new event. Use only the verified local Forge lifecycle contract. An upstream Clear method or an unmerged Pause proposal must not be silently assumed.

All six experiments remain unrun. This note turns research into observable acceptance work; it does not certify a production effect.
