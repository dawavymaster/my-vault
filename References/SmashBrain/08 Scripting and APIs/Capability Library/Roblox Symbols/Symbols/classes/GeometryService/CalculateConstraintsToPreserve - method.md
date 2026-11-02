---
title: GeometryService:CalculateConstraintsToPreserve — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GeometryService/methods/GeometryService:CalculateConstraintsToPreserve
owner: GeometryService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GeometryService.yaml
source_sha256: 716defe01b4825672cb75a0c0726184292832abee706f3ced39ccd342dcc96d6
member_sha256: e2e7ac8a8170b7f28d3a728d115389fcddbca098dfd79bafcf8145d2e62c1370
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GeometryService:CalculateConstraintsToPreserve — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GeometryService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#geometryservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GeometryService:CalculateConstraintsToPreserve(source: Instance, destination: Array, options: Dictionary = nil) -> Array
```

Returns a table of [Constraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md) and
[Attachments](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) which you may choose to preserve, along
with their respective parents.

Returns a table of [Constraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md) and
[Attachments](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) which you may choose to preserve, along
with their respective parents. Iterating over this table lets you decide
whether to reparent recommended constraints and attachments to their
respective parents.

For more information and detailed examples, see
https://create.roblox.com/docs/parts/solid-modeling#in-experience-solid-modeling.

### Parameters

**source** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An original object that the solid modeling operation was performed on,
for example `part` in
[UnionAsync()](UnionAsync%20-%20method.md).

**destination** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Array of resulting [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) from the solid modeling
operation, for example the results of
[UnionAsync()](UnionAsync%20-%20method.md).

**options** — `Dictionary`

Default field: `"nil"`.

Options dictionary for the method:

- `tolerance` — The distance tolerance, in regards to
  [Attachment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) preservation, between the attachment and the
  closest point on the original part's surface versus the closest
  point on the resulting part's surface. If the resulting distance
  following the solid modeling operation is greater than this value,
  the [Parent](../Instance/Parent%20-%20property.md) of attachments and their
  associated constraints will be `nil` in the returned recommendation
  table.
- `weldConstraintPreserve` — A [WeldConstraintPreserve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/WeldConstraintPreserve.md) enum
  value describing how [WeldConstraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WeldConstraint.md) are
  preserved in the resulting recommendation table.
- `dropAttachmentsWithoutConstraints` — Boolean with default of
  `true`. If set to `false`, [Attachments](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) that have
  no [Constraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md) will be preserved.

### Returns

**Result 1** — `Array`

Table containing information for general case
[Constraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md),
[NoCollisionConstraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/NoCollisionConstraint.md), and
[WeldConstraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WeldConstraint.md). In cases where an
[Attachment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) or [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md) should be dropped, its
respective parent will be `nil`.

For general case [Constraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md) such as
[HingeConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HingeConstraint.md):

<table size="small">
<thead>
  <tr>
    <th>Key</th>
    <th>Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>Attachment</code></td>
    <td><code>Class.Attachment</code></td>
  </tr>
  <tr>
    <td><code>Constraint</code></td>
    <td><code>Class.Constraint</code> or <code>nil</code></td>
  </tr>
  <tr>
    <td><code>AttachmentParent</code></td>
    <td><code>Class.BasePart</code> or <code>nil</code></td>
  </tr>
  <tr>
    <td><code>ConstraintParent</code></td>
    <td><code>Class.BasePart</code> or <code>nil</code></td>
  </tr>
</tbody>
</table>

For [WeldConstraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WeldConstraint.md):

<table size="small">
<thead>
  <tr>
    <th>Key</th>
    <th>Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>WeldConstraint</code></td>
    <td><code>Class.WeldConstraint</code></td>
  </tr>
  <tr>
    <td><code>WeldConstraintParent</code></td>
    <td><code>Class.BasePart</code> or <code>nil</code></td>
  </tr>
  <tr>
    <td><code>WeldConstraintPart0</code></td>
    <td><code>Class.BasePart</code></td>
  </tr>
  <tr>
    <td><code>WeldConstraintPart1</code></td>
    <td><code>Class.BasePart</code></td>
  </tr>
</tbody>
</table>

For [NoCollisionConstraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/NoCollisionConstraint.md):

<table size="small">
<thead>
  <tr>
    <th>Key</th>
    <th>Type</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>NoCollisionConstraint</code></td>
    <td><code>Class.NoCollisionConstraint</code></td>
  </tr>
  <tr>
    <td><code>NoCollisionConstraintParent</code></td>
    <td><code>Class.BasePart</code> or <code>nil</code></td>
  </tr>
  <tr>
    <td><code>NoCollisionConstraintPart0</code></td>
    <td><code>Class.BasePart</code></td>
  </tr>
  <tr>
    <td><code>NoCollisionConstraintPart1</code></td>
    <td><code>Class.BasePart</code></td>
  </tr>
</tbody>
</table>

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "CSG"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GeometryService-CalculateConstraintsToPreserve"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GeometryService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GeometryService#CalculateConstraintsToPreserve) · [Exact member record](../../../Records/Members/31339184cb39f9145f3b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
