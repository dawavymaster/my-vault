---
title: "Blend windows that preserve contact poses"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Blend windows that preserve contact poses

Roblox's AnimationTrack supports adjustable weights and fade times. [Documented controls](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack).

A blend is another motion, not merely a convenience between finished clips. In SMASH, the last pose of a strike and the current pose of approved locomotion may disagree about foot support, torso direction and hand placement. A long crossfade can create a third pose that neither animator intended, including a foot hovering midway between two locations. A short crossfade can create a visible snap.

Classify each handoff by what must survive: ground support, aiming direction, carried-prop grip, or simply silhouette continuity. Then choose compatible exit poses and a blend interval that protects that requirement. Do not solve every transition by increasing animation priority; ownership conflicts and incompatible poses remain even when one track wins completely.

One failure is a punch that reaches the target in its source clip but never visually arrives in game because blending begins before full extension. Another is an upper-body action inadvertently influencing the hips because unnecessary joints were keyed. For future testing, inspect each transition with movement held forward, sideways and stationary. Record the visible contact pose, root direction and first stable locomotion pose. Include interrupted actions and repeated inputs. Compare against the approved locomotion baseline, and reject any proposal that improves the isolated attack by quietly replacing the owner's existing walk or run style.

Related: [Discipline index](INDEX.md) · [Separating body motion from travel distance](Separating%20body%20motion%20from%20travel%20distance.md) · [Preserving snap when smoothing noisy motion](Preserving%20snap%20when%20smoothing%20noisy%20motion.md) · [Loop boundaries beyond matching the first pose](Loop%20boundaries%20beyond%20matching%20the%20first%20pose.md)

## Sources and evidence scope

- [Roblox - AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack)
