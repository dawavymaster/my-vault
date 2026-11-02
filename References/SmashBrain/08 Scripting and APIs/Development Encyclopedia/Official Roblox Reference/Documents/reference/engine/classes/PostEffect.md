---
title: PostEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PostEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PostEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PostEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PostEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Abstract base class for post-processing effects.


PostEffect is an abstract base class for post-processing effects, such as
[BloomEffect](BloomEffect.md) and [ColorCorrectionEffect](ColorCorrectionEffect.md). They change how the
world looks **after** it has been rendered. They do not affect
[GuiObjects](GuiObject.md). Objects of this kind should be parented to the
[Lighting](Lighting.md) or the [Workspace.CurrentCamera](Workspace.md) in order to work.

It should also be noted that some post-processing effects will work
differently or **not at all** when Roblox is set to a low
[QualityLevel](RenderSettings.md) (or
[EditQualityLevel](RenderSettings.md) in Studio). On some
low-end devices, faster rendering algorithms may be used. By default, these
quality settings are set to Automatic, so if you aren't seeing post-processing
effects you should check Roblox's settings under the "Rendering" section. It
may be necessary to override the automatic behavior temporarily in order to
preview post-processing effects.


**Inherits:** [Instance](Instance.md)

**Descendants:** [BloomEffect](BloomEffect.md), [BlurEffect](BlurEffect.md), [ColorCorrectionEffect](ColorCorrectionEffect.md), [ColorGradingEffect](ColorGradingEffect.md), [DepthOfFieldEffect](DepthOfFieldEffect.md), [SunRaysEffect](SunRaysEffect.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### PostEffect.Enabled

Toggles whether or not the PostEffect is enabled.


Toggles whether or not the PostEffect is enabled.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
