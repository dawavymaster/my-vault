---
title: WorldRoot:BulkMoveTo — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WorldRoot/methods/WorldRoot:BulkMoveTo
owner: WorldRoot
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WorldRoot.yaml
source_sha256: 6f49529f617f2c423fc5d5c71028e68d8c181f3ef31ad6fb26a6a05e7c262f2b
member_sha256: 30d57afec30b9ed71b3e291f908a409f3ffa14a297135cf52111b49fdfb621c4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WorldRoot:BulkMoveTo — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WorldRoot.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#worldroot) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
WorldRoot:BulkMoveTo(partList: Instances, cframeList: Array, eventMode: BulkMoveMode = FireAllEvents) -> ()
```

Moves an array of [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) to an array of
[CFrames](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md).

This function moves an array of [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) to an array of
[CFrames](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) without necessarily firing the default property
[Changed](../Object/Changed%20-%20event.md) events. This provides a very fast way to
move large numbers of parts, as you don't have to pay the cost of separate
property sets for each individual part.

Both `partList` and `cframeList` are sequential arrays (Luau tables with
integer indices starting at 1), not dictionaries. Each part at index `i`
in `partList` is moved to the [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) at index `i` in
`cframeList`. The arrays must contain the same number of entries.

```lua
local Workspace = game:GetService("Workspace")

local partList = { Workspace.Part1, Workspace.Part2 }
local cframeList = { CFrame.new(0, 5, 0), CFrame.new(10, 5, 0) }
Workspace:BulkMoveTo(partList, cframeList, Enum.BulkMoveMode.FireCFrameChanged)
```

The third argument allows you to further optimize the movement operation.
By default, the [Changed](../Object/Changed%20-%20event.md) event of each part fires
for [Position](../BasePart/Position%20-%20property.md),
[Orientation](../BasePart/Orientation%20-%20property.md), and
[CFrame](../BasePart/CFrame%20-%20property.md). However, if you specify
[FireCFrameChanged](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/BulkMoveMode.md) as the third argument, only the
[Changed](../Object/Changed%20-%20event.md) event for the
[CFrame](../BasePart/CFrame%20-%20property.md) property will fire.

Note that you should only use this function if you're sure that part
movement is a bottleneck in your code. Simply setting the
[CFrame](../BasePart/CFrame%20-%20property.md) property of individual parts and welded
models is fast enough in the majority of cases.

### Parameters

**partList** — `Instances`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) to be moved. Each entry is
matched by index to the corresponding entry in `cframeList`.

**cframeList** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of [CFrames](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) that the parts will be moved to,
matched by index to `partList`. Both arrays must be the same length.

**eventMode** — `BulkMoveMode` — [BulkMoveMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/BulkMoveMode.md)

Default field: `"FireAllEvents"`.

An [BulkMoveMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/BulkMoveMode.md) enum specifying which
[Changed](../Object/Changed%20-%20event.md) events fire during the move. Default is
[FireAllEvents](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/BulkMoveMode.md).

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WorldRoot.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot#BulkMoveTo) · [Exact member record](../../../Records/Members/3553a788ec74976bcce8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
