---
title: os.time — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/os/functions/os.time
owner: os
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/os.yaml
source_sha256: ed15598cc243ca0c179b2ef0371b944b2f02c8dfd144785488f63734c499664b
member_sha256: f92706f253b598209651b5f73404135817f4e8150a9339552347c5a00dc6d242
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/os.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# os.time — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/os.md) · [Owner symbol route](../../../Routes/Libraries.md#os) · [Symbol home](../../../INDEX.md)

### Declaration

```text
os.time(time: table = UTC time) -> int
```

Returns how many seconds have passed since the Unix epoch (1 January 1970,
00:00:00) under current UTC time.

Returns how many seconds have passed since the Unix epoch (1 January 1970,
00:00:00), under current UTC time. If provided a table formatted similarly
to that returned by [os.date()](date%20-%20function.md), it returns the number of seconds
from the Unix epoch to that time instead.

Note that the returned time uses the device's local clock. Most operating
systems automatically sync their local time against online time servers,
so this should be within a few hundred milliseconds. However, users can
easily disable sync behavior and set the system time to anything they
want; for synchronized time between client and server, use
[Workspace:GetServerTimeNow()](../../classes/Workspace/GetServerTimeNow%20-%20method.md) instead.

This function should be avoided in new work. Instead, use the
[DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) API, which supports localized formatting.

When you need to precisely measure the time elapsed between two points in
time, like when testing performance, use [os.clock()](clock%20-%20function.md) instead.

### Parameters

**time** — `table` — [table](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md)

Default field: `"UTC time"`.

A dictionary table describing a specific time, similar to that
returned by [os.date()](date%20-%20function.md). If not provided, uses the current UTC
time.

### Returns

**Result 1** — `int`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/os.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/os#time) · [Exact member record](../../../Records/Members/6a8ff84338778835c1df.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
