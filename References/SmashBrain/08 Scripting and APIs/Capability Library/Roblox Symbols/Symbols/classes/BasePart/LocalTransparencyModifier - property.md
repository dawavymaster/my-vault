---
title: BasePart.LocalTransparencyModifier — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BasePart/properties/BasePart.LocalTransparencyModifier
owner: BasePart
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BasePart.yaml
source_sha256: f5d0f480c5d10d86fd1a197ce1594cc54e5f6308679975e1a28235704c4f4e1e
member_sha256: c9620d5d756a9487b64fc049d4c3897d9bf7e4ed9f00c673ff0d9288a2d3fb2e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BasePart.LocalTransparencyModifier — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basepart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
BasePart.LocalTransparencyModifier: float
```

Determines a multiplier for [BasePart.Transparency](Transparency%20-%20property.md) that is only
visible to the local client.

The `LocalTransparencyModifier` property is a multiplier to
[Transparency](Transparency%20-%20property.md) that is only visible to the
local client. It does not replicate from client to server and is useful
for when a part should not render for a specific client, such as how the
player does not see their character's body parts when they zoom into first
person mode.

This property modifies the local part's transparency through the following
formula, with resulting values clamped between `0` and `1`.

`1` - ((`1` - [Transparency](Transparency%20-%20property.md)) &times; (`1` -
`LocalTransparencyModifier`))

<table size="small">
<thead>
<tr>
  <th><code>Class.BasePart.Transparency|Transparency</code></th>
  <th><code>LocalTransparencyModifier</code></th>
  <th>Server-Side</th>
  <th>Client-Side</th>
</tr>
</thead>
<tbody>
  <tr>
    <td><code>0.5</code></td>
    <td><code>0</code></td>
    <td><code>0.5</code></td>
    <td><code>0.5</code></td>
  </tr>
  <tr>
    <td><code>0.5</code></td>
    <td><code>0.25</code></td>
    <td><code>0.5</code></td>
    <td><code>0.625</code></td>
  </tr>
  <tr>
    <td><code>0.5</code></td>
    <td><code>0.5</code></td>
    <td><code>0.5</code></td>
    <td><code>0.75</code></td>
  </tr>
  <tr>
    <td><code>0.5</code></td>
    <td><code>0.75</code></td>
    <td><code>0.5</code></td>
    <td><code>0.875</code></td>
  </tr>
  <tr>
    <td><code>0.5</code></td>
    <td><code>1</code></td>
    <td><code>0.5</code></td>
    <td><code>1</code></td>
  </tr>
</tbody>
</table>

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BasePart#LocalTransparencyModifier) · [Exact member record](../../../Records/Members/1bb761981db64f8eeee4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
