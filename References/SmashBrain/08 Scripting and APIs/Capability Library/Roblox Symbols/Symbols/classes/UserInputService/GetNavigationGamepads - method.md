---
title: UserInputService:GetNavigationGamepads — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UserInputService/methods/UserInputService:GetNavigationGamepads
owner: UserInputService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UserInputService.yaml
source_sha256: f0485ef80d6f5b5201b64a2d38a4c9e02a012a26a219068a0569c7b42bf81895
member_sha256: b1e9f6b0e2784ba6874c0d6bc8e88c04d0232cc1ae6fea00c65e33f4c7f37513
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserInputService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UserInputService:GetNavigationGamepads — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UserInputService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#userinputservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
UserInputService:GetNavigationGamepads() -> Array
```

Returns an array of gamepads connected and enabled for [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md)
navigation in descending order of priority.

This method returns an array of gamepads that are connected and enabled
for [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) navigation, but does not influence navigation
controls. This list is in descending order of priority, meaning it can be
iterated over to determine which gamepad should have navigation control.

See also
[SetNavigationGamepad()](SetNavigationGamepad%20-%20method.md),
[IsNavigationGamepad()](IsNavigationGamepad%20-%20method.md), and
[GetConnectedGamepads()](GetConnectedGamepads%20-%20method.md).

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

An array of [UserInputTypes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputType.md) that can be used for
navigation, in descending order of priority.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserInputService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UserInputService#GetNavigationGamepads) · [Exact member record](../../../Records/Members/021a24f6bf41381ecc6b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
