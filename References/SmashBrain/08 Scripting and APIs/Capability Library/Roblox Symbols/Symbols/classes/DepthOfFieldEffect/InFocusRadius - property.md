---
title: DepthOfFieldEffect.InFocusRadius — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DepthOfFieldEffect/properties/DepthOfFieldEffect.InFocusRadius
owner: DepthOfFieldEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DepthOfFieldEffect.yaml
source_sha256: 2b008107bdb123e7ef2b009ea784b9498b912a245c9099627194d41e22ab24e0
member_sha256: 0c42f60fc555151b1214fb5f49d8302059e4294cd7d9f3cdd700a0fde1d79204
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DepthOfFieldEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DepthOfFieldEffect.InFocusRadius — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DepthOfFieldEffect.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#depthoffieldeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [PostEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PostEffect.md).

### Declaration

```text
DepthOfFieldEffect.InFocusRadius: float
```

Controls the distance away from the
[FocusDistance](FocusDistance%20-%20property.md) where no blur is
applied.

Controls the distance away from the
[FocusDistance](FocusDistance%20-%20property.md) (on both sides)
where no blur is applied. Measured in studs.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/DepthOfFieldEffect/Depth-Of-Field-Diagram.svg)

**Type:** `float`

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
  "category": "State",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DepthOfFieldEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DepthOfFieldEffect#InFocusRadius) · [Exact member record](../../../Records/Members/7bcbce2e8319475aef86.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
