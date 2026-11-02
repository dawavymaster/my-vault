---
title: VideoCaptureService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VideoCaptureService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoCaptureService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoCaptureService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoCaptureService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service that manages camera capture for features such as avatar
facial-animation tracking. Requires `RobloxScript` security; not callable from
experience scripts.


[VideoCaptureService](VideoCaptureService.md) manages camera capture, for example for avatar
facial-animation tracking. It enumerates the available camera devices,
resolves and applies the requested device, and reports capture state through
its events. All of its members require `RobloxScript` security; not callable
from experience scripts.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
