---
title: PluginManagementService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginManagementService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManagementService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginManagementService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManagementService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Studio service that manages installed plugins; not intended for creator
scripts or plugins.


Not intended for creator scripts or plugins. A Studio-only, non-creatable,
non-replicated service that backs Studio's plugin-management UI: it can enable
or disable a plugin's automatic updates and look up the latest over-the-air
(OTA) version published for a given plugin.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
