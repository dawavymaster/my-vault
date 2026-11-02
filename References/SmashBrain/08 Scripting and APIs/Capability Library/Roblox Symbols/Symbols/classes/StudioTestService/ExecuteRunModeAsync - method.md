---
title: StudioTestService:ExecuteRunModeAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioTestService/methods/StudioTestService:ExecuteRunModeAsync
owner: StudioTestService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioTestService.yaml
source_sha256: f9ab56113a4e1bb820891a5d9740ba8635f7a15e4d4cb0b2ef575e70962a911e
member_sha256: 4e4f93de1e0c738dece40bd45cd9d12682277214fde283c97fc32025a0131c36
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTestService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioTestService:ExecuteRunModeAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioTestService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiotestservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioTestService:ExecuteRunModeAsync(args: Variant) -> Variant
```

Starts a Run test session and yields until it ends.

Starts a **Run** test session and yields until that session ends.

The `args` parameter can be retrieved using
[StudioTestService:GetTestArgs()](GetTestArgs%20-%20method.md). Returns the value passed to
[StudioTestService:EndTest()](EndTest%20-%20method.md), or `nil` if the test ended by other
means.

This method errors if a test session is already running.

### Parameters

**args** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Argument passed to the test session, or `nil`.

### Returns

**Result 1** — `Variant`

Value passed from [StudioTestService:EndTest()](EndTest%20-%20method.md), or `nil`.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTestService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioTestService#ExecuteRunModeAsync) · [Exact member record](../../../Records/Members/c899c8e0ea66c83f5519.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
