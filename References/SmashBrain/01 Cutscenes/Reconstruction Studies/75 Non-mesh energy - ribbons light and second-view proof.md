---
title: 75 Non-mesh energy - ribbons light and second-view proof
date: 2026-10-26
tags: [VFX, non-mesh, Beam, ParticleEmitter, Forge, cutscenes]
evidence: sampled-images-primary-documents-original-exercises
implementation_tested: false
---

# 75 Non-mesh energy - ribbons light and second-view proof

## Observed appearance

The additional [Frigid Rush](https://www.youtube.com/watch?v=2fwT64lFtao) samples cover 10–18 seconds. Pale arcs surround a close pair, followed by a bright cyan cross-like accent, a separation, another close interaction and an upward launch. Twenty-four consecutive decoded images from approximately 16.800–17.184 seconds show an intense vertical core above a bright ground ring. The core becomes less continuous while smaller bright shapes remain above it; the ring persists as the body becomes easier to distinguish. These are appearance observations. The original effect hierarchy, particle textures and use of meshes are unknown.

The new study is linked in [focus and sequence receipts](../Records/dense024.json). The existing source file already contributed to the qualified library, so deeper analysis does not add its bytes again. No normal-speed comfort, audio synchronization or native GPU cost was measured.

## Primary engine limits

The official [Beam definition](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Beam.yaml) describes a two-dimensional projection in three-dimensional space. FaceCamera changes orientation toward the current camera. LightEmission blends toward additive rendering but does not illuminate the environment. Segments approximates the curve; color and transparency keypoints also impose segment requirements. These facts support a reconstruction choice, not a claim that Frigid Rush used a particular object type.

## Original Forge construction plan

Build three separately reviewable functions: the travel path, the spatial contact accent and the decaying aftermath. A Beam or Trail can clarify the path. Distributed ParticleEmitters can establish depth around an origin. A ground-oriented layer can describe the affected region. Choose the simplest carrier that preserves each function; do not turn every layer into a camera-facing white disk.

Use the source's separation of a vertical core and a lower ring as a composition exercise. Prototype the core and ring independently, then combine them. The ring should remain interpretable when the core reaches peak brightness. Reserve enough dark space around the actor to retain a silhouette. Adjust lifetime and opacity so the residue does not obscure the following recovery pose.

Test an oblique camera and the opponent's view. A ribbon that looks wide head-on may become thin from the side. Multiple offset planes can create useful spatial cues, but they remain transparent planes and may increase overdraw. Do not label them a solid volume. Record which layer loses its intended appearance from each view and repair that layer rather than adding indiscriminate particles.

If the design needs visible illumination on a wall, treat that as a separate lighting requirement. Additive-looking pixels alone cannot establish that the wall is actually lit. Any proposed real light should be bounded and profiled. Likewise, increase segment count only until the visible curve and gradients are adequate for the target distance; no arbitrary maximum is a quality guarantee.

## Claude acceptance

Deliver a layer-purpose table, attachment-axis diagram, final/oblique/opponent previews and a reduced-effects version. Preserve current non-mesh energy rules and the explicit Green Lantern construct exception. Physical props remain a separate category. Report measured cost only after profiling the intended device and concurrent-effect scenario. Connect the body timing to [rapid R6 contact](74%20Rapid%20R6%20combos%20-%20distinguish%20contact%20support%20and%20graphic%20counters.md). No Forge project or live-game effect was created in this research pass.
