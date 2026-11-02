---
title: AvatarUnificationMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarUnificationMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarUnificationMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarUnificationMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarUnificationMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether the R6 to R15 adapter is active, allowing R15 avatars to join
R6 experiences.


When enabled, R15 avatars joining an R6 experience receive adapter parts,
invisible [MeshParts](../classes/MeshPart.md) with R6-compatible names welded to their
corresponding R15 parts. The adapter preserves R6-like scale and movement
while enabling R15 features such as layered clothing and animatable heads.
Used by [Workspace.AvatarUnificationMode](../classes/Workspace.md).


## Items

### Default

Resolves to the engine's current built-in default for avatar unification,
which currently behaves the same as `Disabled`.


**Value:** 0

### Disabled

Disables the R6-to-R15 adapter; R6 avatars in an R6 experience load using
the standard R6 rig with no adapter parts applied.


**Value:** 1

### Enabled

Enables the R6-to-R15 adapter; R6 avatars joining an R6 experience receive
invisible R15 adapter [MeshParts](../classes/MeshPart.md) welded to their R6-named
joints, preserving R6 scale while enabling R15 features such as layered
clothing and animatable heads.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
