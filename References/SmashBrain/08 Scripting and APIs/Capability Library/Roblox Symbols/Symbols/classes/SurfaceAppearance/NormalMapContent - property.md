---
title: SurfaceAppearance.NormalMapContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SurfaceAppearance/properties/SurfaceAppearance.NormalMapContent
owner: SurfaceAppearance
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SurfaceAppearance.yaml
source_sha256: 053467db3143e34239a1d8bca8c6dd2755eefc875d58685ffefa4bce9a796837
member_sha256: a06c0b4cd81c8b49453572447ec3f51a82429a519745c7db544828f71505e911
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceAppearance.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SurfaceAppearance.NormalMapContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SurfaceAppearance.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#surfaceappearance) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SurfaceAppearance.NormalMapContent: Content
```

[Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) object that modifies the lighting of the surface by
adding bumps, dents, cracks, and curves.

A [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) that modifies the lighting of the surface by adding
bumps, dents, cracks, and curves, without adding more polygons. The normal
map is an RGB image that modifies the surface's normal vector used for
lighting calculations, where the **R**, **G**, and **B** channels
correspond to the **X**, **Y**, and **Z** components of the local surface
vector respectively. The content can hold an
[asset URI](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md) or a reference
to an [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) object.

Roblox expects tangent-space normal maps in the "OpenGL format" (the **G**
channel is not inverted), and imported meshes must include tangent
information. Defaults to an empty content, in which case no normal map is
applied.

**Type:** `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Appearance",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceAppearance.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance#NormalMapContent) · [Exact member record](../../../Records/Members/409856b4eb42c5bd0681.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
