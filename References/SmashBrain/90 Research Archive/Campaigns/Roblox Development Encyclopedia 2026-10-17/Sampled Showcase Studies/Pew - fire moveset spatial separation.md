---
title: "Pew - fire moveset spatial separation"
tags: [vfx, visual-study, sampled-reference]
date: 2026-10-17
evidence: 16-sampled-images-inspected
continuous_review: false
audio_review: false
implementation: false
---

# Pew - fire moveset spatial separation

[Creator video](https://www.youtube.com/watch?v=wauPbM7qSWE) · [Local video](../Media/wauPbM7qSWE/reference.mp4) · [Inspected overview](../Media/wauPbM7qSWE/overview.jpg)

## Observed images

The sampled showcase uses a dark grid floor and a small character. Visible states include several separated ground fire patches, a larger dome-like orange burst, a narrow flame projection and a later cyan hand-scale accent. Some shots include displaced block debris. Wide framing exposes the different spatial footprints, but the 4.83 s overview spacing skips most transitions. Neither exact lifetimes nor the use of meshes can be deduced from these stills.

## Original production exercise and review limits

Design an original fire moveset by assigning different spatial jobs to its actions before changing colors: a small local impact, a directed travel shape, a bounded ground region and a larger cinematic accent. Avoid giving every move the same expanding sphere merely with a different size. Write an explicit footprint and visibility requirement for each move so the effect does not imply damage in places where no gameplay interaction exists.

For a non-mesh prototype, test particles distributed across a region with a separate contact accent and directional trail. This is a proposed implementation, not an identification of the reference. If a stable solid silhouette is necessary, record that a mesh may be the better tool rather than declaring every primitive forbidden. The user's request is for much stronger non-mesh capability, not for dishonest classification.

Capture a clean arena background and the full environment variant. Fire that reads well on a dark empty grid may disappear in a bright map or hide a character in a crowded encounter. Record screen coverage and observer visibility in addition to particle counts. If block debris is included, keep visual debris distinct from gameplay collision and ensure cleanup. This research makes no change to the live map or damage behavior. The next useful review would target the transitions at denser intervals; this overview alone cannot certify timing or smoothness.

[Study index](INDEX.md) · [Combat animation studies](../../../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/INDEX.md) · [Spatial non-mesh VFX](../../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md) · [Official Beam API](../../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Beam.md)
