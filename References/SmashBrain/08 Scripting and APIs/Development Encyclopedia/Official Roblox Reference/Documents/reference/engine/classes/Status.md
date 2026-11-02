---
title: Status — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Status.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Status.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Status

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Status.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An unfinished object which offers no functionality to developers.


Used as a storage for custom Humanoid statuses. This object would've been
officially used in the RbxStatus library, but remains unfinished.


**Inherits:** [Model](Model.md)

**Tags:** ["NotCreatable", "Deprecated"]

**Deprecation Message:** Status is an unfinished object designed to store custom `Class.Humanoid`
statuses. It has been deprecated and should not be used by developers in new
work.

Developers looking to implement custom `Class.Humanoid` statuses should use
[Character Physics Controllers](https://devforum.roblox.com/t/releasing-character-physics-controllers/2623426),
as they are written in Luau and are easily extendable.


**Memory Category:** BaseParts

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
