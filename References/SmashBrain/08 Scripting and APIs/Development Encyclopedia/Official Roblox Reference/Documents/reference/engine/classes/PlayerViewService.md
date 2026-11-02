---
title: PlayerViewService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PlayerViewService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerViewService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PlayerViewService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerViewService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Provides a way to get additional information about a player's view.


[PlayerViewService](PlayerViewService.md) provides a way to get additional information about a
player's view.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### PlayerViewService:GetDeviceCameraCFrame

Returns a world space [CFrame](../datatypes/CFrame.md) looking at the player's character.


Returns a world space [CFrame](../datatypes/CFrame.md) looking at the player's character,
such that setting the current camera's [CFrame](../datatypes/CFrame.md) will view that
character from the perspective of their device.

This method leverages the device's camera and it only functions on mobile
devices. If no information is available, for example the user is not on a
mobile device or they don't have their camera turned on, this method
returns a [CFrame.identity](../datatypes/CFrame.md).


**Code Samples:** ["PlayerViewService-GetDeviceCameraCFrame"]

**Parameters**

- player (`Player`): The player for which to get the device camera [CFrame](../datatypes/CFrame.md).


**Returns**

- result (`CFrame`): The world space [CFrame](../datatypes/CFrame.md) looking at the player's character,
or a [CFrame.identity](../datatypes/CFrame.md) (see description).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["SensitiveInput"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#playerviewservice) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
