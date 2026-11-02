---
title: Tween — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Tween.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Tween.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Tween

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Tween.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The [Tween](Tween.md) object controls the playback of an interpolation.


The [Tween](Tween.md) object controls the playback of an interpolation. Creating
and configuring a [Tween](Tween.md) is done with the [TweenService:Create()](TweenService.md)
function; [Instance.new()](../datatypes/Instance.md) cannot be used for this particular object.

Note that while the configuration of a tween can be accessed after a tween has
been created, it can not be modified. If new goals are needed for an
interpolation, a new [Tween](Tween.md) must be created.

Also note that multiple tweens can be played on the same object at the same
time, but they must not be interpolating the same property. If two tweens
attempt to modify the same property, the initial tween will be cancelled and
overwritten by the most recent tween.


**Inherits:** [TweenBase](TweenBase.md)

**Memory Category:** Instances

**Code Samples:** ["Tween-Creation"]

## Properties

### Tween.Instance

Read-only property that points to the [Instance](Instance.md) whose properties
are being interpolated by the tween.


This property of a [Tween](Tween.md) (read-only) points to the
[Instance](Instance.md) whose properties are being interpolated.


**Code Samples:** ["Tween-Instance"]

**Type:** Instance

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### Tween.TweenInfo

Read-only property that includes information on how the interpolation of
the [Tween](Tween.md) is to be carried out.


Read-only property that includes information on how the interpolation of
the [Tween](Tween.md) is to be carried out, using the [TweenInfo](../datatypes/TweenInfo.md)
data type.


**Code Samples:** ["TweenInfo"]

**Type:** TweenInfo

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#tween) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
