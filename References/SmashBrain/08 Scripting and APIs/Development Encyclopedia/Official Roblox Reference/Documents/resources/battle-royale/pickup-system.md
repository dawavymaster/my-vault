---
title: Pickup system — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/battle-royale/pickup-system.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/battle-royale/pickup-system.md
license: CC-BY-4.0 prose; MIT code samples
---

# Pickup system

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/battle-royale/pickup-system.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The Roblox Battle Royale **pickup system** lets players pick up different kinds of objects, although it's currently only used for weapon pickups. In game, weapons are spawned around the game map and — when players get close enough — an on-screen key/action/button prompt appears along with the weapon name and description.

[Upstream media: Battle Royale Weapon Example](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-Weapon-Pickup.jpg)



Roblox Battle Royale uses the [Weapons Kit](../weapons-kit.md), so please consult its documentation for details and customization options.



## Structure

There are several important folders related to the pickup system. Make sure that these folders are set up correctly in your project:

- `Workspace/PickupSpawners` — Contains pickup spawner [Parts](../../reference/engine/classes/Part.md) which tell the system where to place visual pickup [Models](../../reference/engine/classes/Model.md) (see the next point). Note that these spawners are **not required** to be in this folder since the system looks for parts tagged with the **PickupSpawner** tag instead of the folder path.

  [Upstream media: Pickup Spawners](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-PickupSpawners.png)

     

     Pickup spawners can be placed at any physical location in the game, but they will choose a weapon **randomly** from `ReplicatedStorage/Assets/Weapons` and use the name-matched pickup model as a visual representation.
     


- `ReplicatedStorage/Assets/Weapons` — Contains the weapons (functional [Tools](https://create.roblox.com/docs/reference/engine/classes/Tool.md%29) that the pickup system grants when a weapon pickup is activated.

  [Upstream media: Battle Royale Items](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-Weapons.png)

- `ReplicatedStorage/Assets/Pickups` — Contains the pickup [Models](../../reference/engine/classes/Model.md) that the system will place at pickup spawners in the game world. **These should be visual models only**, not functional weapon Tools.

  [Upstream media: Battle Royale Pickups](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-Pickups.png)

## Add new pickups

As noted above, pickups require both a functional [Tool](../../reference/engine/classes/Tool.md) and a visual [Model](../../reference/engine/classes/Model.md) that will be spawned in the game world.

### Tool

1. Create a [Tool](../../reference/engine/classes/Tool.md) and give it a unique name. You can create new weapons based upon those in the [Weapons Kit](../weapons-kit.md) or take tools from the [Toolbox](../../projects/assets/toolbox.md).
2. Place the [Tool](../../reference/engine/classes/Tool.md) in `ReplicatedStorage/Assets/Weapons`.

   [Upstream media: Battle Royale New Weapon](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-New-Weapon.png)

### Model

1. Create a [Model](../../reference/engine/classes/Model.md) for the visual pickup and give it the **same name** as you gave the [Tool](../../reference/engine/classes/Tool.md).
2. Through the [Tags](../../studio/properties.md#instance-tags) section of its properties, apply the following tags to the model:

   - **Action**
   - **Pickup**
   - **WeaponPickup**
   - **WeaponSystemIgnore**
   - One of the rarity tags as outlined in [Rarity](#rarity).

3. Place the model in `ReplicatedStorage/Assets/Pickups`.

   [Upstream media: Battle Royale New Pickup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-New-Pickup.png)

### Rarity

Pickup rarity is not defined by any mathematical formula, but you can associate an on-screen GUI like those pictured below to suggest an item's rarity.

1. Open the `ReplicatedFirst/Configurations/RarityConfiguration` script. This script contains tables for each rarity category, each of which includes a color value (`Color`) for the pickup's particle effect and an asset ID (`Image`) for the on-screen GUI background. For each GUI:

   - The item name will appear as the model/weapon name.
   - The description will appear as the rarity name (such as **Epic**) plus **Item**.

   The default rarities are as follows, but feel free to define your own.

   <table>
   <thead>
    <tr>
      <th>Rarity</th>
      <th>GUI</th>
    </tr>
   </thead>
   <tbody>
    <tr>
      <td>Common</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-Item-Common.png)</td>
    </tr>
    <tr>
      <td>Uncommon</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-Item-Uncommon.png)</td>
    </tr>
    <tr>
      <td>Rare</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-Item-Rare.png)</td>
    </tr>
    <tr>
      <td>Epic</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-Item-Epic.png)</td>
    </tr>
    <tr>
      <td>Legendary</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-Item-Legendary.png)</td>
    </tr>
    <tr>
      <td>Special</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/pickup-system/Battle-Royale-Item-Special.png)</td>
    </tr>
   </tbody>
   </table>

2. For the pickup [Model](../../reference/engine/classes/Model.md) you created previously (located in `ReplicatedStorage/Assets/Pickups`), assign one of the tags you've defined in the `RarityConfiguration` script.

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
