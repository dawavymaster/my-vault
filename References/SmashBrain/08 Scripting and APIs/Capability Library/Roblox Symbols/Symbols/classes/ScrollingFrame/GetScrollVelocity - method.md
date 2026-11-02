---
title: ScrollingFrame:GetScrollVelocity — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScrollingFrame/methods/ScrollingFrame:GetScrollVelocity
owner: ScrollingFrame
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScrollingFrame.yaml
source_sha256: e08dcfb8d9de984ff41e7dca14e4972958cc9a3d48c04b3c3c8b75774b674e1a
member_sha256: 5bde1d63a58b3355a4ac053a25ddc1579db7874846f0d45fc3aa9971aa8d7502
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScrollingFrame.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScrollingFrame:GetScrollVelocity — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScrollingFrame.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scrollingframe) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
ScrollingFrame:GetScrollVelocity() -> Vector2
```

Returns a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) representing the current inertial scroll
velocity after the user stops their input.

Returns a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) representing the current inertial scroll
velocity after the user stops their input, for example lifts their finger
off the `ScrollingFrame` on a touch-enabled device.

Note that this method may only produce noticable data on an actual device
or in an emulated scenario from Studio's **Device&nbsp;Emulator**.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

The current inertial scroll velocity in pixels per second on each
axis, or `(0, 0)` if the frame is not coasting.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScrollingFrame.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame#GetScrollVelocity) · [Exact member record](../../../Records/Members/d75e1c704b03a4344a12.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
