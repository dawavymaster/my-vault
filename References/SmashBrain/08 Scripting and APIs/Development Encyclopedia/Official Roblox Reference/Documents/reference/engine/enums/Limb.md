---
title: Limb — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/Limb.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Limb.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Limb

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Limb.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes which limb a particular Instance belongs to (assuming the Instance
is part of a Humanoid).


Describes which limb a particular Instance belongs to (assuming the Instance
is part of a Humanoid). Passing an Instance to the Humanoid:GetLimb() function
will return the Limb for the Instance.


## Items

### Head

If the limb is a part of the Humanoid's Head.


**Value:** 0

### Torso

If the limb is a part of the Humanoid's Torso. This includes UpperTorso
and LowerTorso for R15 rigs.


**Value:** 1

### LeftArm

If the limb is a part of the Humanoid's Left Arm. This includes
UpperLeftArm, LowerLeftArm, and LeftHand for R15 rigs.


**Value:** 2

### RightArm

If the limb is a part of the Humanoid's Right Arm. This includes
UpperRightArm, LowerRightArm and RightHand for R15 rigs.


**Value:** 3

### LeftLeg

If the limb is a part of the Humanoid's Left Leg. This includes
UpperLeftLeg, LowerLeftLeg and LeftFoot for R15 rigs.


**Value:** 4

### RightLeg

If the limb is a part of the Humanoid's Right Leg. This includes
UpperRightLeg, LowerRightLeg, and RightFoot for R15 rigs.


**Value:** 5

### Unknown

If a part is not a limb (e.g. running the [Humanoid:GetLimb()](../classes/Humanoid.md)
function and passing it an accessory which is a sibling of the Humanoid
will return this value).


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
