---
title: GamepadService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GamepadService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GamepadService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GamepadService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GamepadService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The GamepadService is internally responsible for handling inputs from various
controllers, such as Xbox One or PlayStation DualShock controllers.


The GamepadService is internally responsible for handling inputs from various
controllers, such as Xbox One or PlayStation DualShock controllers. It also
handles APIs used with the gamepad virtual cursor. You can enable the gamepad
cursor for your experience by setting [VirtualCursorMode](../enums/VirtualCursorMode.md) under
[StarterGui](StarterGui.md) to `Enabled`.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Properties

### GamepadService.GamepadCursorEnabled

The state of the gamepad virtual cursor.


This boolean is a read only variable that maintains the state of the
gamepad virtual cursor. You can read this property but not write to it.


**Code Samples:** ["GamepadService-GamepadCursorEnabled"]

**Type:** boolean

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

## Methods

### GamepadService:DisableGamepadCursor

Disables the gamepad cursor, if currently enabled.


This function disables the gamepad cursor, if it's currently enabled.


**Code Samples:** ["GamepadService-DisableGamepadCursor"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### GamepadService:EnableGamepadCursor

Enables the gamepad cursor or updates its position.


This function enables the gamepad cursor if it's currently disabled. If
the cursor is already enabled, calling the API updates the cursor's
position. The function accepts a [GuiObject](GuiObject.md) parameter,
but there are some invalid cases. Please note that in order to set the
cursor to the default position, `nil` must be passed in as a parameter.
Providing no argument will result in an error.

<table>
  <thread>
    <tr>
      <th>Input GuiObject</th>
      <th>Cursor Starting Position</th>
    </tr>
  </thread>
  <tbody>
    <tr>
      <td><code>Nil</code></td>
      <td>Default position</td>
    </tr>
    <tr>
      <td>Not a GuiObject</td>
      <td>Cursor does not appear, errors<td>
    </tr>
    <tr>
      <td>Not a child of BasePlayerGui</td>
      <td>Cursor does not appear, errors</td>
    </tr>
    <tr>
      <td>GuiObject has Visible 2 set to false or any parent visible set 
          to false</td>
      <td>Default position with warning</td>
    </tr>
    <tr>
      <td>Child of ScreenGui 1 with Enabled 1 set to false</td>
      <td>Default position with warning</td>
    </tr>
    <tr>
      <td>Child of BillboardGui 4 or SurfaceGui</td>
      <td>Default position with warning</td>
    </tr>
    <tr>
      <td>GuiObject outside the viewport (Or, any part of the gui object 
        that is off screen)</td>
      <td>Default position with warning</td>
    </tr>
    <tr>
      <td>Child of ScrollingFrame with clipping set to false: GuiObject 
        outside of scrolling frame (Object child of scrolling frame and 
        not visible on screen)</td>
      <td>Default position with warning</td>
    </tr>
    <tr>
      <td>Child of ScrollingFrame with clipping set to true: GuiObject 
        outside scrolling frame window but inside viewport</td>
      <td>GuiObject moves into the scrolling frame and starts the cursor 
        centered over the object</td>
    </tr>
    <tr>
      <td>GuiObject inside the frame and visible</td>
      <td>Cursor starts centered on the GuiObject</td>
    </tr>
  </tbody>
</table>


**Code Samples:** ["GamepadService-EnableGamepadCursor"]

**Parameters**

- guiObject (`Instance`): A [GuiObject](GuiObject.md) to center the virtual cursor on when enabled, or
`nil` to use the default cursor position.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#gamepadservice) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
