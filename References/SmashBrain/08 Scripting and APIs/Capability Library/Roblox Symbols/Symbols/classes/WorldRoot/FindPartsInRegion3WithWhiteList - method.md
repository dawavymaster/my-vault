---
title: WorldRoot:FindPartsInRegion3WithWhiteList — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WorldRoot/methods/WorldRoot:FindPartsInRegion3WithWhiteList
owner: WorldRoot
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WorldRoot.yaml
source_sha256: 6f49529f617f2c423fc5d5c71028e68d8c181f3ef31ad6fb26a6a05e7c262f2b
member_sha256: f6bc13925667e3590093a5ee6d9c588e5baa3b526503c049b1c178d0239c76b8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WorldRoot:FindPartsInRegion3WithWhiteList — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WorldRoot.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#worldroot) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
WorldRoot:FindPartsInRegion3WithWhiteList(region: Region3, whitelistDescendantsTable: Instances, maxParts: int = 20) -> List<BasePart>
```

Returns an array of [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) in the given
[Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) that are in, or descendant of an entry in, the given
inclusion list.

Returns an array of [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) in the given
[Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) that are in, or descendant of an entry in, the given
inclusion list.

If a `nil` value is given in the inclusion list, instances after this
value will not be ignored. If no [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) are found, an
empty array will be returned.

This function is a variant of [WorldRoot:FindPartsInRegion3()](FindPartsInRegion3%20-%20method.md) with
the addition of an inclusion list. This allows the developer to include
only certain [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) or [Models](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) in the
search. Those looking to find [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) in a
[Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) using an exclusion list should use
[WorldRoot:FindPartsInRegion3WithIgnoreList()](FindPartsInRegion3WithIgnoreList%20-%20method.md).

### Deprecation notice

This function has been deprecated. Use
[WorldRoot:GetPartBoundsInBox()](GetPartBoundsInBox%20-%20method.md) along with [OverlapParams](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/OverlapParams.md)
for new work.

### Parameters

**region** — `Region3` — [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md) to be checked.

**whitelistDescendantsTable** — `Instances`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of objects to check.

**maxParts** — `int`

Default field: `20`.

The maximum number of [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) to be returned.

### Returns

**Result 1** — `List<BasePart>` — [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)

An array of [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) within the [Region3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Region3.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot#FindPartsInRegion3WithWhiteList) · [Exact member record](../../../Records/Members/fd6c406ec41b33510523.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
