---
title: PropertyStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PropertyStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PropertyStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PropertyStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PropertyStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the validation state of a property as displayed in Roblox Studio's
Properties panel.


Indicates the validation state of a property as displayed in Roblox Studio's
Properties panel. This enum is returned by the `PropertyStatusStudio` property
on [Instance](../classes/Instance.md) and by `GetOverrideStatus()` on [MaterialService](../classes/MaterialService.md) to
communicate whether a property's current value is valid, has a recoverable
issue, or is in an error state.


## Items

### Ok

The property value is valid; no status indicator is shown in Studio.


**Value:** 0

### Warning

The property value has a recoverable issue; Studio displays a warning
indicator on the instance.


**Value:** 1

### Error

The property value is invalid and cannot be resolved; Studio displays an
error indicator on the instance.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
