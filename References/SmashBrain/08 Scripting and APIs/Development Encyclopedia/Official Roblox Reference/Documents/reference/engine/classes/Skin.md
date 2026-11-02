---
title: Skin — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Skin.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Skin.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Skin

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Skin.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Historically changed the colors of body parts to match the
[Skin.SkinColor](Skin.md) property. Superseded by the [BodyColors](BodyColors.md) class.


The Skin object, when placed into a humanoid model, will change the colors all
body parts of the torso, head, etc, to value of the [Skin.SkinColor](Skin.md)
property.

Superseded by the [BodyColors](BodyColors.md) class.


**Inherits:** [CharacterAppearance](CharacterAppearance.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This object has been deprecated and superseded by `Class.BodyColors`. The Skin
object does not function on R15 characters and should not be used for new
work. `Class.BodyColors` functions with R15 characters and allows the colors
of each limb to be set individually.


**Memory Category:** Instances

## Properties

### Skin.SkinColor

**Type:** BrickColor

**Deprecation Message:** This object has been deprecated and superseded by `Class.BodyColors`. The
Skin object does not function on R15 characters and should not be used for
new work. `Class.BodyColors` functions with R15 characters and allows the
colors of each limb to be set individually.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
