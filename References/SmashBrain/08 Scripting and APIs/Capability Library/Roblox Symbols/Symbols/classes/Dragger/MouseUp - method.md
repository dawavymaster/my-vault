---
title: Dragger:MouseUp — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Dragger/methods/Dragger:MouseUp
owner: Dragger
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Dragger.yaml
source_sha256: d70906968327e6f21c2d448d4b0bed4247d9516a623d74f83d22f9ea73c61839
member_sha256: 04dbac74c0e7413465536a7b6336a29fda6cafd88d2bb246f87710639eb01367
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dragger.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Dragger:MouseUp — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Dragger.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#dragger) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

**Owner deprecation notice:**

This class has been deprecated, as it does not work well with
[FilteringEnabled](../Workspace/FilteringEnabled%20-%20property.md), and should not be used in
new work.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Dragger:MouseUp() -> ()
```

Stops the current dragging action (made by [Dragger:MouseDown()](MouseDown%20-%20method.md)).

Stops the current dragging action initiated by
[Dragger:MouseDown()](MouseDown%20-%20method.md). If parts were actively being dragged, this
method re-joins them to adjacent geometry and finalizes their position. If
`MouseDown` was called but the mouse never moved far enough to begin
actual dragging, the state is simply reset. In both cases camera mouse-pan
is re-enabled.

Calling this method without a prior [Dragger:MouseDown()](MouseDown%20-%20method.md) throws an
error.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Physics"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dragger.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Dragger#MouseUp) · [Exact member record](../../../Records/Members/ca25f2a5e9b435c2c500.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
