---
title: Font.fromId — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Font/constructors/Font.fromId
owner: Font
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Font.yaml
source_sha256: 09fbf18483ff641fc11c32bf56d9b8cd19103aa30fa4e0e423ad81da911d3509
member_sha256: c9658409de1239a747b8a8ffbaa47df70c88cf9f9b416eb96945f4705defb4a6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Font.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Font.fromId — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md) · [Owner symbol route](../../../Routes/Datatypes.md#font) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Font.fromId(id: number, weight: FontWeight = Enum.FontWeight.Regular, style: FontStyle = Enum.FontStyle.Normal)
```

Creates a [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md) from a numerical asset ID.

This is a convenience method for creating fonts from an asset ID number.

### Parameters

**id** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The asset ID of the font as a number.

**weight** — `FontWeight`

Default field: `"Enum.FontWeight.Regular"`.

How thick the text is.

**style** — `FontStyle` — [FontStyle](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FontStyle.md)

Default field: `"Enum.FontStyle.Normal"`.

Whether the text is normal or italic.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "datatype-Font-fromId"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Font.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Font#fromId) · [Exact member record](../../../Records/Members/1180aee60974c19e9957.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
