---
title: Content.fromAssetId — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Content/constructors/Content.fromAssetId
owner: Content
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Content.yaml
source_sha256: 86733eda32cdaf13c2ee3970738744e75dc2f4d47e075b07a9b3d0ddd3699929
member_sha256: ede7f75889b9d97d123a700d05caf93058cb322f249732d1777c2e17a48dc743
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Content.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Content.fromAssetId — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) · [Owner symbol route](../../../Routes/Datatypes.md#content) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Content.fromAssetId(assetId: number)
```

Returns a new `Content` from a numeric asset ID.

Returns a new `Content` from a numeric asset ID. This is a convenience
constructor equivalent to calling
`Content.fromUri("rbxassetid://" .. tostring(assetId))`.

[Content.SourceType](SourceType%20-%20property.md) will be [Uri](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContentSourceType.md), and
[Content.Uri](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) will contain the formatted `rbxassetid://` URI
string.

If `assetId` is `0`, [Content.none](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) will be returned instead.

Throws if `assetId` is non‑finite, for example [math.huge()](../../libraries/math/huge%20-%20property.md) or
`0/0`.

### Parameters

**assetId** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The numeric asset ID.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Content.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Content#fromAssetId) · [Exact member record](../../../Records/Members/a8eddb915009a745b56c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
