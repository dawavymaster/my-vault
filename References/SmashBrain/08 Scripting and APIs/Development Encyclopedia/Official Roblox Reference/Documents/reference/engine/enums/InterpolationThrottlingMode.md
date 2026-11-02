---
title: InterpolationThrottlingMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/InterpolationThrottlingMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InterpolationThrottlingMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InterpolationThrottlingMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InterpolationThrottlingMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether the engine reduces the physics interpolation update rate for
distant assemblies when the client is under load. Used by the deprecated
[Workspace.InterpolationThrottling](../classes/Workspace.md) property.


Controls whether the engine reduces the physics interpolation update rate for
distant assemblies when the client is under load. This enum is consumed by the
deprecated [Workspace.InterpolationThrottling](../classes/Workspace.md) property, which is no
longer exposed in Studio or recommended for use in new experiences.


## Items

### Default

The engine automatically throttles physics interpolation for distant
assemblies when client frame time is high.


**Value:** 0

### Disabled

Physics interpolation throttling is unconditionally disabled; all
assemblies interpolate at the full rate regardless of client load.


**Value:** 1

### Enabled

Physics interpolation throttling is unconditionally enabled; distant
assemblies have their interpolation update rate reduced even when the
client is not under load.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
