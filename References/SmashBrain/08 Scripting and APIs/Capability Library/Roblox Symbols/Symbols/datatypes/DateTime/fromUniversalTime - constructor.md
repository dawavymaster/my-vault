---
title: DateTime.fromUniversalTime — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/DateTime/constructors/DateTime.fromUniversalTime
owner: DateTime
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/DateTime.yaml
source_sha256: 10c5543141c52c17a0b46ad001f0c9e8c73ae84281fa3e59938debde8a5e056c
member_sha256: a2f16e1dd9ba2ec650250bf91a474499a81f93e189438a82d3fb049ccd78fe1c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DateTime.fromUniversalTime — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) · [Owner symbol route](../../../Routes/Datatypes.md#datetime) · [Symbol home](../../../INDEX.md)

### Declaration

```text
DateTime.fromUniversalTime(year: number = 1970, month: number = 1, day: number = 1, hour: number = 0, minute: number = 0, second: number = 0, millisecond: number = 0)
```

Returns a new [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) using the given units from a UTC time.

Returns a new [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) using the given units from a UTC time.
The values accepted are similar to those found in the time value table
returned by [ToUniversalTime()](ToUniversalTime%20-%20method.md).

- Date units (year, month, day) that produce an invalid date will raise an
  error. For example, January 32nd or February 29th on a non-leap year.
- Time units (hour, minute, second, millisecond) that are outside their
  normal range are valid. For example, 90 minutes will cause the hour to
  roll over by 1; -10 seconds will cause the minute value to roll back
  by 1.
- Non-integer values are rounded down. For example, providing 2.5 hours
  will be equivalent to providing 2 hours, not 2 hours 30 minutes.
- Omitted values are assumed to be their lowest value in their normal
  range, except for year which defaults to 1970.

### Parameters

**year** — `number`

Default field: `1970`.

The year value, between 1400 and 9999.

**month** — `number`

Default field: `1`.

The month value, between 1 and 12.

**day** — `number`

Default field: `1`.

The day of the month, between 1 and 31.

**hour** — `number`

Default field: `0`.

The hour value, between 0 and 23.

**minute** — `number`

Default field: `0`.

The minute value, between 0 and 59.

**second** — `number`

Default field: `0`.

The second value, between 0 and 60.

**millisecond** — `number`

Default field: `0`.

The millisecond value, between 0 and 999.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/DateTime.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/DateTime#fromUniversalTime) · [Exact member record](../../../Records/Members/7ea761e42892f70d9475.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
