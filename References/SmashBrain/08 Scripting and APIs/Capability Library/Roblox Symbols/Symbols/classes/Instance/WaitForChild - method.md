---
title: Instance:WaitForChild — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Instance/methods/Instance:WaitForChild
owner: Instance
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Instance.yaml
source_sha256: c33d7492848cbfc84df6e94edae30c3dbe128ed8a3303fffb33cf6a05b22731e
member_sha256: 7cfe56eedee6c1f25457214a8d1cca06d7066cde1da168ea7f5cad9d8442443a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Instance.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Instance:WaitForChild — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#instance) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
Instance:WaitForChild(childName: string, timeOut: double) -> Instance
```

Returns the child of the [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) with the given name. If the
child does not exist, it will yield the current thread until it does.

Returns the child of the [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) with the given name. If the
child does not exist, it will yield the current thread until it does. If
the `timeOut` parameter is specified, this method will time out after the
specified number of seconds and return `nil`.

#### Primary Usage

[WaitForChild()](WaitForChild%20-%20method.md) is extremely important when
working on code run by the client in a [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md). The Roblox
engine does not guarantee the time or order in which objects are
replicated from the server to the client. Additionally, if an experience
has [Workspace.StreamingEnabled](../Workspace/StreamingEnabled%20-%20property.md) set to true,
[BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) that are far away from the player's character
may not be streamed to the client, potentially causing scripts to break
when indexing objects that do not yet exist on the client.

#### Notes

- This method does not yield if a child with the given name exists when
  the call is made.
- [Instance:FindFirstChild()](FindFirstChild%20-%20method.md) is a more efficient alternative to
  [WaitForChild()](WaitForChild%20-%20method.md) for objects that are
  assumed to exist.
- If a call to this method exceeds 5 seconds without returning, and no
  `timeOut` parameter has been specified, a warning will be printed to the
  output that the thread may yield indefinitely.

### Parameters

**childName** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Instance.Name](Name%20-%20property.md) to be looked for.

**timeOut** — `double`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An optional time out parameter.

### Returns

**Result 1** — `Instance`

The [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) found.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "CustomLuaState",
    "CanYield"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Instance-WaitForChild1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Instance.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Instance#WaitForChild) · [Exact member record](../../../Records/Members/cba1e9ec78e3865ce04a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
