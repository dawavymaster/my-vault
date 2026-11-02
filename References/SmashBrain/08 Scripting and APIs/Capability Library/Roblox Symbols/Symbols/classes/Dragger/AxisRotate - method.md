---
title: Dragger:AxisRotate — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Dragger/methods/Dragger:AxisRotate
owner: Dragger
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Dragger.yaml
source_sha256: d70906968327e6f21c2d448d4b0bed4247d9516a623d74f83d22f9ea73c61839
member_sha256: 6c9d85bf10fc86e24687d0b4223ffb13724496effe5686479f881c6728695707
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dragger.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Dragger:AxisRotate — method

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
Dragger:AxisRotate(axis: Axis = X) -> ()
```

Rotates the currently dragged part(s) by 90 degrees on the given axis.

Rotates the currently dragged part(s) by 90 degrees around the specified
world axis. This method can only be called while a drag is actively in
progress (after [Dragger:MouseDown()](MouseDown%20-%20method.md) has been called and
[Dragger:MouseMove()](MouseMove%20-%20method.md) has initiated movement). The `axis` parameter
defaults to [Axis.X](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Axis.md).

For single-part drags the rotation is performed about the snap face axis.
For multi-part drags the rotation is applied around the computed center of
the part group using a collision-aware routine that prevents overlap with
surrounding geometry.

### Parameters

**axis** — `Axis` — [Axis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Axis.md)

Default field: `"X"`.

The [Axis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Axis.md) (`X`, `Y`, or `Z`) around which to rotate.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dragger.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Dragger#AxisRotate) · [Exact member record](../../../Records/Members/48786121ad6548baff28.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
