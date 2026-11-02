---
title: "Sparse flipbook cells can miss the event that justified the texture"
date: 2026-10-16
tags: [vfx, directional, contact, offline-experiment]
status: offline-tested-runtime-untested
---

# Sparse flipbook cells can miss the event that justified the texture

The sixteen-frame export samples a 1.2-second sequence at 0.075-second intervals. That is sufficient to preserve a small set of states, but it is coarse relative to a 0.015-second accent rise. In the aligned sequence, one stored sample occurs at the contact instant, when accent alpha is still zero; the next is at 0.525 seconds, after the rise and part of the decay. Judging the contact solely from this atlas would therefore miss an important part of the cue's formation. A correct export can still be an inadequate temporal observation tool.

The diagnostic comparison addresses that gap with targeted evaluations at 0.375, 0.450, 0.475, 0.525, 0.600 and 0.675 seconds. These values are rendered directly from the analytic model, not obtained by interpolating neighboring atlas cells. The 0.475 image exposes the aligned accent shortly after arrival. The 0.675 image exposes the delayed accent after the primary has disappeared. These targeted images support the recorded qualitative difference, while the larger sequence sheets show the broader beginning and ending. Neither collection establishes how an actual engine will traverse or blend the cells during playback.

Packing follows the prior lab's declared geometry: native 240-pixel RGBA payloads, eight transparent pixels on each side, and sixteen 256-pixel cells in a 1024-pixel square. The new evidence is that both directional atlases were reopened independently and compared with their own saved source frames. Exchanging two cells, introducing opaque gutter contamination and truncating the image each causes the reader to reject the damaged copy. All original frame files remain unchanged. These checks verify the declared data layout; they do not turn a coarse sequence into smooth animation.

The current [Roblox particle guide](https://create.roblox.com/docs/effects/particle-emitters) describes flipbook layouts and recommends spacing between frames, with additional spacing sometimes needed for mip filtering. The lab therefore records its eight-pixel gutters without claiming freedom from GPU bleed. The files use straight RGBA PNG storage, following the distinction between unassociated color and alpha in the [PNG specification](https://www.w3.org/TR/png-3/). The preview compositor performs normal source-over arithmetic in linear light. Runtime filtering, blending and texture conversion remain separate questions that these saved-image tests have not answered.

The decision for a later integration trial is to preserve both the analytic source and the sparse atlas. Compare actual playback against the targeted contact images, rather than assuming that a valid file reproduces the intended timing. If the accent becomes unreadable, determine whether the problem is cell density, playback scheduling, optional blending or the shape itself before authoring more detail. Increasing resolution would not directly solve a temporal omission. The relevant improvement might be a different sampling plan or a slightly broader cue, each requiring its own controlled test. This experiment leaves those options open and reports precisely what the existing samples establish.

Evidence: [Targeted timing comparison](Artifacts/timing-comparison.png) · [Saved atlas](Artifacts/atlas-aligned.png) · [Independent export audit](Artifacts/independent-audit.json)

Related: [A 150 millisecond accent delay can split one action into two events](A%20150%20millisecond%20accent%20delay%20can%20split%20one%20action%20into%20two%20events.md) · [Layer-isolated comparisons reveal what a timing revision changed](Layer-isolated%20comparisons%20reveal%20what%20a%20timing%20revision%20changed.md) · [Existing production context](../../../01%20Cutscenes/Cinematic%20Atlas/Cutscene%20direction/Diagnose%20cue%20offsets%20by%20finding%20the%20first%20disagreement.md)
