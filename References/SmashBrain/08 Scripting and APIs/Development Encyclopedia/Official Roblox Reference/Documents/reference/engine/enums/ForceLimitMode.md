---
title: ForceLimitMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ForceLimitMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ForceLimitMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ForceLimitMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ForceLimitMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The **ForceLimitMode** enum determines how the maximum force for a constraint
is specified and how that limit is enforced by the constraint.


This enum is used to determine how the maximum force for a constraint is
specified and how that limit will be enforced by the constraint.


## Items

### Magnitude

A single number is used to specify the magnitude of the maximum constraint
force. The constraint will ensure that the force it applies will have a
magnitude that is less than this limit.


**Value:** 0

### PerAxis

A vector is used to specify the maximum force value along each axis of a
given reference frame. The constraint will ensure that each component of
the force will have an absolute value that's less than the corresponding
vector entry.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
