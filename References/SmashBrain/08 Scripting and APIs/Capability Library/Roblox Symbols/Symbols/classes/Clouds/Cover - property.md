---
title: Clouds.Cover — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Clouds/properties/Clouds.Cover
owner: Clouds
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Clouds.yaml
source_sha256: 774732925f8788aad6fa56e46b78e456a2846ade1d229aac1b3b47776c825dbf
member_sha256: c5cb9bf1538d5c20e7899b50c2aef568663e5a06dd859d7eefae907bd5bb172f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Clouds.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Clouds.Cover — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Clouds.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#clouds) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Clouds.Cover: float
```

Defines the cloud cover within the overall skyscape layer.

This property defines the cloud cover within the overall skyscape layer.
Valid range is from 0 to 1 (sparse cloud cover to full cloud cover).

See the <a href="../../../environment/clouds.md">Dynamic Clouds</a>
article for a summary of properties and expected results.

**Type:** `float`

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
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Clouds.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Clouds#Cover) · [Exact member record](../../../Records/Members/413815b29d5e059b9c69.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
