---
title: DateTime.fromIsoDate — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/DateTime/constructors/DateTime.fromIsoDate
owner: DateTime
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/DateTime.yaml
source_sha256: 10c5543141c52c17a0b46ad001f0c9e8c73ae84281fa3e59938debde8a5e056c
member_sha256: 87d63181bbacbab203664e853b47cf8723a490de6956a21fe31051cd82dbe120
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DateTime.fromIsoDate — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) · [Owner symbol route](../../../Routes/Datatypes.md#datetime) · [Symbol home](../../../INDEX.md)

### Declaration

```text
DateTime.fromIsoDate(isoDate: string)
```

Returns a [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) from an ISO 8601 date-time string (in UTC).

Returns a [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) from an ISO 8601 date-time string in UTC
time, such as those returned by
[ToIsoDate()](ToIsoDate%20-%20method.md). If the string parsing fails,
the function returns `nil`.

An example ISO 8601 date-time string would be `2020-01-02T10:30:45Z`,
which represents January 2nd 2020 at 10:30 AM, 45 seconds.

### Parameters

**isoDate** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An ISO 8601 date-time string in UTC, such as `"2020-01-02T10:30:45Z"`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/DateTime#fromIsoDate) · [Exact member record](../../../Records/Members/50a8f102f4de8fd62447.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
