---
title: BasePart.SpecificGravity — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BasePart/properties/BasePart.SpecificGravity
owner: BasePart
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BasePart.yaml
source_sha256: f5d0f480c5d10d86fd1a197ce1594cc54e5f6308679975e1a28235704c4f4e1e
member_sha256: 713dc660177d357c1a33e25875888baecce90b87dde5f331a5e11be04eb4c030
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BasePart.SpecificGravity — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basepart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
BasePart.SpecificGravity: float
```

The ratio of the part's density to the density of water determined by the
[BasePart.Material](Material%20-%20property.md).

The ratio of the part's density to the density of water determined by the
[BasePart.Material](Material%20-%20property.md). Effects the part's behavior when in a water
terrain cell. Essentially, SpecificGravity refers to how many times more
dense a part is than water.

<table>
	<thead>
		<tr>
			<th>Material</th>
			<th>SpecificGravity</th>
		</tr>
		<tr>
			<td>Plastic</td>
			<td>0.7</td>
		</tr>
		<tr>
			<td>Wood</td>
			<td>0.35</td>
		</tr>
		<tr>
			<td>Slate</td>
			<td>2.7</td>
		</tr>
		<tr>
			<td>Concrete</td>
			<td>2.4</td>
		</tr>
		<tr>
			<td>CorrodedMetal</td>
			<td>7.85</td>
		</tr>
		<tr>
			<td>DiamondMetal</td>
			<td>7.85</td>
		</tr>
		<tr>
			<td>Foil</td>
			<td>7.6</td>
		</tr>
		<tr>
			<td>Grass</td>
			<td>0.9</td>
		</tr>
		<tr>
			<td>Ice</td>
			<td>0.91</td>
		</tr>
		<tr>
			<td>Marble</td>
			<td>2.56</td>
		</tr>
		<tr>
			<td>Granite</td>
			<td>2.7</td>
		</tr>
		<tr>
			<td>Brick</td>
			<td>1.92</td>
		</tr>
		<tr>
			<td>Pebble</td>
			<td>2.4</td>
		</tr>
		<tr>
			<td>Sand</td>
			<td>1.6</td>
		</tr>
		<tr>
			<td>Fabric</td>
			<td>0.7</td>
		</tr>
		<tr>
			<td>SmoothPlastic</td>
			<td>0.7</td>
		</tr>
		<tr>
			<td>Metal</td>
			<td>7.85</td>
		</tr>
		<tr>
			<td>WoodPlanks</td>
			<td>0.35</td>
		</tr>
		<tr>
			<td>Cobblestone</td>
			<td>2.7</td>
		</tr>
	</thead>
</table>

### Deprecation notice

This item is deprecated. See [BasePart.CustomPhysicalProperties](CustomPhysicalProperties%20-%20property.md) to
see how to configure the physical properties of BaseParts. Do not use it
for new work.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated",
    "Deprecated"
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BasePart#SpecificGravity) · [Exact member record](../../../Records/Members/4636834104b124b4551f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
