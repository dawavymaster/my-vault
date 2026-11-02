---
title: Font.fromName — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Font/constructors/Font.fromName
owner: Font
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Font.yaml
source_sha256: 09fbf18483ff641fc11c32bf56d9b8cd19103aa30fa4e0e423ad81da911d3509
member_sha256: b74b3dea96803281b28be2badc3db958c7c4a4394f35c26af7ae2f816e4b2e5c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Font.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Font.fromName — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md) · [Owner symbol route](../../../Routes/Datatypes.md#font) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Font.fromName(name: string, weight: FontWeight = Enum.FontWeight.Regular, style: FontStyle = Enum.FontStyle.Normal)
```

Creates a [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md) from a name like `FredokaOne`.

This is a convenience method for creating fonts from the content folder.
The name you pass in will be converted into an asset ID like
`rbxasset://fonts/families/BuilderSans.json`.

The name can only contain alphabetical characters, digits, `_`
(underscore), and `-` (hyphen). It can't contain any spaces.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the font.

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
  "datatype-Font-fromName"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Font.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Font#fromName) · [Exact member record](../../../Records/Members/0fa96c37626579854d64.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
