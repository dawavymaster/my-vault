---
title: PhysicsSettings.AreContactPointsShown — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PhysicsSettings/properties/PhysicsSettings.AreContactPointsShown
owner: PhysicsSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PhysicsSettings.yaml
source_sha256: 3f70ca05a428f1619143494658d2a2a550ee0434c16d3650f01ba520984ac711
member_sha256: a234869a8847659003861d9c8aae452e9483e9524f2e14b5c7cd7d3db8da4eef
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PhysicsSettings.AreContactPointsShown — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PhysicsSettings.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#physicssettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PhysicsSettings.AreContactPointsShown: boolean
```

When set to true, sphere adorns will be drawn at the contact points of
each part where physics interactions are occurring.

When set to true, sphere adorns will be drawn at the contact points of
each part where physics interactions are occurring. Each sphere also has
an arrow drawn in 3D, facing the surface that the contact point is
detecting.

#### Solver Variations

The behavior of this property varies depending on whether Roblox's physics
engine is using the `PGS Physics Solver`, or the `Spring Physics Solver`.

This is controlled by the [Workspace.PGSPhysicsSolverEnabled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md)
property.

##### Spring Physics Solver

When [Workspace.PGSPhysicsSolverEnabled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md) is set to false, the
contact points are color coded as listed below. The length of the arrow
extruding from the sphere depends on how much force the contact point is
exerting, and what the contact type is.

<table>
	<tbody><tr>
		<th width="50">Color</th>
		<th width="200">Contact Type</th>
		<th>Description</th>
	</tr>
	<tr>
		<td bgcolor="#CCCC00"></td>
		<td>Normal Contact</td>
		<td>Contact point with no special conditions.</td>
	</tr>
	<tr>
		<td bgcolor="#656500"></td>
		<td>Resting Contact</td>
		<td>Contact point that has been active for at least 4 frames.</td>
	</tr>
	<tr>
		<td bgcolor="#CC0000"></td>
		<td>Second Pass Contact</td>
		<td>Contact point that was made by a kernel joint going through a second pass. Rarely seen.</td>
	</tr>
	<tr>
		<td bgcolor="#CC6500"></td>
		<td>Real-Time Contact</td>
		<td>Contact point that was made with a real-time physics body. This applies to tripped <code>Class.Humanoid</code>.</td>
	</tr>
	<tr>
		<td bgcolor="#0000CC"></td>
		<td>Joint Contact</td>
		<td>Contact point that was made under the context of a physically simulated joint. This applies to Motors and Hinges.</td>
	</tr>
</tbody></table>
<b>PGS Physics Solver</b>

When [Workspace.PGSPhysicsSolverEnabled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md) is set to true, the contact
points are always colored **RED**, and the length of the arrow will always
be 1 stud. There are no special conditions tracked, because the PGS solver
does not keep specific lookup tables for the states listed in the Spring
Solver.

<table>
	<tbody><tr>
		<th width="50">Color</th>
		<th width="200">Contact Type</th>
		<th>Description</th>
	</tr>
	<tr>
		<td bgcolor="#CC0000"></td>
		<td>Normal Contact</td>
		<td>Contact point with no special conditions.</td>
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PhysicsSettings#AreContactPointsShown) · [Exact member record](../../../Records/Members/a7fee16c1a9c3acc32b8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
