---
title: TrussPart — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TrussPart.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TrussPart.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TrussPart

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TrussPart.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Similar to a [Part](Part.md) but with a different visual
[Style](TrussPart.md) and the important distinction that default
characters are able to climb it.


A `TrussPart` is similar to a [Part](Part.md) but with a different visual
[Style](TrussPart.md) and the important distinction that default
characters are able to climb it.

This part type has significantly more restrictive size limitations than other
parts; it must be `2*2*n` studs where `n` is a multiple of `2` with a maximum
of `512`.

Additionally, this part type does not support styling through the addition of
[Decals](Decal.md) or [Textures](Texture.md). If you wish to create a
textured and "climbable" [BasePart](BasePart.md) but also utilize the climbing
behavior of `TrussPart`, consider setting the
[Transparency](BasePart.md) of the `TrussPart` to `1` to make
it invisible, set [CanCollide](BasePart.md) on the
[BasePart](BasePart.md) to `false`, and then align the climbable surface of the
mesh/model with that of the `TrussPart`.


**Inherits:** [BasePart](BasePart.md)

**Memory Category:** Instances

## Properties

### TrussPart.Style

Sets what the truss looks like.


Sets what the truss looks like, from the following options:

- [Style.AlternatingSupports](../enums/Style.md)
- [Style.BridgeStyleSupports](../enums/Style.md)
- [Style.NoSupports](../enums/Style.md)


**Type:** Style

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Part

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#trusspart) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
