---
title: "Stable ribbon identities survive insertion and fresh-process reconstruction"
tags: [research, vfx, procedural-motion, offline-experiment]
date: 2026-10-16
status: executed-offline-study
implementation: false
offline_executed: true
---

# Stable ribbon identities survive insertion and fresh-process reconstruction

The [4.4 mesh data API](https://docs.blender.org/api/4.4/bpy.types.BlendDataMeshes.html) documents mesh data creation. Stable named variation is the authored experiment’s own contract, not a Blender determinism guarantee.

The ribbon generator uses named identities to control its small geometric variations. Each identity, seed and variation channel is hashed together, and the result determines a phase and bounded amplitude. The three names are arc-primary, arc-satellite-a and arc-satellite-b. Their order in a list does not supply their identity. This matters because an AI author often adds a decorative element while iterating; an order-dependent random stream can otherwise reshape every later element and make a supposedly small revision difficult to compare.

The executed test first generated the primary ribbon at 0.5 seconds using the ease-in-out variant and seed 7341. Repeating the same inputs produced the same serialized numeric state hash. A second test reversed the identity list and inserted an unrelated name before the existing entries. The primary ribbon state remained identical. Changing the seed to 7342 changed its interior geometry, demonstrating that the variation is active rather than accidentally ignored. The test did not assert that a changed seed must improve the image or produce a unique result for every possible integer.

Endpoint identity has a separate contract. All ribbon centerlines return the exact source coordinate at normalized position zero and the exact target coordinate at one. The implementation handles those values explicitly instead of allowing a tiny residual sine value to displace an endpoint. The interior can vary while the connection remains anchored. This is a construction invariant in the numeric model; the rendered marker posts are simple proxies, not actual hand attachments or a moving target rig. Endpoint correctness therefore does not prove attachment resolution or network ownership in Roblox.

The fresh-process probe strengthened the evidence beyond two function calls in one interpreter. It opened the isolated blend in a new background Blender process, recomputed the chosen state, updated the three surfaces and three cores, and rendered one representative frame. The numeric hash and decoded RGB image matched the original result exactly on the same installed version and machine. This is useful evidence that the saved artifact and source can reconstruct that state without relying on the previous process's transient selection or viewport state.

Several boundaries remain. The hashing scheme controls this original offline geometry, not Roblox's particle simulation or a plugin's internal randomness. Pixel equality was tested for one frame, one renderer configuration and one machine, not every frame or hardware combination. A future topology change can alter the generator even if the seed stays fixed, so the script revision and manifest must travel with the seed. The practical lesson is to ask for stable named structure and bounded variation together. A seed without a versioned construction and identity contract is too weak to explain why an AI-generated revision changed.

Evidence: [Numeric checks](Artifacts/numeric-tests.json) · [Fresh-process result](Artifacts/reopen-probe.json) · [Reproduced frame](Artifacts/reopened-ease-in-out-006.png)

Related: [Lab index](INDEX.md) · [An isolated Blender experiment that produces inspectable evidence](An%20isolated%20Blender%20experiment%20that%20produces%20inspectable%20evidence.md) · [Timing variants reveal the difference between parameter speed and spatial speed](Timing%20variants%20reveal%20the%20difference%20between%20parameter%20speed%20and%20spatial%20speed.md) · [A geometry-only correction opens dark gaps between energy strands](A%20geometry-only%20correction%20opens%20dark%20gaps%20between%20energy%20strands.md) · [Earlier design study: Stable point identity for deterministic variation](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Stable%20point%20identity%20for%20deterministic%20variation.md)
