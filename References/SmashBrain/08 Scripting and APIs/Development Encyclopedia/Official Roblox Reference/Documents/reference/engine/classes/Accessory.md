---
title: Accessory — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Accessory.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Accessory.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Accessory

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Accessory.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An item that a Character can wear.


The Accessory Instance is the parent Instance of all accessories (regardless
of their specific accessory type). It typically has a child Handle with a
child Attachment and a WrapLayer in the case of Layered Clothing.

The Accessory class is the successor to the legacy Hat system. It's
cross-compatible with both the legacy R6 character system and the new R15
character system.

If you insert an [Attachment](Attachment.md) into the Accessory's Handle with the same
name as an [Attachment](Attachment.md) in one of the character's limbs, they connect
and ignore properties inherited from the [Accoutrement](Accoutrement.md) class.
Otherwise, the Accessory functions identically to a [Hat](Hat.md).

Note: If there are two matching `Attachments`, the resulting [Weld](Weld.md) is a
child of the Accessory's Handle. This differs from the legacy behavior of Hats
where the Weld is always a child of the Head of the character.


**Inherits:** [Accoutrement](Accoutrement.md)

**Memory Category:** Instances

## Properties

### Accessory.AccessoryType

Specifies the AccessoryType of the Accessory (eg. Hat, Tshirt, Waist).


Specifies the AccessoryType of the Accessory. Is
[AccessoryType.Unknown](../enums/AccessoryType.md) unless you equip the Accessory
through the player spawning process or
[Humanoid:ApplyDescriptionAsync()](Humanoid.md). If available on the Marketplace,
you can set [AccessoryType](../enums/AccessoryType.md) to categorize the Accessory item (for
example, "Hat" or "Face").


**Type:** AccessoryType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#accessory) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
