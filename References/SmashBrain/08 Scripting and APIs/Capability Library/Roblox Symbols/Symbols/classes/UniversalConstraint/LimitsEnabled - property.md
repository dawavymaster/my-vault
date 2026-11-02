---
title: UniversalConstraint.LimitsEnabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UniversalConstraint/properties/UniversalConstraint.LimitsEnabled
owner: UniversalConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UniversalConstraint.yaml
source_sha256: a5c8535dfbf89da65ddaa2f2a6bb42dec1318ac1ceebe6e96cfb5522771c162f
member_sha256: 534a9b72c0f4a142f5d0793f8f34c932b92c2172cab54418eefc3016f7972f11
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniversalConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UniversalConstraint.LimitsEnabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UniversalConstraint.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#universalconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
UniversalConstraint.LimitsEnabled: boolean
```

Determines whether the angular motion of attachments' primary axes is
limited.

This property, when enabled, limits the relative angular motion of the
primary axes of attachments through a cone constraint. The default value
is false.

**Type:** `boolean`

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
  "category": "Universal",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Physics"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniversalConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UniversalConstraint#LimitsEnabled) · [Exact member record](../../../Records/Members/b43d234db3fff73db308.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
