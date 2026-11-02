---
title: "Depth stacks for planar explosion illusions"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Depth stacks for planar explosion illusions

**Source basis:** Roblox describes particles as two-dimensional effects. Depth-stacking below is a proposed construction with a limited camera envelope. [Roblox ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)

A rendered explosion sheet can carry beautiful internal motion while revealing its flatness as soon as the camera moves. A depth stack is a proposed compromise: several related planar elements occupy deliberate depths, each carrying a different portion of the event. The front element supplies the strongest silhouette, middle pieces establish spreading mass, and rear pieces provide residual motion. The stack should behave like one event rather than several copies of the same explosion.

Choose the camera range before authoring. A tightly staged cinematic can tolerate a narrower angular envelope than normal arena combat. Give each plane a role, position and temporal offset, but keep the initial contact location coherent. Avoid simply duplicating the full sheet with small rotations; recognizable internal shapes will repeat and transparency overlap may overwhelm the center. Instead, author complementary pieces or crop genuinely different regions whose edges do not repeatedly align. Preserve the original frame sequence and derivative history so the components remain traceable.

The failure case is a stack that looks deep from the intended shot but shows floating rectangles from above. Another is sorting instability that changes which plane dominates as the camera crosses them. No offline render can prove the target engine's transparency behavior. Plan an isolated runtime review with the actual material and particle orientation settings. A representation that fails outside a narrow angle may still be useful for a locked shot, provided the handoff explicitly excludes free-camera use.

For evaluation, render or capture an orbit at several fixed distances and compare the same phase across views. Look for repeated motifs, edge exposure and an implausible shift in the explosion's center. Reduce the stack to its primary plane and assess what information the other layers add. If they provide only more opacity, simplify them. A convincing result should preserve the event's direction and scale while allowing modest parallax, with a documented fallback for unsupported views. This is a depth-construction study, distinct from texture gutters or generic flipbook compatibility.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Negative space channels inside radial bursts](Negative%20space%20channels%20inside%20radial%20bursts.md) · [Afterimage poses instead of smeared bodies](Afterimage%20poses%20instead%20of%20smeared%20bodies.md) · [Flipbook temporal sampling and atlas assembly](Flipbook%20temporal%20sampling%20and%20atlas%20assembly.md) · [Existing study: Smoke occlusion envelopes around the contact point](../../Development%20Studies/VFX%20production/Smoke%20occlusion%20envelopes%20around%20the%20contact%20point.md)
