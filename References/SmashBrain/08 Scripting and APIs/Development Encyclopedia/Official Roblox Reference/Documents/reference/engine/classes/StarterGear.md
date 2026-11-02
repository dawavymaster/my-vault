---
title: StarterGear — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StarterGear.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterGear.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StarterGear

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterGear.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

If the game allows gear, `StarterGear` is a container automatically inserted
into each [Player](Player.md) object when the player joins the game. Whenever the
player's character spawns, the contents of that player's `StarterGear` are
copied into the player's [Backpack](Backpack.md).


When a player spawns, the contents of that player's `StarterGear` is copied
into the player's [Backpack](Backpack.md). Additionally, if the game allows gear, all
of the appropriate gear [Tools](Tool.md) that the player owns are inserted
into that player's `StarterGear`.

Unlike [StarterPack](StarterPack.md), `StarterGear` isn't a service but rather a child
of each [Player](Player.md) object, so its contents are player‑specific. Whether or
not gear can be permitted is determined in a place's **Permissions** settings.
You can enable gear by its genre or choose specific types to allow. To disable
gear, ensure all the gear types are unselected.

Listening to the [Players.PlayerAdded](Players.md) event from a server
[Script](Script.md) is useful for accessing `StarterGear`:

```lua
local Players = game:GetService("Players")

local toolPrefab = Instance.new("Tool")
toolPrefab.Name = "Example Tool"

local function onPlayerAdded(player)
	-- Wait for StarterGear to be added
	local starterGear = player:WaitForChild("StarterGear")
	-- Clone prefab tool to StarterGear
	local toolClone = toolPrefab:Clone()
	toolClone.Parent = starterGear
end

Players.PlayerAdded:Connect(onPlayerAdded)
```

#### Gameplay Considerations

Always test experiences after adding gear to them to check that users can't
easily abuse them there. Gear may include [Script](Script.md) objects which allow
the player to perform actions that you might not consider; for example,
navigational gear might allow the player to access a part of the map that you
don't want them to, and weapon gear may allow the holder to damage other
players, possibly without retribution or retaliation.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
