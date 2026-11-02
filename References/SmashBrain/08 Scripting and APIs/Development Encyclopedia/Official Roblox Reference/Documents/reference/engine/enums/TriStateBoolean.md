---
title: TriStateBoolean — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TriStateBoolean.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TriStateBoolean.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TriStateBoolean

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TriStateBoolean.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A three-state boolean enumeration used by [PolicyService](../classes/PolicyService.md) to represent a
value that is explicitly `True`, explicitly `False`, or not yet resolved
(`Unknown`).


A three-state boolean that extends a standard boolean with
[TriStateBoolean.Unknown](TriStateBoolean.md) for values not yet determined. Used by
[PolicyService](../classes/PolicyService.md) for region-specific platform states that may be unknown
before policy queries complete. Defaults to [TriStateBoolean.Unknown](TriStateBoolean.md)
until explicitly set.


## Items

### Unknown

Indicates the condition has not yet been determined or resolved; the
default value.


**Value:** 0

### True

Indicates the condition is explicitly true.


**Value:** 1

### False

Indicates the condition is explicitly false.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
