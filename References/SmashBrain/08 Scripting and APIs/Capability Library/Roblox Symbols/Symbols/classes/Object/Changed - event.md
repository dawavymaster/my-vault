---
title: Object.Changed — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Object/events/Object.Changed
owner: Object
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Object.yaml
source_sha256: 836593bfb256ef43c70d393a421042c9312def115dbcad422ac652780b779536
member_sha256: 868a6ce54b48e474fa6a7641c4d0244fba91474d4399c07d1a77113733a38af8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Object.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Object.Changed — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#object) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

### Declaration

```text
Object.Changed(property: string)
```

Fires immediately after a property of the object changes, with some
limitations.

This event fires immediately after an object property is changed, with
some exceptions (see below). The new value of a changed property is
**not** passed as a parameter. Instead, you can access it using
`object[property]`:

```
object.Changed:Connect(function(property)
	print("The new property's value is", object[property])
end)
```

- If you are only interested in listening for changes to one specific
  property, consider using the
  [GetPropertyChangedSignal()](GetPropertyChangedSignal%20-%20method.md)
  method instead.
- To listen for changes in attributes, see
  [Instance:GetAttributeChangedSignal()](../Instance/GetAttributeChangedSignal%20-%20method.md) and
  [Instance.AttributeChanged](../Instance/AttributeChanged%20-%20event.md).
- To detect when children are added or removed, see
  [Instance.ChildAdded](../Instance/ChildAdded%20-%20event.md) and [Instance.ChildRemoved](../Instance/ChildRemoved%20-%20event.md).

For [ValueBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueBase.md) objects such as [IntValue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntValue.md) and
[StringValue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StringValue.md), this event only fires when the object's `Value`
property changes. To detect other changes in [ValueBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueBase.md) objects,
use [GetPropertyChangedSignal()](GetPropertyChangedSignal%20-%20method.md).

#### Limitations

This event does **not** fire for physics-related changes, such as when the
[CFrame](../BasePart/CFrame%20-%20property.md),
[AssemblyLinearVelocity](../BasePart/AssemblyLinearVelocity%20-%20property.md),
[AssemblyAngularVelocity](../BasePart/AssemblyAngularVelocity%20-%20property.md),
[Position](../BasePart/Position%20-%20property.md), or
[Orientation](../BasePart/Orientation%20-%20property.md) properties of a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)
change due to gravity. To detect changes in these properties, consider
using a physics-based event like [RunService.PreSimulation](../RunService/PreSimulation%20-%20event.md).
Similarly, the `Changed` event does not fire when
[AssemblyMass](../BasePart/AssemblyMass%20-%20property.md) updates due to a change in
material, size, or density for a welded part (but the event does fire for
[Mass](../BasePart/Mass%20-%20property.md) if you modify a part's size).

For properties that change frequently, the `Changed` event might not fire
for every modification, or it might not fire at all. **If a property
change impacts your game logic, test carefully** to ensure the event is
firing as you expect.

### Parameters

**property** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the property that changed.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Changed-Event",
  "Change-Detector"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Object.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Object#Changed) · [Exact member record](../../../Records/Members/8fc8e9e52ef091d5c8c2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
