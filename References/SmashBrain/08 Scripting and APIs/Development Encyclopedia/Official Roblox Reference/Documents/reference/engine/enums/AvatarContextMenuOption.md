---
title: AvatarContextMenuOption — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarContextMenuOption.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarContextMenuOption.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarContextMenuOption

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarContextMenuOption.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Options for the Avatar Context Menu, a menu that allows users to interact with
other players' characters in an experience.


Options for the [Avatar Context Menu](../../../players/avatar-context-menu.md)
(ACM), a menu that allows users to interact with other players' characters in
an experience. Pass these values to [StarterGui:SetCore()](../classes/StarterGui.md) with the
`"AddAvatarContextMenuOption"` or `"RemoveAvatarContextMenuOption"` options to
add or remove default actions from the menu.


## Items

### Friend

Sends a friend request to the selected user.


**Value:** 0

### Chat

Opens a private conversation with the selected user in the in-game chat.


**Value:** 1

### Emote

Plays a wave emote animation directed at the selected user.


**Value:** 2

### InspectMenu

Opens the Avatar Inspect Menu to view the selected user's avatar and
equipped items.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
