---
title: Accoutrement — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Accoutrement.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Accoutrement.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Accoutrement

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Accoutrement.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that can attach to a player's character.


An Accoutrement welds its child [part](Part.md) called "Handle" to the
player's character. You can change the position and rotation of the Handle
part using the [AttachmentPos](Accoutrement.md),
[Right](Accoutrement.md),
[Forward](Accoutrement.md), and
[Up](Accoutrement.md) properties.

Parts descending from an accoutrement are massless when attach to other parts
(e.g. with a Weld) as long as they are not the root part of the assembly that
[GetRootPart()](BasePart.md) returns.
[GetMass()](BasePart.md) returns 0 for parts in this case, and it
doesn't add to the total mass or rotational inertia of the Assembly.

This doesn't apply to a part descending from an accoutrement when an
accoutrement welds to another part that is massless or one if its parts
otherwise becomes root. This also doesn't apply for the root part, and it has
mass like a normal part.


**Inherits:** [Instance](Instance.md)

**Descendants:** [Accessory](Accessory.md), [Hat](Hat.md)

**Memory Category:** Instances

## Properties

### Accoutrement.AttachmentForward

Sets the offset position of the object on the Player.


Sets the offset position of the object on the Player.


**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### Accoutrement.AttachmentPoint

The exact CFrame of the Accoutrement.


The exact CFrame of the Accoutrement.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Accoutrement.AttachmentPos

Sets the position of the object on the Player.


Sets the position of the object on the Player.


**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### Accoutrement.AttachmentRight

Sets the offset position of the object on the Player.


Sets the offset position of the object on the Player.


**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### Accoutrement.AttachmentUp

Sets the offset position of the object on the Player.


Sets the offset position of the object on the Player.


**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
