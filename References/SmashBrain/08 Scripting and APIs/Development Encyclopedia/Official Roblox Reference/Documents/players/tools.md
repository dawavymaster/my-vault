---
title: In-game tools — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: players/tools.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/tools.md
license: CC-BY-4.0 prose; MIT code samples
---

# In-game tools

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/tools.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

In-game [Tools](../reference/engine/classes/Tool.md) are interactive tools that players can equip in sessions, such as weapons, magic wands, flashlights, keys, and more. You can design tools and include them in a player's inventory or place them around the world as pickups.

## Create an in-game tool

The [Tool](../reference/engine/classes/Tool.md) object is the basis of any tool in Roblox, so you'll need to create one. It's easier to preview how a tool looks by designing it in the [Workspace](../reference/engine/classes/Workspace.md), and later you can make it an [inventory](#player-inventory) item or an [earned/purchased](#earnedpurchased-tool) item.

1. In the [Explorer](../studio/explorer.md) hierarchy, hover over [Workspace](../reference/engine/classes/Workspace.md), click the **&CirclePlus;** button, and insert a [Tool](../reference/engine/classes/Tool.md).

   [Upstream media: Tool object created in the workspace](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Workspace-Tool.png)

2. With the new [Tool](../reference/engine/classes/Tool.md) selected, access the [Properties](../studio/properties.md) window and customize how the tool will appear in the player's inventory:

   - [TextureId](../reference/engine/classes/Tool.md) — Specifies the image asset ID for the tool in a player's inventory.
   - [ToolTip](../reference/engine/classes/Tool.md) — The on-hover tooltip name for the tool in a player's inventory.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-tools/Tool-Inventory.jpg)

3. Decide whether the tool will be a [physical tool in the 3D environment](#physical-tool) (most common) or a [non‑physical](#non-physical-tool) tool that simply occupies a player's inventory and responds to their input.

### Physical tool

After creating the [Tool](../reference/engine/classes/Tool.md) instance for a physical tool, you'll need to [add&nbsp;parts/meshes](#add-partsmeshes) to compose its appearance in the 3D world. You'll also need to include a [handle](#set-the-handle) which player characters [grip](#adjust-the-grip-positionorientation).

#### Add parts/meshes

In-game tools can consist of one or more [Parts](../reference/engine/classes/Part.md) and/or [MeshParts](../reference/engine/classes/MeshPart.md). If you construct the tool of multiple pieces, remember to connect them all together using [WeldConstraints](../reference/engine/classes/WeldConstraint.md) or other [mechanical constraints](../physics/mechanical-constraints.md) so that the tool stays intact as a unit while the player carries it around.

[Upstream media: Constraint pickers indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Constraint-Pickers.png)



When constructing tools, make sure that no parts are [Anchored](../reference/engine/classes/BasePart.md). If you anchor the tool in 3D space, player characters will get stuck in place when they pick up or equip the tool.

If you want to place collectible tools as pickups around the 3D world and anchor them in specific places, such as floating slightly above the ground, you can anchor them but you'll need to add a [Script](../reference/engine/classes/Script.md) to each tool which unanchors its parts upon collection. See [collectible tools](#collectible-tool) for details.



#### Set the handle

To enable players to carry tools around, one part of the tool needs to be named `Handle`. This is where the tool will attach to the character model's `RightHand` [body part](../avatar/character-bodies/specifications.md#body-parts) (R15) or 
`Right Arm`
 part (R6).

If the tool is composed of just one [MeshPart](../reference/engine/classes/MeshPart.md), simply name that part `Handle`. Otherwise, you can include a separate part named `Handle` as a **direct child** of the parent [Tool](../reference/engine/classes/Tool.md) and then attach it to another part with a [WeldConstraint](../reference/engine/classes/WeldConstraint.md) or [mechanical constraint](../physics/mechanical-constraints.md).

The following example shows a tool with three instances: the `Handle` mesh, a [RopeConstraint](../reference/engine/classes/RopeConstraint.md), and a lantern mesh which hangs from the rope.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-tools/Tool-Handle-Example.jpg)



Make sure to include only **one** part named `Handle`. If you include multiple parts named `Handle`, one will be randomly chosen as the attachment point for the character's hand, potentially causing issues such as the character holding a sword's blade instead of its hilt.



#### Adjust the grip position/orientation

The tool's [Grip](../reference/engine/classes/Tool.md) property is a [CFrame](../reference/engine/datatypes/CFrame.md) which specifies how the tool is positioned and oriented relative to the character holding it.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Tool-Grip.png)

Since the ideal grip position/orientation is different for every tool, you'll need to experiment with the values until your tool's grip looks correct. The following example shows possible incorrect and correct [Grip](../reference/engine/classes/Tool.md) settings for the hanging lantern:

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-tools/Tool-Grip-Incorrect.jpg)
    
Lantern dragging on ground with [Grip.Position](../reference/engine/classes/Tool.md) of 
`(0, -2, 0)`
 and [Grip.Orientation](../reference/engine/classes/Tool.md) of 
`(-90, 0, 0)`


  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-tools/Tool-Grip-Correct.jpg)
    
Lantern in front of character with [Grip.Position](../reference/engine/classes/Tool.md) of 
`(0, -1.5, 0)`
 and [Grip.Orientation](../reference/engine/classes/Tool.md) of 
`(25, 0, 0)`


  

</GridContainer>

### Non-physical tool

A non-physical [Tool](../reference/engine/classes/Tool.md) simply occupies a player's [inventory](#player-inventory) and responds to their input. For example, a roleplaying game might feature a series of magical spells that players can "cast" through their inventory.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-tools/Tool-Inventory-Non-Physical.jpg)

Non-physical tools don't require any 3D composition and do not utilize a `Handle` part, so you should **disable** the tool's [RequiresHandle](../reference/engine/classes/Tool.md) property:

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Tool-RequiresHandle.png)

## Add tools to a game

Once you finish [creating](#create-an-in-game-tool) your in-game tool, you'll need to place it in the correct area of the [Explorer](../studio/explorer.md) hierarchy. Where you place the tool in the hierarchy depends on its intended usage.

### Player inventory

If you want all players to start out with a tool in their inventory, put it inside the [StarterPack](../reference/engine/classes/StarterPack.md) container. When any player spawns, the system copies the tool to their [Backpack](../reference/engine/classes/Backpack.md). From there, the player can equip the tool by clicking its inventory icon or by pressing the associated hotkey such as <kbd>1</kbd> or <kbd>2</kbd>.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterPack-Tools.png)

Note that tools are copied to the player's inventory ([Backpack](https://create.roblox.com/docs/reference/engine/classes/Backpack.md%29) in the order they were added to [StarterPack](../reference/engine/classes/StarterPack.md). For a more controlled ordering, you can add a [LocalScript](../reference/engine/classes/LocalScript.md) to [StarterPack](../reference/engine/classes/StarterPack.md) which temporarily moves the tools to [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md) then re‑parents them to [Backpack](../reference/engine/classes/Backpack.md) in the order specified in the `order` table.

```lua title="Reorder Inventory"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local order = {"WaterSpell", "FireSpell", "AirSpell", "EarthSpell"}
local backpack = script.Parent

for _, item in backpack:GetChildren() do
	if item:IsA("Tool") then
		item.Parent = ReplicatedStorage
	end
end

-- Re-parent tools to backpack in the specified order
for i = 1, #order do
	local tool = ReplicatedStorage:FindFirstChild(order[i])
	if tool then
		tool.Parent = backpack
	end
end
```



As noted above, tools placed in [StarterPack](../reference/engine/classes/StarterPack.md) clone to **all** players. To more specifically control which tools clone to which players, see [StarterGear](../reference/engine/classes/StarterGear.md).



### Collectible tool

If you want to allow players to collect physical tools as they explore the 3D world, place the tools in the [Workspace](../reference/engine/classes/Workspace.md) just like normal 3D objects. Collected tools will be automatically equipped and added to the player's inventory (you do not need to add extra collision detection for characters to grab the tool).

As noted in the [add parts/meshes](#add-partsmeshes) section, tool parts should not typically be [Anchored](../reference/engine/classes/BasePart.md), since player characters will get stuck in place when they pick up or equip an anchored tool. However, if you want to anchor a collectible tool to a specific place in the 3D world, such as floating slightly above the ground, you can add the following [Script](../reference/engine/classes/Script.md) to the tool to unanchor its parts upon collection.

```lua title="Unanchor Tool on Equip/Collect"
local tool = script.Parent

tool.Equipped:Connect(function()
	for _, part in tool:GetDescendants() do
		if part:IsA("BasePart") and part.Anchored then
			part.Anchored = false
		end
	end
end)
```

### Earned/purchased tool

If you want to set tools as awards for when players accomplish tasks, or offer tools for sale in an in‑game store, put those tools inside [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md). From there, you can [Clone()](../reference/engine/classes/Instance.md) a tool to the player's [Backpack](../reference/engine/classes/Backpack.md) at the proper time.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-Tools.png)

```lua title="Clone Tool to Player's Inventory"
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local backpack = player:WaitForChild("Backpack")

-- Create a clone of the tool
local tool = ReplicatedStorage:FindFirstChild("WaterSpell")
if tool then
	local clone = tool:Clone()
	clone.Parent = backpack  -- Adds clone to the player's backpack
end
```

## Implement tool effects

After [adding tools to your game](#add-tools-to-a-game), you can implement scripts to enable players to use their tools and perform the desired actions. The following tool‑specific events indicate the state of the tool and the player's input with it.

- [Equipped()](../reference/engine/classes/Tool.md) — Fires when the player selects the tool from their backpack.
- [Unequipped()](../reference/engine/classes/Tool.md) — Fires when the player switches tools or drops the tool.
- [Activated()](../reference/engine/classes/Tool.md) — Fires when the player starts activating the tool (clicks, taps, or presses the back‑right trigger on a gamepad).
- [Deactivated()](../reference/engine/classes/Tool.md) — Fires when the player stops the activation input (releases the button or touch).

```lua title="Tool Events Template"
local tool = script.Parent

local function onEquip()
	print(tool.Name, "tool equipped")
end
local function onUnequip()
	print(tool.Name, "tool unequipped")
end
local function onActivate()
	print(tool.Name, "tool activated")
end
local function onDeactivate()
	print(tool.Name, "tool deactivated")
end

tool.Equipped:Connect(onEquip)
tool.Unequipped:Connect(onUnequip)
tool.Activated:Connect(onActivate)
tool.Deactivated:Connect(onDeactivate)
```

Tool events only fire in client‑side [LocalScripts](../reference/engine/classes/LocalScript.md) because only the player's device knows when [input](../input/index.md) happens. As a result, most tools require both a [LocalScript](../reference/engine/classes/LocalScript.md) and a server‑side [Script](../reference/engine/classes/Script.md) where each handles certain aspects of the tool's behavior and a [RemoteEvent](../reference/engine/classes/RemoteEvent.md) passes information from the client to the server (see [remote events and callbacks](../scripting/events/remote.md) for more information).

As follows are example tools and their behaviors managed by either a [LocalScript](../reference/engine/classes/LocalScript.md) or a [Script](../reference/engine/classes/Script.md):

<table>
  <thead>
    <tr>
      <td>Tool</td>
      <td>[LocalScript](../reference/engine/classes/LocalScript.md)</td>
      <td>[Script](../reference/engine/classes/Script.md)</td>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>**Creator's Wand**</td>
      <td>Detects where the player activates the tool ([Activated()](https://create.roblox.com/docs/reference/engine/classes/Tool.md%29).</td>
      <td>Creates a new part at the location within the 3D world where the player touched or clicked.</td>
    </tr>
    <tr>
      <td>**Invisibility Cloak**</td>
      <td>Detects when the player equips the tool ([Equipped()](https://create.roblox.com/docs/reference/engine/classes/Tool.md%29) or unequips the tool ([Unequipped()](https://create.roblox.com/docs/reference/engine/classes/Tool.md%29).</td>
      <td>Makes the player invisible to all other players while the cloak is equipped and restores the player to full visibility when the cloak is unequipped.</td>
    </tr>
    <tr>
      <td>**Mega‑Bow**</td>
      <td>Detects how long the player activates the tool (time between [Activated()](../reference/engine/classes/Tool.md) and [Deactivated()](https://create.roblox.com/docs/reference/engine/classes/Tool.md%29).</td>
      <td>Shoots a magical arrow with greater or lesser power, depending on the detected activation time.</td>
    </tr>
  </tbody>
</table>

Related: [Subject index](../../Indexes/players.md) · [Reference home](../../INDEX.md)
