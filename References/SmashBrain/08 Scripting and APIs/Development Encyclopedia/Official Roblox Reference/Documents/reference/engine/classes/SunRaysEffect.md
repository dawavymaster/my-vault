---
title: SunRaysEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SunRaysEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SunRaysEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SunRaysEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SunRaysEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Renders dynamic rays from the sun.


The **SunRaysEffect** renders a halo of light around sun. The halo is
shaped/blocked by world objects between the [Workspace.CurrentCamera](Workspace.md)
and the sun.

Like other post-processing effects, **SunRaysEffect** will only work while
[Enabled](PostEffect.md) and when parented to [Lighting](Lighting.md) or
[Workspace.CurrentCamera](Workspace.md). Also, it may not render on low-end devices,
and it may render differently depending on your Studio settings (see the
**Quality Level** settings in **Rendering** &rarr; **Performance**).

For more details on this effect and others, see
[Post-Processing Effects](../../../environment/post-processing-effects.md).


**Inherits:** [PostEffect](PostEffect.md)

**Memory Category:** Instances

## Properties

### SunRaysEffect.Intensity

Determines the opacity of the sun rays.


Intensity determines the opacity of the sun rays. Values closer to 0 are
less visible, while values closer to 1 become more visible.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### SunRaysEffect.Spread

Determines how wide the sun rays will spread out.


Spread determines how wide the sun rays will spread across the sky. Its
value should be set between 0 and 1 as values outside that range have
undefined behavior.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#sunrayseffect) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
