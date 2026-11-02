---
title: SoundGroup — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SoundGroup.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundGroup.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SoundGroup

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundGroup.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [SoundGroup](SoundGroup.md) is used to manage the volume and sound effects on
multiple [Sounds](Sound.md) at once. [Sounds](Sound.md) in the SoundGroup
will have their volume and effects adjusted by the SoundGroup.


A [SoundGroup](SoundGroup.md) is used to manage the volume and effects on multiple
[Sounds](Sound.md) at once. Every sound in the sound group will have its
volume adjusted by the group's [Volume](SoundGroup.md) property which
acts as a multiplier, meaning a [Sound](Sound.md) with volume `0.5` assigned to a
[SoundGroup](SoundGroup.md) with a volume of `0.5` will have an effective volume of
`0.25`.

If the [SoundGroup](SoundGroup.md) has any [SoundEffects](SoundEffect.md) as
children, those effects will be applied to all of the [Sounds](Sound.md) in
the group.

Note that a [Sound](Sound.md) must be added to a [SoundGroup](SoundGroup.md) by setting its
[SoundGroup](Sound.md) property, not by simply parenting the
[Sound](Sound.md) to the [SoundGroup](SoundGroup.md). A [Sound](Sound.md) can only belong to
one [SoundGroup](SoundGroup.md) at a time, although you can nest groups as outlined
[here](../../../sound/groups.md#nesting-soundgroups).

See [Sound Groups](../../../sound/groups.md) for further details on working
with the [SoundGroup](SoundGroup.md) class.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

## Properties

### SoundGroup.Volume

The volume multiplier applied to [Sounds](Sound.md) that are in the
[SoundGroup](SoundGroup.md).


The volume multiplier applied to [Sounds](Sound.md) which belong to the
[SoundGroup](SoundGroup.md). Value can range from `0` to `10`.


**Code Samples:** ["Sound-SoundGroup"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LegacySound"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#soundgroup) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
