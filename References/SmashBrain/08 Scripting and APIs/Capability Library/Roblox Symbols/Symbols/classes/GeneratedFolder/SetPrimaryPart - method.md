---
title: GeneratedFolder:SetPrimaryPart — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GeneratedFolder/methods/GeneratedFolder:SetPrimaryPart
owner: GeneratedFolder
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GeneratedFolder.yaml
source_sha256: 7369cd6be9a26d3c195831f86ed9b05c28a53582d9bdb7ce70b8bcc2a053f92a
member_sha256: c6821b1b8ec9a7e8c733f795e6baed43f6bf678897328bf815c562302da3b6fe
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeneratedFolder.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GeneratedFolder:SetPrimaryPart — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GeneratedFolder.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#generatedfolder) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Folder](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Folder.md).

### Declaration

```text
GeneratedFolder:SetPrimaryPart(part: BasePart) -> ()
```

Specifies which part within the `GeneratedFolder` should be set as the
[PrimaryPart](../Model/PrimaryPart%20-%20property.md) of the [ProceduralModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md).

This method allows a generator module to specify which part within the
`GeneratedFolder` should be set as the
[PrimaryPart](../Model/PrimaryPart%20-%20property.md) of the [ProceduralModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md) that
results get parented to.

Generation of results happens outside of the [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) and doesn't
have direct access to the [ProceduralModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md) instance being
generated. As a result, the generator must use this method instead of
setting the [PrimaryPart](../Model/PrimaryPart%20-%20property.md) directly.

### Parameters

**part** — `BasePart` — [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) inside this `GeneratedFolder` to designate as the
[PrimaryPart](../Model/PrimaryPart%20-%20property.md) of the resulting
[ProceduralModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md).

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeneratedFolder.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GeneratedFolder#SetPrimaryPart) · [Exact member record](../../../Records/Members/62d5ef677a83d261967e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
