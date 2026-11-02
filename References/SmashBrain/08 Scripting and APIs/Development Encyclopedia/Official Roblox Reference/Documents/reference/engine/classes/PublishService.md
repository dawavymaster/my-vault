---
title: PublishService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PublishService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PublishService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PublishService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PublishService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that centralizes uploading assets to Roblox, including publishing
cage mesh edits and creating assets or asset versions.


Requires `RobloxScript` security; used by Studio publishing and avatar-import
workflows rather than ordinary experience code. Centralizes uploading assets
to Roblox: publishing edited cage meshes from [WrapTarget](WrapTarget.md) and
[WrapLayer](WrapLayer.md) instances, publishing an instance's descendant assets in
parallel, and creating assets or asset versions while polling for the
resulting asset ID.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
