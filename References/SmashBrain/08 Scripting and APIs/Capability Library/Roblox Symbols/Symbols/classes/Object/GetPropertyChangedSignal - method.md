---
title: Object:GetPropertyChangedSignal — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Object/methods/Object:GetPropertyChangedSignal
owner: Object
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Object.yaml
source_sha256: 836593bfb256ef43c70d393a421042c9312def115dbcad422ac652780b779536
member_sha256: 980c63049a3c6b434afb6c87c56523884e42bf1eb828ecd1ff2e23444cd44061
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Object.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Object:GetPropertyChangedSignal — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#object) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

### Declaration

```text
Object:GetPropertyChangedSignal(property: string) -> RBXScriptSignal
```

Get an event that fires when a given property of the object changes.

This method returns an event that behaves exactly like the
[Changed](Changed%20-%20event.md) event, except that it only fires when the
given property changes. It's generally a good idea to use this method
instead of a connection to [Changed](Changed%20-%20event.md) with a function
that checks the property name. Subsequent calls to this method on the same
object with the same property name return the same event.

[ValueBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueBase.md) objects, such as [IntValue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntValue.md) and
[StringValue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StringValue.md), use a modified [Changed](Changed%20-%20event.md) event
that fires with the contents of their `Value` property. As such, this
method provides a way to detect changes in other properties of those
objects.

Note that this event will not pass any arguments to a connected function,
so the value of the changed property must be read directly within a
script.

#### Limitations

The event returned by this method does **not** fire for physics-related
changes, such as when the [CFrame](../BasePart/CFrame%20-%20property.md),
[AssemblyLinearVelocity](../BasePart/AssemblyLinearVelocity%20-%20property.md),
[AssemblyAngularVelocity](../BasePart/AssemblyAngularVelocity%20-%20property.md),
[Position](../BasePart/Position%20-%20property.md), or
[Orientation](../BasePart/Orientation%20-%20property.md) properties of a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)
change due to gravity. To detect changes in these properties, consider
using a physics-based event like [RunService.PreSimulation](../RunService/PreSimulation%20-%20event.md).

Additionally, the returned event may not fire on every modification of
properties that change very frequently, and/or it may not fire for such
properties at all. It's recommended that you carefully test for property
changes that impact game logic.

### Parameters

**property** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The property to connect to.

### Returns

**Result 1** — `RBXScriptSignal` — [RBXScriptSignal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md)

A signal that fires whenever the property changes.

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
  "Changed-Old-to-New",
  "Changed-and-GetPropertyChangedSignal"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Object.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Object#GetPropertyChangedSignal) · [Exact member record](../../../Records/Members/85466f4023309a6a7905.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
