---
title: Instance:Destroy — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Instance/methods/Instance:Destroy
owner: Instance
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Instance.yaml
source_sha256: c33d7492848cbfc84df6e94edae30c3dbe128ed8a3303fffb33cf6a05b22731e
member_sha256: c992244001930597ba4882f88a8d8d5cc887e2ed01920eff9a7d00a941c08292
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Instance.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Instance:Destroy — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#instance) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
Instance:Destroy() -> ()
```

Sets the [Instance.Parent](Parent%20-%20property.md) property to `nil`, locks the
[Instance.Parent](Parent%20-%20property.md) property, disconnects all connections, and calls
`Destroy()` on all children.

Sets the [Instance.Parent](Parent%20-%20property.md) property to `nil`, locks the
[Instance.Parent](Parent%20-%20property.md) property, disconnects all connections, and calls
`Destroy()` on all children. This method is the correct way to dispose of
objects that are no longer required.

Disposing of unneeded objects is important, since unnecessary objects and
connections in a place use up memory which can lead to serious performance
issues over time.

As a best practice after calling `Destroy()` on an object, set any
variables referencing the object (or its descendants) to `nil`. This
prevents your code from accessing anything to do with the object.

```lua
local part = Instance.new("Part")
part.Name = "Hello, world"
part:Destroy()
-- Don't do this:
print(part.Name)  --> "Hello, world"
-- Do this to prevent the above line from working:
part = nil
```

Once an [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) has been destroyed by this method, it cannot be
reused because the [Instance.Parent](Parent%20-%20property.md) property is locked. To
**temporarily** remove an object instead of destroying it, set
[Parent](Parent%20-%20property.md) to `nil`. For example:

```
local Workspace = game:GetService("Workspace")

object.Parent = nil
task.wait(2)
object.Parent = Workspace
```

To destroy an object after a set amount of time, use
[Debris:AddItem()](../Debris/AddItem%20-%20method.md).

### Parameters

The upstream declaration lists no parameters.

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
  "Instance-Destroy1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Instance.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Instance#Destroy) · [Exact member record](../../../Records/Members/8b617a3ed0944fe9472a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
