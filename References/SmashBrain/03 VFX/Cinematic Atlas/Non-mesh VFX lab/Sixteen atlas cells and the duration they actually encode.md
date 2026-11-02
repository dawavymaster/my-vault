---
title: "Sixteen atlas cells and the duration they actually encode"
date: 2026-10-16
tags: [vfx, non-mesh, offline-experiment, evidence]
status: offline-tested-runtime-untested
---

# Sixteen atlas cells and the duration they actually encode

A sprite atlas can have correct dimensions while encoding the wrong duration. This experiment deliberately makes its sampling convention visible: sixteen cells represent the start of sixteen equal intervals across a 1.25-second sequence. Frame i samples time i multiplied by 1.25 divided by sixteen. The spacing is 0.078125 seconds. The last stored sample is therefore 1.171875 seconds, not 1.25 seconds. Using fifteen as the divisor would instead include both endpoints and describe a different set of samples. Neither convention should be silently substituted during export or playback planning.

The effect itself is analytically inactive at one second. This leaves three blank samples at 1.015625, 1.09375 and 1.171875 seconds. There is also a blank first sample at zero because the pulse envelope starts from nothing. Those transparent cells are intentional evidence of a clean beginning and ending. They also consume part of the playback duration. An eventual runtime implementation must decide whether that delay and tail are desirable for the move. Removing them to obtain a faster visual is a timing revision that needs another comparison, not a harmless packing optimization.

Each authored image is 240 pixels square and is copied without resizing into a 256-pixel square cell, leaving eight transparent pixels on each side. Four cells per row and four rows produce a 1024-pixel square atlas. The recorded order is left to right, then top to bottom. For cell i, the payload begins at x equal to the column times 256 plus eight, and y equal to the row times 256 plus eight. This arithmetic is present in the manifest and independently checked against the saved PNGs. The apparent 1024-pixel asset size does not mean each animation frame was authored at that resolution.

The independent reader reconstructs all sixteen payload regions and compares them exactly with their source RGBA files. It accepts both original atlases. Swapping two nonblank cells causes explicit order mismatches; truncating the atlas causes a dimension failure. These are more useful checks than confirming only that a PNG can open. A visually similar pair of frames can be misplaced without making the whole sheet look obviously broken, so the source-to-cell mapping deserves a machine-readable record.

Roblox's current [flipbook layout reference](https://create.roblox.com/docs/reference/engine/enums/ParticleFlipbookLayout) includes a four-by-four layout, and its [particle reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) describes OneShot playback over a particle's lifetime. Neither fact verifies this atlas in Studio. Cell traversal, start behavior, optional frame blending and the actual visible end still require a future engine test. In particular, blending neighboring cells can make an intermediate ring differ from the analytic ring at the same time. The offline samples are therefore a concrete authoring input and a comparison baseline, not a completed playback integration or proof of smooth motion at every display rate.

Evidence: [Atlas v1](Artifacts/pulse-atlas-v1.png) · [Manifest](Artifacts/pulse-manifest.json) · [Ordered sequence](Artifacts/sequence-contact-v1.png)

Related: [Sparks follow birth and age instead of frame counters](Sparks%20follow%20birth%20and%20age%20instead%20of%20frame%20counters.md) · [Translate the sprite experiment into a bounded Roblox test plan](Translate%20the%20sprite%20experiment%20into%20a%20bounded%20Roblox%20test%20plan.md) · [Existing production context](../VFX%20and%20AI/ParticleEmitter%20compilers%20with%20bounded%20property%20contracts.md)
