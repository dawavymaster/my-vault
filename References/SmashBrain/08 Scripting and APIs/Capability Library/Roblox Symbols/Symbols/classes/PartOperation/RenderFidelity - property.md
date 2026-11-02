---
title: PartOperation.RenderFidelity — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PartOperation/properties/PartOperation.RenderFidelity
owner: PartOperation
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PartOperation.yaml
source_sha256: 8a6932b2836cfde97d18c3e4d8229a33f04a7edef377532a72b3e7abeeee0165
member_sha256: ab42cc7669282f603a60ab36f26ebdf90ecd13b670337266940d3eb88e89a3f2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PartOperation.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PartOperation.RenderFidelity — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#partoperation) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [TriangleMeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TriangleMeshPart.md).

### Declaration

```text
PartOperation.RenderFidelity: RenderFidelity
```

The level of detail used to render the solid modeled part.

This property determines the level of detail that the solid modeled part
will be shown in. It can be set to the possible values of the
[RenderFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderFidelity.md) enum except for
[Performance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderFidelity.md).

The default value is [Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderFidelity.md), meaning
the part's detail is based on its distance from the camera as outlined in
the following table.

<table>
    <thead>
        <tr>
            <th>Distance From Camera</th>
            <th>Render Fidelity</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Less than 250 studs</td>
            <td>Highest</td>
        </tr>
        <tr>
            <td>250-500 studs</td>
            <td>Medium</td>
        </tr>
        <tr>
            <td>500 or more studs</td>
            <td>Lowest</td>
        </tr>
    </tbody>
</table>

**Type:** `RenderFidelity` — [RenderFidelity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderFidelity.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Appearance",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic",
    "CSG"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PartOperation.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PartOperation#RenderFidelity) · [Exact member record](../../../Records/Members/97789aa8e634eefb8b7d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
