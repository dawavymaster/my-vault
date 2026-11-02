---
title: Minimap system — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/battle-royale/minimap-system.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/battle-royale/minimap-system.md
license: CC-BY-4.0 prose; MIT code samples
---

# Minimap system

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/battle-royale/minimap-system.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The minimap shows a subset of the world map at the top-right corner of the player's screen. It also displays an indicator to show where you are, where the delivery vehicle is, and where your teammates are when playing in team mode. Lastly, it shows the current state of the [storm](the-storm.md) and where the storm will be next so players know how to avoid it.

[Upstream media: Minimap example](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/minimap-system/Battle-Royale-Minimap.jpeg)

Players can toggle between the minimap and world map by pressing <kbd>M</kbd> on a keyboard, pressing up on a gamepad's DPad, or by touching the minimap on touchscreens.

## Structure

The minimap is simply an [ImageLabel](../../reference/engine/classes/ImageLabel.md) that displays a previously-generated image and uses [CollectionService](../../reference/engine/classes/CollectionService.md) to show the position of objects with specific tags. All of the UI objects used for the minimap are inside of the minimap screen GUI located in `ReplicatedStorage/Assets/GuiObjects`.

[Upstream media: Minimap Objects](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/minimap-system/Battle-Royale-Minimap-Objects.png)

## Add indicators

To add new indicators that show up on the minimap, complete these steps:

1. Through the [Tags](../../studio/properties.md#instance-tags) section of its properties, apply a custom tag to the workspace object that you want to show up on the minimap.

2. Add the [ImageLabel](../../reference/engine/classes/ImageLabel.md) you want to represent the object as a child of `ReplicatedStorage/Assets/GuiObjects/minimap/mapframe` and give it a unique name.

3. Inside of `ReplicatedStorage/Libraries/Guis/MinimapGui`, locate the `MinimapGui.start()` function. Inside it, register the tag as shown below, where tag is the tag you registered in step #1 and `indicatorLabel` is the name of the [ImageLabel](../../reference/engine/classes/ImageLabel.md) you added in step #2.

   ```lua
   function MinimapGui.start(teamDividingAngle)

   	while not _setupFinished do
   		task.wait()
   	end

   	MinimapGui.addMapTag("DeliveryVehicle", "Bus")
   	MinimapGui.addMapTag(Util._clientFocusTag, "LocalPlayerLocation")
   	MinimapGui.addMapTag("Player")
   	MinimapGui.addMapTag("Vehicle", "VehicleLocation")
   	MinimapGui.addMapTag(tag, indicatorLabel)
   ```

## Customize the minimap

To customize the minimap or use the minimap system with your own map and minimap image, you can change these values in `ReplicatedFirst/Configurations/MainConfiguration`:

<table>
<thead>
  <tr>
    <th>Variable</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>`map_size`</td>
    <td>The size of one edge of your map in studs. Note the minimap assumes your map is square and that the map center is located at this world point: `Vector3.new(map_size, 0, map_size`).</td>
  </tr>
  <tr>
    <td>`minimap_width`</td>
    <td>Width in [UDim](../../reference/engine/datatypes/UDim.md) scale of the minimap on the player's screen.</td>
  </tr>
  <tr>
    <td>`minimap_height`</td>
    <td>Height in [UDim](../../reference/engine/datatypes/UDim.md) scale of the minimap on the player's screen.</td>
  </tr>
  <tr>
    <td>`minimap_zoom`</td>
    <td>Amount the minimap is zoomed in on the world map.</td>
  </tr>
  <tr>
    <td>`worldmap_width`</td>
    <td>Width in [UDim](../../reference/engine/datatypes/UDim.md) scale of the world map on the player's screen.</td>
  </tr>
  <tr>
    <td>`worldmap_height`</td>
    <td>Width in [UDim](../../reference/engine/datatypes/UDim.md) scale of the world map on the player's screen.</td>
  </tr>
  <tr>
    <td>`worldmap_zoom`</td>
    <td>Amount the world map is zoomed in on the worldmap.</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
