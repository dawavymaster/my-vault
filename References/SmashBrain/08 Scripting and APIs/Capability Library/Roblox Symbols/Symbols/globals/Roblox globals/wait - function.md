---
title: Roblox globals.wait — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Roblox globals/functions/wait
owner: Roblox globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/RobloxGlobals.yaml
source_sha256: 57175b669700cc86192fee6603961bcadd40b6408f06d6db9ed38e6bdde4bb82
member_sha256: 511ebc9f780e51a3c8c223ee52e8979f6e3b2aab933112d022a9ded84a8d2467
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Roblox globals.wait — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/RobloxGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#roblox-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
wait(seconds: number = 0.03) -> number, number
```

Yields the current thread until the specified amount of time in seconds
have elapsed, with throttling.

Yields the current thread until the specified amount of seconds have
elapsed.

The delay will have a minimum duration of 29 milliseconds, but this
minimum may be higher depending on the target framerate and various
throttling conditions. If the `seconds` parameter is not specified, the
minimum duration will be used. This function returns:

- Actual time yielded (in seconds).
- Total time since the software was initialized (in seconds).

### Deprecation notice

This method has been superseded by [task.wait()](../../libraries/task/wait%20-%20function.md) and should not be
used for future work.

### Parameters

**seconds** — `number`

Default field: `0.03`.

Specifies how long the thread should yield for.

### Returns

**Result 1** — `number`

The actual time yielded, in seconds.

**Result 2** — `number`

The total time elapsed since the engine started, in seconds.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/RobloxGlobals#wait) · [Exact member record](../../../Records/Members/76b4d7b651a9167f643c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
