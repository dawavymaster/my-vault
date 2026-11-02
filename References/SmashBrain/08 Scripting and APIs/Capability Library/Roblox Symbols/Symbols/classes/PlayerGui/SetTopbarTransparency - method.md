---
title: PlayerGui:SetTopbarTransparency — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PlayerGui/methods/PlayerGui:SetTopbarTransparency
owner: PlayerGui
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PlayerGui.yaml
source_sha256: 3e8ad1df7c62ca930b57cf05b74b90f203021124952145c5e7fb66e585bb68ff
member_sha256: 248fd6f4ff6ef5d9851cbcab4eac43c02b7360dee385534ba891ddc6cbcfa73b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PlayerGui:SetTopbarTransparency — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#playergui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "PlayerReplicated"]`.

Owner declared inheritance: [BasePlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePlayerGui.md).

### Declaration

```text
PlayerGui:SetTopbarTransparency(transparency: float) -> ()
```

Sets the transparency of the top bar.

This method sets the transparency of the top bar [CoreGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md). A value
of `0` is completely opaque and a value of `1` is completely transparent.
Values outside of the range `[0, 1]` are clamped. The default transparency
of the topbar is `0.5`.

Using the [StarterGui:SetCore()](../StarterGui/SetCore%20-%20method.md) method with the `"TopbarEnabled"`
option allows you to enable/disable the entire topbar and all of its
features (player list, health, etc). By contrast, this method only affects
how the top bar is displayed.

### Parameters

**transparency** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A number between 0 (completely opaque) and 1 (completely transparent).
Values outside this range are clamped.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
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
  "PlayerGui-SetTopbarTransparency1",
  "custom-topbar-style"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PlayerGui#SetTopbarTransparency) · [Exact member record](../../../Records/Members/f79d8246b2ae56cdc044.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
