---
title: "Forge export identity and runtime capabilities"
date: 2026-10-25
tags: [smashbrain, engineering, forge, export, contracts]
review_state: pinned-primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Forge export identity and runtime capabilities

## Evidence and mismatch

The existing tool dossier already separates Forge's editor package from its runtime; this study does not repeat the catalog. A fresh focused read found that the public effects service at commit `f3faf4f42ce4e87d9748c3ac4763e2cc039a0512` constructs an environment containing `Finished` and `Clear`. Current project instructions record an earlier inspected local module returning `Finished` without `Clear`. These are different evidence states, not permission to overwrite the local contract. Source: [Pinned effects service](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/services/effects.luau), reviewed 2026-10-25.

## Original export contract

An effect export should identify four things: the editable authoring asset, the emitted data/hierarchy, the runtime implementation that interprets it, and the call site that supplies placement and timing. A feature visible in one stage does not establish support in all four. A public source method cannot be called safely merely because the same product name appears in the installed project.

Prepare a compact capability receipt for a later authorized implementation task. Record the local runtime path and hash, supported return fields, initialization owner, effect class support and cancellation behavior. Record unknowns explicitly. If the local return object lacks a per-effect cancellation method, do not invent one or call the global runtime shutdown to cancel a single character's move. Determine a supported ownership strategy before integrating the effect.

The [pinned public initializer](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/init.luau) deinitializes shared services and tagged cleanup objects. That supports treating global shutdown as a different operation from one activation's cleanup; it does not prove the local implementation is identical.

The exported artifact needs a structural receipt as well. Include attachment identities and references, hierarchy, required attributes/tags, texture identifiers, curves, timing units and expected root frame. Compare authored and destination copies before playback. A texture that fails to load is not the same problem as a lost attachment axis, and a runtime lacking a required attribute interpreter is not a reason to rotate the whole effect arbitrarily.

## Concrete handoff exercise

Select one short nonmesh effect with a directional burst, a beam and a tail. Define its expected origin, target frame and completion policy. Export it through the actual approved route in a future disposable destination. Compare the structural receipt, then play it once, cancel it, replay it and interrupt its owner during setup. Capture the actual effect from a side view as well as the directed camera.

If the destination behaves differently, locate the first divergence: authoring data, export serialization, parent/placement, runtime interpretation or caller lifecycle. Avoid changing several stages at once. A runtime update may be a candidate only after its version, terms and compatibility have been reviewed; this research session neither installs nor recommends a blanket replacement.

The public usage page describes client initialization and an emission result with a `Finished` promise. Its example alone does not establish the exact return shape of every local version. Source: [Forge usage](https://docs.zilibobi.dev/vfx-forge/module/usage/), page dated 2025-08-03, accessed 2026-10-25. Treat documentation, pinned source and actual local behavior as complementary evidence with explicit dates.

## Failure signatures and acceptance

Failures include calling a nonexistent `Clear`, stopping other players' effects through global deinitialization, exporting a transient cached object as the source of truth, and silently losing orientation or curve metadata. Acceptance requires that the caller uses only capabilities demonstrated by its actual runtime, that the destination hierarchy matches the declared contract, and that repeated/cancelled playback leaves no unrelated state changed.

The mathematical witness accompanying this batch is original standard-library code. It does not embed, execute or redistribute Forge runtime code, and it does not validate Forge's license or installed behavior. Preserve the runtime/editor distinction and the project's nonmesh policy. A visible physical prop is a different category from energy geometry; do not remove approved props because a broad class scan finds MeshParts.

## Claude task prompt

“Identify the actual editor asset, export, runtime hash and call site. Compare the supported environment fields with the code that calls them. Treat public Clear support and the recorded local no-Clear contract as a mismatch to inspect, not a reason to guess. Validate one directional nonmesh export and its interruption behavior in an authorized disposable destination.”

Related: [Completion semantics](EP17%20Effect%20completion%20is%20not%20successful%20completion.md), [Orientation contracts](EP13%20Effect%20orientation%20needs%20two%20coordinate%20contracts.md), [Prior Forge dossier](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/23%20VFX%20Forge%20existing%20plugin%20and%20runtime%20export%20contract.md), [Index](INDEX.md)
