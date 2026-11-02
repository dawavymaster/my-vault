---
title: DateTime.fromUnixTimestamp — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/DateTime/constructors/DateTime.fromUnixTimestamp
owner: DateTime
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/DateTime.yaml
source_sha256: 10c5543141c52c17a0b46ad001f0c9e8c73ae84281fa3e59938debde8a5e056c
member_sha256: ea120f293c5b2534349cf782140921acd15b31eb04f5d3b1049935e7f5a34bc8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DateTime.fromUnixTimestamp — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) · [Owner symbol route](../../../Routes/Datatypes.md#datetime) · [Symbol home](../../../INDEX.md)

### Declaration

```text
DateTime.fromUnixTimestamp(unixTimestamp: number)
```

Returns a [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) representing the given Unix timestamp.

Returns a new [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) object from the given Unix timestamp, or
the number of **seconds** since January 1st, 1970 at 00:00 (UTC).

This function only has granularity to 1 second. To represent sub-second
timestamps, use [DateTime.fromUnixTimestampMillis()](fromUnixTimestampMillis%20-%20constructor.md) instead.

### Parameters

**unixTimestamp** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number of seconds since January 1st, 1970 at 00:00 UTC (the Unix
epoch). Must be between -17,987,443,200 and 253,402,300,799
(approximately years 1400 to 9999).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/DateTime#fromUnixTimestamp) · [Exact member record](../../../Records/Members/d50b7e15158447fb6f50.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
