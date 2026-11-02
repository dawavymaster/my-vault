---
title: Faces.Back — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Faces/properties/Faces.Back
owner: Faces
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Faces.yaml
source_sha256: 62388897deaaabf74b2b6d0b511412bee7a14f098bf0391c7d0a7fbf0ef4f56e
member_sha256: e4be40ef071ef03fc29cfb4cd27794a40e0141b69ee783b4b08721a5d88d1349
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Faces.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Faces.Back — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Faces.md) · [Owner symbol route](../../../Routes/Datatypes.md#faces) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Faces.Back: bool
```

Whether the back face is included.

Whether the back face (positive **Z** direction, corresponding to
[NormalId.Back](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/NormalId.md)) is included in this [Faces](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Faces.md) value. Defaults
to `false` when [NormalId.Back](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/NormalId.md) is not passed to the
[Faces.new()](new%20-%20constructor.md) constructor.

**Type:** `bool`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "default": null,
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Faces.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Faces#Back) · [Exact member record](../../../Records/Members/f896d134032e19125333.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
