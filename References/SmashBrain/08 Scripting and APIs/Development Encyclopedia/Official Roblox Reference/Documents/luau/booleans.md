---
title: Booleans — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: luau/booleans.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/luau/booleans.md
license: CC-BY-4.0 prose; MIT code samples
---

# Booleans

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/luau/booleans.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **boolean** data type, or `bool`, has a value of either `true` or `false`.

## Conditionals

If a value isn't `false` or `nil`, Luau evaluates it as `true` in [conditional statements](control-structures.md#if-statements). Unlike many other languages, Luau considers both zero and the empty string as `true`.

## Operators

You can formulate complex conditions with [relational](operators.md#relational) and [logical](operators.md#logical) operators.

Related: [Subject index](../../Indexes/luau.md) · [Reference home](../../INDEX.md)
