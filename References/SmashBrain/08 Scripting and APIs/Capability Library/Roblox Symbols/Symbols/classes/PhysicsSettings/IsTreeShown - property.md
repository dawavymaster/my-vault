---
title: PhysicsSettings.IsTreeShown — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PhysicsSettings/properties/PhysicsSettings.IsTreeShown
owner: PhysicsSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PhysicsSettings.yaml
source_sha256: 3f70ca05a428f1619143494658d2a2a550ee0434c16d3650f01ba520984ac711
member_sha256: 5c442a5233d26ae2a590bea285780361869c8803364c90aa8571aeb95d44ab50
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PhysicsSettings.IsTreeShown — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PhysicsSettings.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#physicssettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PhysicsSettings.IsTreeShown: boolean
```

When set to true, the joint connections of each part, and the states of
their underlying primitive components are visualized as a spanning tree.

When set to true, the joint connections of each part, and the states of
their underlying primitive components are visualized as a spanning tree.

##### Spanning Tree Table

There are several visualizations made available when this property is set
to true:

<table>
	<tbody><tr>
		<th width="50">Color</th>
		<th width="125">Adorn Type</th>
		<th>Description</th>
	</tr>
	<tr>
		<td bgcolor="#FF0000"></td>
		<td>Box</td>
		<td>Root Primitive of a Mechanism that is currently anchored, or connected to an anchored primitive. See <code>Class.BasePart:IsGrounded()</code>.</td>
	</tr>
	<tr>
		<td bgcolor="#FF7F00"></td>
		<td>Box</td>
		<td>Root Primitive of a Mechanism that is free to be physically simulated.</td>
	</tr>
	<tr>
		<td bgcolor="#0000FF"></td>
		<td>Box</td>
		<td>Root Primitive of a Mechanism that has moving components.</td>
	</tr>
	<tr>
		<td bgcolor="#CCCC00"></td>
		<td>Sphere</td>
		<td>Root Primitive of an Assembly.</td>
	</tr>
	<tr>
		<td bgcolor="#0000FF"></td>
		<td>Line</td>
		<td>Connection between two Primitives that share the same Assembly.</td>
	</tr>
	<tr>
		<td bgcolor="#29D0D0"></td>
		<td>Line</td>
		<td>Connection between two Primitives.</td>
	</tr>
</tbody></table>

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "PluginSecurity",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Display",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PhysicsSettings#IsTreeShown) · [Exact member record](../../../Records/Members/672ab0274bdb090a98c0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
