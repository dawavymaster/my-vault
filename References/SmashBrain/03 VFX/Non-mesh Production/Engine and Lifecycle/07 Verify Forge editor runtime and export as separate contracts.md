---
title: "Verify Forge editor runtime and export as separate contracts"
date: 2026-10-16
tags: [vfx, non-mesh, vfxforge, tools, compatibility, export]
status: researched-production-guidance
implementation: false
---

# Verify Forge editor runtime and export as separate contracts

## Start from the identified creator, then narrow the claim

The relevant product is zilibobi's VFX Forge. Its creator advertises particles, beams, trails, paths, curve tools and a runtime Emit module. The public repository identifies itself as that runtime. These establish product identity and documented scope, not which version Studio currently runs. [Publisher](https://zili.dev/forge), [runtime repository](https://github.com/zilibobi/forge-vfx/blob/main/README.md).

The vault already records a dated local package inventory and an earlier public-interface discrepancy. Keep those records historical until rechecked. This pass did not inspect the installed toolbar, load a module, install software, or operate the plugin. [Prior identity evidence](../../../13%20Tools%20and%20Plugins/Cinematic%20Atlas/Authoring%20tools/VFXForge%20identity%20and%20capability%20evidence%20matrix.md).

## New documentation distinctions that affect production

The creator's usage page describes client initialization, emission, a returned Finished promise, and module deinitialization. Its example describes completion of emission; that wording does not prove that every particle or trail residue has vanished. Treat scheduler completion, visual extinction, and safe pool reuse as separate conditions until the installed implementation establishes their relationship. Global deinitialization must not be assumed to cancel only one cast. [Creator runtime usage](https://docs.zilibobi.dev/vfx-forge/module/usage/).

The particle page lists EmitDelay and EmitDuration but describes both with delay language. This is an ambiguity in that documentation, not proof that the actual runtime implements both identically. Inspect the versioned implementation before relying on EmitDuration semantics. [Creator particle attributes](https://docs.zilibobi.dev/vfx-forge/effects/particle/).

The Forge beam page describes a Speed curve affecting effect animation direction. Roblox Beam.TextureSpeed controls UV movement. Do not equate these merely because both contain "speed." One may alter effect-time progression while the other moves texture along a fixed path. [Creator beam curves](https://docs.zilibobi.dev/vfx-forge/effects/beam/), [Roblox Beam texture controls](https://create.roblox.com/docs/reference/engine/classes/Beam/Texture).

## Define the authoring-to-runtime packet

For a future authorized transfer, record the editor/plugin version evidence, runtime module revision or hash, exported model hierarchy, required attributes, referenced images, custom curve data, attachment dependencies, and expected lifecycle entry points. Keep a human-readable layer manifest beside the model. It should explain the visible job of each particle, beam and trail without depending on Forge's interface labels alone.

Choose one minimal witness effect that exercises the intended feature: a particle burst with a delay, a beam whose width changes, or a trail that drains after the source stops. Export or copy it through the actual installed workflow, then compare editor preview to the isolated runtime result. Do not infer a universal export menu or button sequence from a sales page. Document the observed procedure only after operating that version.

Keep dependencies explicit. A model can preserve a texture asset identifier while the receiving place lacks access or the image is not loaded. A referenced attachment can be absent after copying only part of the hierarchy. A curve can require preprocessing that happened in the editor but not in the runtime. Those are transfer failures to test individually, not reasons to replace the current package with the newest repository automatically.

## A compatibility matrix should contain failures

Use columns for intended operation, creator documentation, local implementation evidence, isolated test result, cleanup result, and remaining gap. Mark a method unknown when only a declaration or marketing claim exists. Mark a behavior verified only for the tested revision and input. A successful particle burst does not certify beam flipbooks, model paths, reverse-time curves, or every combination of cancellation and scaling.

If a mismatch appears, preserve a minimal reproduction and identify its boundary. The editor may generate data the runtime does not recognize; the copied runtime may be older; or the interpretation of a documented property may be wrong. Prefer a version-specific adapter or a native Roblox fallback only after that boundary is understood and the implementation task authorizes the change. Do not install, downgrade, patch global state, or replace working game code during research.

Claude prompt: "Treat Forge editor preview, exported data and runtime playback as separate contracts. Verify the installed revisions and exact operation. Resolve EmitDuration ambiguity from implementation evidence. Separate Finished from visual extinction and global deinit from per-cast cancellation. Preserve a native layer manifest and report untested capabilities honestly."

Related: [Engine and lifecycle index](INDEX.md) · [Beam texture units](02%20Beam%20paths%20need%20attachment%20axes%20and%20texture%20units.md) · [Lifecycle authority](05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) · [Earlier Forge capability guidance](../../Cinematic%20Atlas/VFX%20and%20AI/VFXForge%20capability%20verification%20without%20invented%20commands.md)

<!-- nonmesh-review-primary-source -->
For recoverable native property descriptions, also consult the [official Beam API documentation source](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Beam.yaml). The TextureSpeed contract is UV cycles per second; this does not establish the units of a similarly named Forge curve.
<!-- /nonmesh-review-primary-source -->
