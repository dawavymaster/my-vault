---
title: TestService:Checkpoint — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TestService/methods/TestService:Checkpoint
owner: TestService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TestService.yaml
source_sha256: 2c0e6dcc6c1da1262b07daa93f24a7a1fd7480feda91c472d2f2ec627a01151d
member_sha256: 3144d22af036c353fe9d5e2e1f2b158e96a52c1cac37fe42eb83a29fd886b8ca
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TestService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TestService:Checkpoint — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TestService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#testservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TestService:Checkpoint(text: string, source: Instance = nil, line: int = 0) -> ()
```

Prints `Test checkpoint:` followed by a string to the output in blue text.

Prints `Test checkpoint:` followed by `text` to the output in blue text.

### Parameters

**text** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The message to print alongside the checkpoint label.

**source** — `Instance`

Default field: `"nil"`.

The script instance that invoked the checkpoint, used for output
attribution. Defaults to `nil`.

**line** — `int`

Default field: `0`.

The line number in the source script where the checkpoint was called.
Defaults to `0`.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "TestService-Checkpoint1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TestService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TestService#Checkpoint) · [Exact member record](../../../Records/Members/11b6f19f74171f0638b1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
