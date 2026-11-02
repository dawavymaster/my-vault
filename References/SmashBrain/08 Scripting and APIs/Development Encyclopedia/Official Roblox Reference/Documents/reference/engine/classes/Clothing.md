---
title: Clothing — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Clothing.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Clothing.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Clothing

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Clothing.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Clothing is the base class for the [Shirt](Shirt.md) and [Pants](Pants.md) clothing
objects.


The base class for clothing objects.


**Inherits:** [CharacterAppearance](CharacterAppearance.md)

**Descendants:** [Pants](Pants.md), [Shirt](Shirt.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### Clothing.Color3

Determines the colorization to be applied to the [Clothing](Clothing.md) texture.


This property determines the colorization to be applied to the
[Clothing](Clothing.md) texture. The default colorization value is
[Color3.new(1, 1, 1)](../datatypes/Color3.md) (white), at which no colorization
occurs.

This property is useful for creating outfits that have many different
color variations but share the same basic look, possibly for a character
creator in a roleplaying game or generating a lot of different varied
NPCs.

See also [ShirtGraphic.Color3](ShirtGraphic.md) which determines the colorization to
be applied to the [ShirtGraphic](ShirtGraphic.md) texture.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#clothing) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
