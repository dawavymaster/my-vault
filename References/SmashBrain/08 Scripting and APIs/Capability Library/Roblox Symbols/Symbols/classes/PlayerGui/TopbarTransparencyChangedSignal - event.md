---
title: PlayerGui.TopbarTransparencyChangedSignal — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PlayerGui/events/PlayerGui.TopbarTransparencyChangedSignal
owner: PlayerGui
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PlayerGui.yaml
source_sha256: 3e8ad1df7c62ca930b57cf05b74b90f203021124952145c5e7fb66e585bb68ff
member_sha256: 35bce4669dd35a8590a01b31e31ae4803463e4ab5e51f4fef67cac50ae0c4bc4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PlayerGui.TopbarTransparencyChangedSignal — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#playergui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "PlayerReplicated"]`.

Owner declared inheritance: [BasePlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePlayerGui.md).

### Declaration

```text
PlayerGui.TopbarTransparencyChangedSignal(transparency: float)
```

Fires when the transparency of the Topbar CoreGui changes.

Fires whenever the transparency of the topbar [CoreGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md) changes,
such as after a call to [PlayerGui:SetTopbarTransparency()](SetTopbarTransparency%20-%20method.md). The
event passes the new transparency as its `transparency` argument, a value
in the range `[0, 1]`. It only fires when the clamped transparency differs
from the previous value, so setting the same value again does not re-fire
it.

### Parameters

**transparency** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The new topbar transparency after the change, a number between 0
(completely opaque) and 1 (completely transparent).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "PlayerGui-TopbarTransparencyChangedSignal1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PlayerGui#TopbarTransparencyChangedSignal) · [Exact member record](../../../Records/Members/c38401666a3bb2b6d4a7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
