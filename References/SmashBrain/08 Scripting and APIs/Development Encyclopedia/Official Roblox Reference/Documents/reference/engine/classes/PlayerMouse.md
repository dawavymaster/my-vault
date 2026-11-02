---
title: PlayerMouse — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PlayerMouse.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerMouse.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PlayerMouse

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerMouse.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The PlayerMouse behaves identically to the [Mouse](Mouse.md) object that is
obtained using [Tool.Equipped](Tool.md). Both PlayerMouse and [Mouse](Mouse.md) are
legacy APIs, superseded by [UserInputService](UserInputService.md).


The PlayerMouse behaves identically to the [Mouse](Mouse.md) object that is
obtained using [Tool.Equipped](Tool.md). It can be accessed from
[LocalScripts](LocalScript.md) using the local player's
[Player:GetMouse()](Player.md) method. Both PlayerMouse and [Mouse](Mouse.md) are
legacy APIs, superseded by [UserInputService](UserInputService.md).

The only difference between the PlayerMouse and the [Mouse](Mouse.md) object is
the PlayerMouse can be obtained using the [Player:GetMouse()](Player.md) method.

In most cases developers are advised to use the new [UserInputService](UserInputService.md).
However the PlayerMouse and Mouse objects remain supported for a number of
reasons. See [Input and Camera](../../../input/index.md) for more information
on customizing inputs in your experience.


**Inherits:** [Mouse](Mouse.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

**Code Samples:** ["PlayerMouse"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
