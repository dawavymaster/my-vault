---
title: BackpackItem — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BackpackItem.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BackpackItem.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BackpackItem

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BackpackItem.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

BackpackItem is an abstract class for backpack items such as HopperBins and
Tools.


BackpackItem is an abstract class for backpack items such as HopperBins and
Tools.


**Inherits:** [Model](Model.md)

**Descendants:** [HopperBin](HopperBin.md), [Tool](Tool.md)

**Tags:** ["NotCreatable"]

**Memory Category:** BaseParts

## Properties

### BackpackItem.TextureContent

The texture icon that is displayed for a tool in the player's backpack.
Only supports asset URIs.


The texture icon that is displayed for a tool in the player's backpack.

This property should be set to the content ID of an image uploaded to the
Roblox website. Only asset URIs are supported for this property.

If this property is left blank, the [Backpack](Backpack.md) GUI will display the
name of the tool instead.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### BackpackItem.TextureId

The texture icon that is displayed for a tool in the player's backpack.


The texture icon that is displayed for a tool in the player's backpack.

This property should be set to the content ID of an image uploaded to the
Roblox website.

If this property is left blank, the [Backpack](Backpack.md) GUI will display the
name of the tool instead.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#backpackitem) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
