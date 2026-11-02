---
title: Mouse.IconContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Mouse/properties/Mouse.IconContent
owner: Mouse
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Mouse.yaml
source_sha256: 2dfbc823e52dd6c65f1c81a3051eaef895627098ad45d971ddd6f081210c1da4
member_sha256: 5b1012f9d6908101be13bee433ec8ddb1b2a0d39c4f6d180501604f6a2814af0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Mouse.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Mouse.IconContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Mouse.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#mouse) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Mouse.IconContent: Content
```

The content of the image used as the [Mouse](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Mouse.md) icon. Only supports
asset URIs.

**Icon** is a property that determines the image used as the pointer. If
blank, a default arrow is used. While the cursor hovers over a
[GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md), this property is temporarily ignored. This property
only supports asset URIs.

To hide the cursor entirely, **do not** use a transparent image &ndash;
instead, set [UserInputService.MouseIconEnabled](../UserInputService/MouseIconEnabled%20-%20property.md) to false.

For getting/setting the user mouse icon in experiences, you should use
[UserInputService.MouseIcon](../UserInputService/MouseIcon%20-%20property.md). [Mouse.Icon](Icon%20-%20property.md) will be deprecated
after the new API for plugins to set the mouse cursor is released.

##### Designing a Cursor

The following guidelines may prove useful when creating your own mouse
cursors:

- The dimensions of the image used determines the size of the cursor.
- The dimensions of the image should not exceed 256 pixels on any axis.
- The **center** of the image is where mouse inputs are issued.
- The default mouse image is 64x64 pixels, with the mouse taking up 17x24
  pixels of space.

##### System Cursors

When using a [PluginMouse](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginMouse.md) retrieved from [Plugin:GetMouse()](../Plugin/GetMouse%20-%20method.md),
you can use the following icons similar to your system's default cursors,
such as hands, arrows, I-beams, etc. You can use these with GUI events
like [MouseEnter](../GuiObject/MouseEnter%20-%20event.md),
[MouseLeave](../GuiObject/MouseLeave%20-%20event.md), and
[MouseButton1Down](../GuiButton/MouseButton1Down%20-%20event.md) to provide a
consistent Studio experience when interacting with certain kinds of GUI
components. Note that these only work for Studio plugins; they will not
work for other [Mouse](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Mouse.md) objects.

<table>
    <thead>
        <tr>
            <th>Look*</th>
            <th>Asset</th>
            <th>Suggested Use</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Pointer.png)
</td>
            <td><code>rbxasset://SystemCursors/Arrow</code></td>
            <td>Default clicking and selection.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-PointingHand.png)
</td>
            <td><code>rbxasset://SystemCursors/PointingHand</code></td>
            <td>Hovering over an active link/button.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-OpenHand.png)
</td>
            <td><code>rbxasset://SystemCursors/OpenHand</code></td>
            <td>Hovering over a draggable item.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-GrabbingHand.png)
</td>
            <td><code>rbxasset://SystemCursors/ClosedHand</code></td>
            <td>Dragging an item.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-IBeam.png)
</td>
            <td><code>rbxasset://SystemCursors/IBeam</code></td>
            <td>Hovering in a text field.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNS.png)
</td>
            <td><code>rbxasset://SystemCursors/SizeNS</code></td>
            <td>Hovering over a vertical resize handle.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeEW.png)
</td>
            <td><code>rbxasset://SystemCursors/SizeEW</code></td>
            <td>Hovering over a horizontal resize handle.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNESW.png)
</td>
            <td><code>rbxasset://SystemCursors/SizeNESW</code></td>
            <td>Hovering over a corner resize handle.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNWSE.png)
</td>
            <td><code>rbxasset://SystemCursors/SizeNWSE</code></td>
            <td>Hovering over a corner resize handle.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeAll.png)
</td>
            <td><code>rbxasset://SystemCursors/SizeAll</code></td>
            <td>Hovering over a multi-direction resize handle.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeSplitV.png)
</td>
            <td><code>rbxasset://SystemCursors/SplitNS</code></td>
            <td>Hovering over a vertical "split" handle.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeSplitH.png)
</td>
            <td><code>rbxasset://SystemCursors/SplitEW</code></td>
            <td>Hovering over a horizontal "split" handle.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Forbidden.png)
</td>
            <td><code>rbxasset://SystemCursors/Forbidden</code></td>
            <td>Hovering over a locked/forbidden item.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Wait.png)
</td>
            <td><code>rbxasset://SystemCursors/Wait</code></td>
            <td>Indicating an action is in progress.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Busy.png)
</td>
            <td><code>rbxasset://SystemCursors/Busy</code></td>
            <td>Indicating the system is busy.</td>
        </tr>
        <tr>
            <td>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Crosshair.png)
</td>
            <td><code>rbxasset://SystemCursors/Cross</code></td>
            <td>Hovering over a pinpoint selection area.</td>
        </tr>
    </tbody>
</table>


* These appearances are approximations &mdash; the actual look is dependent on your operating system.

**Type:** `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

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
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Input"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "dragon-mouse-icon"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Mouse.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Mouse#IconContent) · [Exact member record](../../../Records/Members/f24adab6cee107ad5885.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
