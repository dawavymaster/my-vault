---
title: Roblox globals.elapsedTime — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Roblox globals/functions/elapsedTime
owner: Roblox globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/RobloxGlobals.yaml
source_sha256: 57175b669700cc86192fee6603961bcadd40b6408f06d6db9ed38e6bdde4bb82
member_sha256: 0ffbeeb1c82726129538cf197439e1e1ef7aaf9e02e009fc991c4708bb65ff6b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Roblox globals.elapsedTime — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/RobloxGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#roblox-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
elapsedTime() -> number
```

Returns the amount of time in seconds that the current instance of Roblox
has been running for.

Returns how much time has elapsed since the current instance of Roblox was
started. In Roblox Studio, this begins counting up from the moment Roblox
Studio starts running, not just when opening a place.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `number`

The elapsed time, in seconds, since the current Roblox instance
started running.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/RobloxGlobals#elapsedTime) · [Exact member record](../../../Records/Members/0cbeb7f84abcbae1b17a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
