---
title: PhysicsSettings.AreBodyTypesShown — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PhysicsSettings/properties/PhysicsSettings.AreBodyTypesShown
owner: PhysicsSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PhysicsSettings.yaml
source_sha256: 3f70ca05a428f1619143494658d2a2a550ee0434c16d3650f01ba520984ac711
member_sha256: bed00f787ebd9dca41fb1267c948b83a1b1a29a5db9967afeaffd2583db03cfe
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PhysicsSettings.AreBodyTypesShown — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PhysicsSettings.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#physicssettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PhysicsSettings.AreBodyTypesShown: boolean
```

When set to true, [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md) will be outlined with a specific color,
depending on the state of its root simulation body.

When set to true, [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md) will be outlined with a specific color,
depending on the state of its root simulation body.

#### Body Types

<table>
	<tbody><tr>
		<th width="50">Color</th>
		<th>Body Type</th>
		<th>Description</th>
	</tr>
	<tr>
		<td bgcolor="#FF0000"></td>
		<td>Real-Time Body</td>
		<td>Physics Body that is always simulated in real time, and is never throttled. Used for Humanoids.</td>
	</tr>
	<tr>
		<td bgcolor="#00FF00"></td>
		<td>Free-Fall Body</td>
		<td>Physics Body that is freely moving with no physical contact.</td>
	</tr>
	<tr>
		<td bgcolor="#0000FF"></td>
		<td>Joint Body</td>
		<td>Physics Body that is being influenced by a physically simulated joint, such as a Motor or a Hinge.</td>
	</tr>
	<tr>
		<td bgcolor="#FFFF00"></td>
		<td>Contact Body</td>
		<td>Physics Body that is in contact with another physics body.</td>
	</tr>
	<tr>
		<td bgcolor="#FF7700"></td>
		<td>Symmetric Contact Body</td>
		<td>Physics Body that is experiencing a torquing force, while in contact with another body.</td>
	</tr>
	<tr>
		<td bgcolor="#777700"></td>
		<td>Vertical Contact Body</td>
		<td>Physics Body that is moving very little along the Y plane, while in contact with another body.</td>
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PhysicsSettings#AreBodyTypesShown) · [Exact member record](../../../Records/Members/4af6b6baf0969e7fc143.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
