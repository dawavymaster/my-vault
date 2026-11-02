---
title: GuiObject:TweenSizeAndPosition — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiObject/methods/GuiObject:TweenSizeAndPosition
owner: GuiObject
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiObject.yaml
source_sha256: bb493687dabcb35792764c2fc47b825ef0920c9bcf45717fb6e25ff2028d4075
member_sha256: 37cfb3aef88c0e0ff64edb15da35a16570d1306ba70a2b4e01ba16c8658fb6ef
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiObject:TweenSizeAndPosition — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guiobject) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md).

### Declaration

```text
GuiObject:TweenSizeAndPosition(endSize: UDim2, endPosition: UDim2, easingDirection: EasingDirection = Out, easingStyle: EasingStyle = Quad, time: float = 1, override: boolean = False, callback: Function = nil) -> boolean
```

Smoothly moves a GUI to a new size and position.

Smoothly resizes and moves a GUI to a new [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) size and
position in the specified time using the specified [EasingDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/EasingDirection.md)
and [EasingStyle](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/EasingStyle.md).

This function will return whether the tween will play. Normally this will
always return `true`, but it will return `false` if another tween is
active and override is set to `false`.

See also [GuiObject:TweenSize()](TweenSize%20-%20method.md) and
[GuiObject:TweenSizeAndPosition()](TweenSizeAndPosition%20-%20method.md).

### Deprecation notice

This function is deprecated in favor of using [TweenService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TweenService.md), which
allows for better customization using an object-oriented and event-based
approach.

- The `easingDirection`, `easingStyle`, and `time` parameters are handled
  by a [TweenInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md)
- The `override` parameter is no longer relevant; tweens always override
  previous tweens on the same property.
- The `callback` parameter is better suited by the [Tween.Completed](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Tween.md)
  event. The [PlaybackState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PlaybackState.md) enum passed by that event provides a
  more detailed description of the tween's completion state.

### Parameters

**endSize** — `UDim2` — [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The size that the GUI should resize.

**endPosition** — `UDim2` — [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Where the GUI should move to.

**easingDirection** — `EasingDirection` — [EasingDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/EasingDirection.md)

Default field: `"Out"`.

The direction in which to ease the GUI to the _endSize_ and
_endPosition_.

**easingStyle** — `EasingStyle` — [EasingStyle](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/EasingStyle.md)

Default field: `"Quad"`.

The style in which to ease the GUI to the _endSize_ and _endPosition_.

**time** — `float`

Default field: `1`.

How long, in seconds, the tween should take to complete.

**override** — `boolean`

Default field: `false`.

Whether the tween will override an in-progress tween.

**callback** — `Function`

Default field: `"nil"`.

A callback function to execute when the tween completes.

### Returns

**Result 1** — `boolean`

Whether the tween will play.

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
  "GuiObject-TweenSizeAndPosition1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiObject#TweenSizeAndPosition) · [Exact member record](../../../Records/Members/cd63ad58384e8a6f1bbc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
