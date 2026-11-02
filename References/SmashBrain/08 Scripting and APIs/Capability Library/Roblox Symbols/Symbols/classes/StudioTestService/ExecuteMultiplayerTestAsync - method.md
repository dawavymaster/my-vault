---
title: StudioTestService:ExecuteMultiplayerTestAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioTestService/methods/StudioTestService:ExecuteMultiplayerTestAsync
owner: StudioTestService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioTestService.yaml
source_sha256: f9ab56113a4e1bb820891a5d9740ba8635f7a15e4d4cb0b2ef575e70962a911e
member_sha256: 8b3a618b4bdd835d81df81ef59e86798caa3deb1e4998e7e57931e93f4814e8d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTestService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioTestService:ExecuteMultiplayerTestAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioTestService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiotestservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioTestService:ExecuteMultiplayerTestAsync(numPlayers: int, args: Variant) -> Variant
```

Launches a multiplayer test session and yields until it completes.

Launches a multiplayer test session with one server and `numPlayers`
client DataModels. Yields until the test completes and returns the value
passed to `EndTest` on the server.

Supports up to 8 simulated clients per test session.

The optional `args` value is forwarded to scripts running inside the test
session and can be read via `GetTestArgs`. It can be any
Roblox-serializable value, for example a string, a Color3, or a table.
Common uses include passing a test name, a timeout, or configuration
flags.

Errors if a test is already running. Errors if `numPlayers` is less than 1
or exceeds 8.

### Parameters

**numPlayers** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number of client DataModels to create. Must be between 1 and 8.

**args** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An optional Roblox-serializable value forwarded to scripts inside the
test session.

### Returns

**Result 1** — `Variant`

The value passed to [StudioTestService:EndTest()](EndTest%20-%20method.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "StudioTestService-ExecuteMultiplayerTestAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTestService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioTestService#ExecuteMultiplayerTestAsync) · [Exact member record](../../../Records/Members/8d54e99b107e7fe4a0a1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
