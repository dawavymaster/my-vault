---
title: RenderSettings.MeshPartDetailLevel — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RenderSettings/properties/RenderSettings.MeshPartDetailLevel
owner: RenderSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RenderSettings.yaml
source_sha256: 8de06beddb9c448dba03d2edeea1d2bcc86f4517e53437b190382c0c87f434ae
member_sha256: a7b55b204988d56a119cc6ff33f2a52a5c9d1a2bf933e71a15ba8aa95c618e13
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RenderSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RenderSettings.MeshPartDetailLevel — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RenderSettings.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#rendersettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RenderSettings.MeshPartDetailLevel: MeshPartDetailLevel
```

Studio only. Used to visually verify the quality of
[MeshParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) at lower level of detail at close range.

Determines the mode for the selection of detail levels for mesh parts. For
a good balance between performance and fidelity, this should be set to
[MeshPartDetailLevel.DistanceBased](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MeshPartDetailLevel.md) (default), which is what the
client uses.

Note that the [MeshPart.RenderFidelity](../MeshPart/RenderFidelity%20-%20property.md) needs to be set to
[RenderFidelity.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderFidelity.md) for this to work. If you set it to
[RenderFidelity.Precise](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RenderFidelity.md), you will always see the higher resolution
version and the [MeshPartDetailLevel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MeshPartDetailLevel.md) value will be ignored for that
[MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md).

**Type:** `MeshPartDetailLevel` — [MeshPartDetailLevel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MeshPartDetailLevel.md)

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
  "category": "Debug",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RenderSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RenderSettings#MeshPartDetailLevel) · [Exact member record](../../../Records/Members/73ffda3c6af83f88ca28.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
