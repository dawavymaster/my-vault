---
title: "A geometry-only correction opens dark gaps between energy strands"
tags: [research, vfx, procedural-motion, offline-experiment]
date: 2026-10-16
status: executed-offline-study
implementation: false
offline_executed: true
---

# A geometry-only correction opens dark gaps between energy strands

The [4.4 Curve API](https://docs.blender.org/api/4.4/bpy.types.Curve.html) provides the curve representation used for narrow cores. The separation correction changes authored positions; its benefit is judged from the two actual comparison images.

An independent review of the first timing sheet identified a specific visual failure: the three ribbons overlap so tightly that they read as one pale leaf. The correction request deliberately held timing, camera, seed, colors and widths fixed. That constraint made the next render an interpretable experiment instead of an unrestricted polishing pass. The original source files, blend and forty-eight frames were preserved. A separate script loaded the isolated scene and produced two additional ease-in-out frames at 0.50 and 0.75 seconds.

The revision changed only the secondary centerline positions. The primary strand received no additional offset. One satellite received a positive vertical offset and the other an equal negative offset, each using an amplitude of 0.30 study units multiplied by the sine of the global path parameter times pi. The offsets return to exact zero at the full-path endpoints. This preserves the source and destination connection while opening the middle region. The existing seeded perturbations remain present; the correction does not replace them or use a more favorable random sample. Both vertices of each ribbon cross section move together, preserving its authored width.

The side-by-side renders show a clear local result. At 0.50 seconds, the revised strands fan apart above the source, producing a three-pronged contour instead of a mostly merged blade. At 0.75 seconds, dark background gaps visibly separate the three arched strips. The primary strip remains in its original position, making the comparison easy to orient. The result therefore addresses the observed overlap in these two views. It does not establish a universal improvement in effect quality, and no numerical aesthetic score was assigned.

The correction also exposes a tradeoff. The separated shapes now resemble parallel claws or layered leaves more strongly than turbulent energy. Their orderly spacing and similar bright edges make the construction easier to count. That might suit a deliberately constructed power, but it would be a weak basis for claiming smoke, plasma or chaotic discharge. The destination still reads as an isolated marker, and the effect still lacks a distinct contact event. Those issues were intentionally left unchanged so they could not confound this separation comparison.

The revision report records the before-and-after parameter map, both numeric state hashes and each new image hash. It checks that the timing fields and width arrays remain unchanged for all three identities at both sample times, and that the primary geometry is identical. The original render inventory is checked against its stored hashes after the revision. This is an example of an AI feedback loop producing a concrete, limited correction with visible evidence. The next decision is whether this clearer three-strand language fits the intended art direction. That decision should precede new textures, brighter emission or extra fragments, because those additions could refill the gaps that this experiment successfully opened.

Evidence: [Controlled v1–v2 comparison](Artifacts/v1-v2-separation-comparison.png) · [Parameters and invariants](Artifacts/v2-comparison-results.json) · [Executed geometry correction](Artifacts/separation_v2.py)

![Controlled comparison](Artifacts/v1-v2-separation-comparison.png)

Related: [Lab index](INDEX.md) · [Timing variants reveal the difference between parameter speed and spatial speed](Timing%20variants%20reveal%20the%20difference%20between%20parameter%20speed%20and%20spatial%20speed.md) · [Stable ribbon identities survive insertion and fresh-process reconstruction](Stable%20ribbon%20identities%20survive%20insertion%20and%20fresh-process%20reconstruction.md) · [A rendered ribbon is evidence of construction rather than production readiness](A%20rendered%20ribbon%20is%20evidence%20of%20construction%20rather%20than%20production%20readiness.md) · [Earlier design study: Negative space channels inside radial bursts](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Negative%20space%20channels%20inside%20radial%20bursts.md)
