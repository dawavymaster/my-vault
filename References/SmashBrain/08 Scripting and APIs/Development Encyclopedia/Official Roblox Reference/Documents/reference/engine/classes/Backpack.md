---
title: Backpack — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Backpack.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Backpack.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Backpack

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Backpack.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container object that holds a player's inventory. Any [Tool](Tool.md) in a
player's `Backpack` will be displayed in their inventory at the bottom of the
screen.


[Tool](Tool.md) objects in the `Backpack` container make up the player's
inventory and display as icon buttons at the bottom of the screen. See
[in‑game tools](../../../players/tools.md) for more information.

When a player's character spawns, the contents of [StarterPack](StarterPack.md) and the
player's [StarterGear](StarterGear.md) clone to `Backpack`. When the character dies, the
client destroys the `Backpack` and replaces it with a new one, populated again
with the contents of [StarterPack](StarterPack.md) and [StarterGear](StarterGear.md).

To disable the default Roblox inventory GUI and replace it with your own, call
[StarterGui:SetCoreGuiEnabled()](StarterGui.md) in a [LocalScript](LocalScript.md) as outlined in
[disable&nbsp;default&nbsp;UI](../../../players/disable-ui.md).

`Backpack` can be accessed from both the client and the server:


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["Backpack-Give-Tool", "Backpack-Overview"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
