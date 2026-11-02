---
title: ServiceVisibility — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ServiceVisibility.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ServiceVisibility.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ServiceVisibility

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ServiceVisibility.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls when a service is displayed in the Explorer window in Roblox Studio.


Controls when a service is displayed in the Explorer panel in Roblox Studio.
This enum is used by the `ServiceVisibility` property on
[ReflectionMetadataClass](../classes/ReflectionMetadataClass.md), which defines the default explorer visibility
for a service class. It does not affect whether the service is accessible via
[GetService()](../classes/ServiceProvider.md).


## Items

### Always

The service is always visible in the Explorer window.


**Value:** 0

### Off

The service is hidden from the Explorer window by default, but can still
be added via the Insert Service menu.


**Value:** 1

### WithChildren

The service is visible in the Explorer window only when it has children;
it can still be added via the Insert Service menu.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
