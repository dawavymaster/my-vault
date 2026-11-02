---
title: "Transparency overlap investigation"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Transparency overlap investigation

Related: [Discipline index](INDEX.md) · [Render cost versus visual complexity](Render%20cost%20versus%20visual%20complexity.md) · [Graceful visual quality tiers](Graceful%20visual%20quality%20tiers.md) · [Choosing sprites beams trails or meshes](../../../14%20Studio%20Production/Knowledge/Concepts/Choosing%20sprites%20beams%20trails%20or%20meshes.md)

An effect can be inexpensive in an empty test scene yet expensive when several large translucent layers overlap the screen. Evaluate its projected area and simultaneous use, not only the number of emitters or meshes in its folder. The camera's position inside smoke or a power dome can create a very different workload from a distant showcase view.

Roblox provides frame-level profiling tools for identifying costly scenes. [Use the MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler) Use a staged experiment: one effect, several separated effects, several overlapping effects, and the camera inside the densest region. Keep ability timing and camera motion repeatable. Note whether cost tracks screen coverage, layer count or some other element of the sequence.

The production response should preserve the primary shape and important edge cues while reducing redundant interior layers where possible. A smaller decorative particle lifetime may help one case but undermine the intended sense of motion in another; compare both appearance and timing. Test the low-quality proposal against a bright and dark arena background. If reduced transparency makes an attack boundary harder to read, revise the representation rather than declaring the cheaper result acceptable. This is a targeted profiling plan, not evidence that any current SMASH effect is defective or that meshes are universally cheaper than sprites.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
