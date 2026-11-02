---
title: DigitsRigDescriptionSide — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DigitsRigDescriptionSide.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DigitsRigDescriptionSide.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DigitsRigDescriptionSide

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DigitsRigDescriptionSide.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies which hand side a [DigitsRigDescription](../classes/DigitsRigDescription.md) instance is assigned
to.


Identifies the hand that a [DigitsRigDescription](../classes/DigitsRigDescription.md) maps to within a
character rig. The animation system routes finger-joint data by this value; an
instance whose [DigitsRigDescription.Side](../classes/DigitsRigDescription.md) is
[DigitsRigDescriptionSide.None](DigitsRigDescriptionSide.md) is skipped. Defaults to
[DigitsRigDescriptionSide.None](DigitsRigDescriptionSide.md).


## Items

### None

The [DigitsRigDescription](../classes/DigitsRigDescription.md) has not been assigned to a hand side and
is skipped by the animation system.


**Value:** 0

### Left

The [DigitsRigDescription](../classes/DigitsRigDescription.md) is assigned to the left hand.


**Value:** 1

### Right

The [DigitsRigDescription](../classes/DigitsRigDescription.md) is assigned to the right hand.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
