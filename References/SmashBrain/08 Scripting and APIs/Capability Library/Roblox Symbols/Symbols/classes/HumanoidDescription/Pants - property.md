---
title: HumanoidDescription.Pants — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HumanoidDescription/properties/HumanoidDescription.Pants
owner: HumanoidDescription
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HumanoidDescription.yaml
source_sha256: 931298b3b1c184fdb779a64e5e7ffd98f9dd0b972033f6a35265867d30df0a4e
member_sha256: a4502cc469d2076f833053e880eabbc16c6addb55ce799d4998972e947ff6c3e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidDescription.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HumanoidDescription.Pants — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoiddescription) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HumanoidDescription.Pants: int64
```

Determines the [PantsTemplate](../Pants/PantsTemplate%20-%20property.md) used by a
[Pants](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Pants.md) instance.

**Pants** determines the [PantsTemplate](../Pants/PantsTemplate%20-%20property.md) used by
a [Pants](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Pants.md) instance when [Humanoid:ApplyDescriptionAsync()](../Humanoid/ApplyDescriptionAsync%20-%20method.md) is
called on a [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md). The asset type must be for **Pants**, not a
**Decal** or **Image**.

#### See Also

- [HumanoidDescription System](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/characters/appearance.md),
  for more information on [HumanoidDescription](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md).
- [Shirt](Shirt%20-%20property.md), a similar property which
  applies to a [Shirt](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Shirt.md) object
- [TorsoColor](TorsoColor%20-%20property.md),
  [LeftLegColor](LeftLegColor%20-%20property.md) and
  [RightLegColor](RightLegColor%20-%20property.md), which can
  change the color of the body parts underneath the pants texture

**Type:** `int64`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Clothes",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidDescription.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription#Pants) · [Exact member record](../../../Records/Members/208fe98bbe990a014bc5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
