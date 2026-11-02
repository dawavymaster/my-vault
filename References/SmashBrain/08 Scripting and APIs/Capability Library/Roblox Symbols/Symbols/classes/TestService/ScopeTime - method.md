---
title: TestService:ScopeTime — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TestService/methods/TestService:ScopeTime
owner: TestService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TestService.yaml
source_sha256: 2c0e6dcc6c1da1262b07daa93f24a7a1fd7480feda91c472d2f2ec627a01151d
member_sha256: 739c0cf2b1e87209fee21a051f24a2e1b059cd96292656a40074a593870a02a0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TestService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TestService:ScopeTime — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TestService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#testservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TestService:ScopeTime() -> Dictionary
```

Returns a dictionary of per-scope physics simulation timings for
performance testing.

Returns a dictionary mapping physics simulation scopes to their measured
step times, used for per-scope physics performance testing. Raises an
error if the caller lacks permission.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Dictionary`

A dictionary mapping physics simulation scopes to their measured step
times.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TestService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TestService#ScopeTime) · [Exact member record](../../../Records/Members/a29a79798fa5276e2e65.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
