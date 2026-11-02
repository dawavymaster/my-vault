---
title: BlurEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BlurEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BlurEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BlurEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BlurEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a blur to the entire game world.


The **BlurEffect** applies a Gaussian blur to the entire rendered game world.
The strength of the blur is controlled by the [BlurEffect.Size](BlurEffect.md). Only
one **BlurEffect** can be applied at once (the instance with the greatest
[Size](BlurEffect.md) takes priority).

Like other post-processing effects, **BlurEffect** will only work while
[Enabled](PostEffect.md) and when parented to [Lighting](Lighting.md) or
[Workspace.CurrentCamera](Workspace.md). Also, it may render differently on low-end
devices and/or depending on your Studio settings (see the **Quality Level**
settings in **Rendering** &rarr; **Performance**).

For more details on this effect and others, see
[Post-Processing Effects](../../../environment/post-processing-effects.md).


**Inherits:** [PostEffect](PostEffect.md)

**Memory Category:** Instances

## Properties

### BlurEffect.Size

Determines the blur radius.


Size controls the blur radius, measured in pixels. The larger the size,
the blurrier the screen will become.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#blureffect) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
