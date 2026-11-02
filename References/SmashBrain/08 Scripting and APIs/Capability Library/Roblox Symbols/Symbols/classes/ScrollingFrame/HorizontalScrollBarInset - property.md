---
title: ScrollingFrame.HorizontalScrollBarInset — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScrollingFrame/properties/ScrollingFrame.HorizontalScrollBarInset
owner: ScrollingFrame
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScrollingFrame.yaml
source_sha256: e08dcfb8d9de984ff41e7dca14e4972958cc9a3d48c04b3c3c8b75774b674e1a
member_sha256: 208d7a50085501f788167bb41e6c4d86cc9f80c83f08960398e70a2bae8f65be
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScrollingFrame.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScrollingFrame.HorizontalScrollBarInset — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScrollingFrame.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scrollingframe) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
ScrollingFrame.HorizontalScrollBarInset: ScrollBarInset
```

Indicates whether [CanvasSize](CanvasSize%20-%20property.md) is inset by
[ScrollBarThickness](ScrollBarThickness%20-%20property.md) on the
horizontal axis.

Indicates whether the scrollable canvas is inset by
[ScrollBarThickness](ScrollBarThickness%20-%20property.md) to account
for the horizontal scroll bar. Because the horizontal scroll bar occupies
space along the bottom edge, this inset reduces the canvas height.
Defaults to [ScrollBarInset.None](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScrollBarInset.md).

- [None](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScrollBarInset.md) — the canvas is never inset; content may be
  obscured behind the horizontal scroll bar when it is visible.
- [ScrollBar](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScrollBarInset.md) — the canvas is inset only while the
  horizontal scroll bar is visible.
- [Always](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScrollBarInset.md) — the canvas is always inset regardless of
  whether the horizontal scroll bar is visible.

**Type:** `ScrollBarInset` — [ScrollBarInset](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScrollBarInset.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Scrolling",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScrollingFrame.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame#HorizontalScrollBarInset) · [Exact member record](../../../Records/Members/95a8b0d4221294bcb066.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
