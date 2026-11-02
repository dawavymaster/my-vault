---
title: DateTime:ToUniversalTime — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/DateTime/methods/DateTime:ToUniversalTime
owner: DateTime
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/DateTime.yaml
source_sha256: 10c5543141c52c17a0b46ad001f0c9e8c73ae84281fa3e59938debde8a5e056c
member_sha256: e735614be6b79dd8391e2881b616280d80b866b9ed7865430d87ee6738b9506c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DateTime:ToUniversalTime — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) · [Owner symbol route](../../../Routes/Datatypes.md#datetime) · [Symbol home](../../../INDEX.md)

### Declaration

```text
DateTime:ToUniversalTime() -> Dictionary
```

Returns the components of the [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) in UTC.

Converts the value of this [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) object to Universal
Coordinated Time (UTC). The returned table contains the following keys:
`Year`, `Month`, `Day`, `Hour`, `Minute`, `Second`, `Millisecond`. For
more details, see the time value table in this data type's description.
The values within this table could be passed to
[fromUniversalTime()](fromUniversalTime%20-%20constructor.md) to produce the
original [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) object.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Dictionary`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/DateTime#ToUniversalTime) · [Exact member record](../../../Records/Members/2f0725d6d8a508eee99d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
