---
title: UserService:GetUserFromGlobalUserIdAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UserService/methods/UserService:GetUserFromGlobalUserIdAsync
owner: UserService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UserService.yaml
source_sha256: ca00a13b14166154b9aaf7e53ae9b38c129f5b77f9e30f18d1d79459034d4342
member_sha256: 5c2383d5d38f1885de439bd8beace033dc8260cb223adc14f2ab5cbb83381e8e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UserService:GetUserFromGlobalUserIdAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UserService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#userservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
UserService:GetUserFromGlobalUserIdAsync(userId: int64) -> User
```

Returns a [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) for the given global user ID within the current
experience.

Resolves a global user ID to a [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) for the current experience
domain. Use this when you have a legacy global user ID (for example, one
previously saved in a data store) and need the corresponding
[User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) value.

This is a server-only yielding call.

### Parameters

**userId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The global user ID to resolve.

### Returns

**Result 1** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

User: The [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) representing the resolved domain-scoped
identity.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "UserService-GetUserFromGlobalUserIdAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UserService#GetUserFromGlobalUserIdAsync) · [Exact member record](../../../Records/Members/a9b5b092abc9dc5320e6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
