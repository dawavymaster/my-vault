---
title: Instance:FindFirstAncestorOfClass — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Instance/methods/Instance:FindFirstAncestorOfClass
owner: Instance
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Instance.yaml
source_sha256: c33d7492848cbfc84df6e94edae30c3dbe128ed8a3303fffb33cf6a05b22731e
member_sha256: bb3e548899fb42dcf393d709d55eed3f72d533729e377cb8d9cc683c1c3f6e1c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Instance.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Instance:FindFirstAncestorOfClass — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#instance) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
Instance:FindFirstAncestorOfClass(className: string) -> Instance?
```

Returns the first ancestor of the [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) whose
[Object.ClassName](../Object/ClassName%20-%20property.md) is equal to the given className.

Returns the first ancestor of the [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) whose
[Object.ClassName](../Object/ClassName%20-%20property.md) is equal to the given className.

This method works upwards, meaning it starts at the instance's immediate
[Instance.Parent](Parent%20-%20property.md) and works up towards the [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md). If no
matching ancestor is found, it returns `nil`.

A common use of this method is finding the [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) a
[BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) belongs to. For example:

```
local model = part:FindFirstAncestorOfClass("Model")
```

This method is a variant of [Instance:FindFirstAncestor()](FindFirstAncestor%20-%20method.md) which
checks the [Object.ClassName](../Object/ClassName%20-%20property.md) property rather than
[Instance.Name](Name%20-%20property.md). [Instance:FindFirstAncestorWhichIsA()](FindFirstAncestorWhichIsA%20-%20method.md) also
exists, using the [Object:IsA()](../Object/IsA%20-%20method.md) method instead to respect class
inheritance.

### Parameters

**className** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Object.ClassName](../Object/ClassName%20-%20property.md) to be looked for.

### Returns

**Result 1** — `Instance?`

The [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) found.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Instance.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Instance#FindFirstAncestorOfClass) · [Exact member record](../../../Records/Members/81acf2e6bd0fef534a8c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
