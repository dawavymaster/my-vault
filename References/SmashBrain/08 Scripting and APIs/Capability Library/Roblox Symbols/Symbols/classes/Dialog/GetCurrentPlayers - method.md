---
title: Dialog:GetCurrentPlayers — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Dialog/methods/Dialog:GetCurrentPlayers
owner: Dialog
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Dialog.yaml
source_sha256: c1cd6f1cfc12613c802d3b6948a0bb4ccb57be061408efb1423ba9a69b201173
member_sha256: e9bec92da81ac10f3bc7cc8e0b468525b24e36c32aa8de37daf00ef88fe1e79c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dialog.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Dialog:GetCurrentPlayers — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Dialog.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#dialog) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Dialog:GetCurrentPlayers() -> Instances
```

Returns a list of players currently using the Dialog.

The GetCurrentPlayers function of a Dialog will return a list of
[Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) currently using the Dialog. If there are no players using
the dialog then the returned list will be empty.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Instances`

A list of [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) objects currently engaged in the Dialog.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Dialog-GetCurrentPlayers1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dialog.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Dialog#GetCurrentPlayers) · [Exact member record](../../../Records/Members/41336689e3955ad13ff8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
