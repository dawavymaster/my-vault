---
title: Workspace:PGSIsEnabled — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Workspace/methods/Workspace:PGSIsEnabled
owner: Workspace
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Workspace.yaml
source_sha256: 2b92adb3943e0ed523ad8df7289e83753da8421e71f469279cb8d0162197fc80
member_sha256: e56b7a53378cba9834e162904b32ad07a3b88244dcafbafaf13ff461bf81728f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Workspace.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Workspace:PGSIsEnabled — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#workspace) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [WorldRoot](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WorldRoot.md).

### Declaration

```text
Workspace:PGSIsEnabled() -> boolean
```

Returns `true` if the game has the PGS Physics solver enabled.

Returns `true` if the game has the PGS Physics solver enabled.

As [Workspace.PGSPhysicsSolverEnabled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md) cannot be accessed by
scripts, the PGSIsEnabled function allows developers to tell which physics
solver the game is using.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `boolean`

True if the PGS solver is enabled.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Workspace.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Workspace#PGSIsEnabled) · [Exact member record](../../../Records/Members/d8c718840569db38f19a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
