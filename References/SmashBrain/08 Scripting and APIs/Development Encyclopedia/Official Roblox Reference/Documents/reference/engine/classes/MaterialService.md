---
title: MaterialService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MaterialService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MaterialService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MaterialService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MaterialService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The game service responsible for managing materials.


MaterialService is the game service responsible for managing materials. It is
the container for global [MaterialVariant](MaterialVariant.md) instances.
[MaterialVariant](MaterialVariant.md) can be child or descendant of MaterialService. For
each base Material type, MaterialService internally keeps a set of
MaterialVariant references. [MaterialVariant.Name](MaterialVariant.md) is the key to access
it. The [MaterialVariant.Name](MaterialVariant.md) and [MaterialVariant.BaseMaterial](MaterialVariant.md)
are combined to work as an identifier. If more than one MaterialVariant object
has the same name and BaseMaterial under MaterialService, only one of them can
be used.

MaterialService has some (Material)Name properties. Assigning a
MaterialVariant Name replaces the built-in material with the specified
MaterialVariant. If the MaterialService can't find a matching MaterialVariant,
it falls back to built-in material. Note BaseMaterial should also match, for
example, a MaterialVariant with BaseMaterial Grass can only be assigned to
MaterialService.GrassName, not AsphaltName or any other names. These
properties are not scriptable but can read and write using
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) function.

MaterialService has a [MaterialService.Use2022Materials](MaterialService.md) property that
switches between legacy materials and new materials introduced in year 2022.
Because legacy and user-generated (new) terrain materials use different
encoding, using legacy terrain materials and MaterialVariant at the same time
has a performance penalty. If your game is using pre-2022 terrain materials,
avoid overriding any built-in materials. Migrate to 2022 materials if
possible.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Properties

### MaterialService.AsphaltName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Asphalt.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Asphalt. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Asphalt. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.BasaltName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Basalt.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Basalt. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Basalt. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.BrickName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Brick.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Brick. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Brick. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.CardboardName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Cardboard.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Cardboard. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Cardboard. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.CarpetName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Carpet.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Carpet. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Carpet. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.CeramicTilesName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in CeramicTiles.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in CeramicTiles.
The Specified MaterialVariant must have
[MaterialVariant.BaseMaterial](MaterialVariant.md) set to CeramicTiles. This property is
not scriptable; use [MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.ClayRoofTilesName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in ClayRoofTiles.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in ClayRoofTiles.
The Specified MaterialVariant must have
[MaterialVariant.BaseMaterial](MaterialVariant.md) set to ClayRoofTiles. This property
is not scriptable; use [MaterialService:GetBaseMaterialOverride()](MaterialService.md)
and [MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.CobblestoneName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Cobblestone.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Cobblestone. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Cobblestone. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.ConcreteName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Concrete.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Concrete. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Concrete. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.CorrodedMetalName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in CorrodedMetal.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in CorrodedMetal.
The Specified MaterialVariant must have
[MaterialVariant.BaseMaterial](MaterialVariant.md) set to CorrodedMetal. This property
is not scriptable; use [MaterialService:GetBaseMaterialOverride()](MaterialService.md)
and [MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.CrackedLavaName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in CrackedLava.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in CrackedLava. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to CrackedLava. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.DiamondPlateName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in DiamondPlate.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in DiamondPlate.
The Specified MaterialVariant must have
[MaterialVariant.BaseMaterial](MaterialVariant.md) set to DiamondPlate. This property is
not scriptable; use [MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.FabricName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Fabric.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Fabric. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Fabric. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.FoilName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Foil.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Foil. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Foil. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.GlacierName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Glacier.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Glacier. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Glacier. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.GraniteName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Granite.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Granite. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Granite. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.GrassName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Grass.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Grass. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Grass. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.GroundName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Ground.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Ground. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Ground. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.IceName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Ice.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Ice. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Ice. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.LeafyGrassName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in LeafyGrass.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in LeafyGrass. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to LeafyGrass. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.LeatherName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Leather.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Leather. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Leather. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.LimestoneName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Limestone.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Limestone. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Limestone. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.MarbleName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Marble.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Marble. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Marble. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.MetalName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Metal.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Metal. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Metal. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.MudName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Mud.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Mud. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Mud. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.PavementName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Pavement.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Pavement. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Pavement. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.PebbleName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Pebble.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Pebble. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Pebble. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.PlasterName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Plaster.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Plaster. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Plaster. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.PlasticName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Plastic.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Plastic. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Plastic. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.RockName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Rock.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Rock. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Rock. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.RoofShinglesName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in RoofShingles.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in RoofShingles.
The Specified MaterialVariant must have
[MaterialVariant.BaseMaterial](MaterialVariant.md) set to RoofShingles. This property is
not scriptable; use [MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.RubberName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Rubber.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Rubber. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Rubber. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.SaltName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Salt.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Salt. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Salt. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.SandName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Sand.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Sand. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Sand. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.SandstoneName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Sandstone.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Sandstone. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Sandstone. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.SlateName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Slate.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Slate. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Slate. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.SmoothPlasticName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in SmoothPlastic.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in SmoothPlastic.
The Specified MaterialVariant must have
[MaterialVariant.BaseMaterial](MaterialVariant.md) set to SmoothPlastic. This property
is not scriptable; use [MaterialService:GetBaseMaterialOverride()](MaterialService.md)
and [MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.SnowName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Snow.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Snow. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Snow. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.Use2022Materials

Switch built-in material pack.


When it's false, built-in materials use the material pack before 2022.
When it's true, built-in materials use the material pack released in 2022.


**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Pack

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Material"]

### MaterialService.WoodName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in Wood.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in Wood. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to Wood. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

### MaterialService.WoodPlanksName

Specify [MaterialVariant](MaterialVariant.md) name to override built-in WoodPlanks.


Specify [MaterialVariant](MaterialVariant.md) name to override built-in WoodPlanks. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](MaterialVariant.md)
set to WoodPlanks. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](MaterialService.md) to access it from
scripts.


**Type:** string

**Tags:** ["NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Material Overrides

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Material"]

## Methods

### MaterialService:GetBaseMaterialOverride

Get the override [MaterialVariant](MaterialVariant.md) name of specified Material type.


Get the override [MaterialVariant](MaterialVariant.md) name of specified Material type.


**Parameters**

- material (`Material`): Material type to be fetched.


**Returns**

- result (`string`): MaterialVariant name currently set as override.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Material"]

### MaterialService:GetMaterialVariant

Get the effective MaterialVariant reference given a name and Material.


Get the effective MaterialVariant reference given a MaterialVariant name
and BaseMaterial. This MaterialVariant must be a descendant of
MaterialService. Returns `nil` if no matching instance exists.


**Parameters**

- material (`Material`): BaseMaterial of MaterialVariant.


- name (`string`): Name of MaterialVariant.


**Returns**

- result (`MaterialVariant`): A MaterialVariant instance that matches parameters.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Material"]

### MaterialService:SetBaseMaterialOverride

Set a [MaterialVariant](MaterialVariant.md) name that overrides a built-in material.


Set a [MaterialVariant](MaterialVariant.md) name that overrides a built-in material.


**Parameters**

- material (`Material`): The Material type to be changed.


- name (`string`): Name of the MaterialVariant object.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Material"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#materialservice) — 42 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
