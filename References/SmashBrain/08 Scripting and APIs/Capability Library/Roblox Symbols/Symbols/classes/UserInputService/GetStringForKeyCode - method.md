---
title: UserInputService:GetStringForKeyCode — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UserInputService/methods/UserInputService:GetStringForKeyCode
owner: UserInputService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UserInputService.yaml
source_sha256: f0485ef80d6f5b5201b64a2d38a4c9e02a012a26a219068a0569c7b42bf81895
member_sha256: bcc240999c9888d1022078b4a50bd1911e8b66c2b5f76fa71983cc3464a929ab
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserInputService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UserInputService:GetStringForKeyCode — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UserInputService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#userinputservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
UserInputService:GetStringForKeyCode(keyCode: KeyCode, format: KeyCodeStringFormat = Default) -> string
```

Returns a string representing a key the user should press in order to
input a given [KeyCode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md), optionally in an abbreviated format.

This method returns a string representing a key the user should press in
order to input a given [KeyCode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md), keeping in mind their keyboard
layout. For key codes that require some modifier to be held, this method
returns the key to be pressed in addition to the modifier. See the
examples below for further explanation.

For most use cases, consider using [InputActionLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputActionLabel.md) instead. It is
a [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) that automatically displays the correct key text or
icon for an [InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md) and updates when the player switches input
devices or rebinds the action, without any scripting.
`GetStringForKeyCode()` remains useful for advanced or fully custom
interfaces where you need the raw display string.

When using Roblox with a non‑QWERTY keyboard layout, key codes are mapped
to equivalent QWERTY positions. For example, pressing <kbd>A</kbd> on an
AZERTY keyboard results in [KeyCode.Q](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md), potentially leading to
mismatched information on experience UI elements. This method solves the
issue by providing the actual key to be pressed while using non‑QWERTY
keyboard layouts.

<table size="small">
  <thead>
    <tr>
      <th>KeyCode</th>
      <th>QWERTY Return</th>
      <th>AZERTY Return</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Enum.KeyCode.Q</code></td>
      <td><code>Q</code></td>
      <td><code>A</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.W</code></td>
      <td><code>W</code></td>
      <td><code>Z</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Equals</code></td>
      <td><code>=</code></td>
      <td><code>=</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.At</code></td>
      <td><code>2</code> because <code>@</code> is typed with <kbd>Shift</kbd><kbd>2</kbd></td>
      <td><code>É</code></td>
    </tr>
  </tbody>
</table>

#### Abbreviated Format

When `format` is set to [KeyCodeStringFormat.Abbreviated](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCodeStringFormat.md), the method
returns shortened key names suitable for compact UI elements, for example
`"LCtrl"` instead of `"LeftControl"`, `"Bksp"` instead of `"Backspace"`,
or `"Esc"` instead of `"Escape"`. If no abbreviation exists for the given
key code, the default string is returned.

#### Gamepad Usage

`GetStringForKeyCode()` returns the string mapping for the [KeyCode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md)
for the most recently connected gamepad. If the connected controller is
not supported, the method returns the default string conversion for the
requested key code.

The following example shows how you can map custom assets for
[ButtonA](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md):

```
local UserInputService = game:GetService("UserInputService")

local imageLabel = script.Parent
local key = Enum.KeyCode.ButtonA

local mappings = {
	ButtonA = "rbxasset://BUTTON_A_ASSET", -- Replace with the desired ButtonA asset
	ButtonCross = "rbxasset://BUTTON_CROSS_ASSET"  -- Replace with the desired ButtonCross asset
}

local mappedKey = UserInputService:GetStringForKeyCode(key)
local image = mappings[mappedKey]

imageLabel.Image = image
```

#### Gamepad Mappings

The directional pad key codes do not have any differences based on device.
[KeyCode.ButtonSelect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md) has slightly different behavior in some cases.
Use both PlayStation mappings to ensure users see the correct buttons.

<table size="small">
  <thead>
    <tr>
      <th>KeyCode</th>
      <th>PlayStation Return Value</th>
      <th>Xbox Return Value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Enum.KeyCode.ButtonA</code></td>
      <td><code>ButtonCross</code></td>
      <td><code>ButtonA</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonB</code></td>
      <td><code>ButtonCircle</code></td>
      <td><code>ButtonB</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonX</code></td>
      <td><code>ButtonSquare</code></td>
      <td><code>ButtonX</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonY</code></td>
      <td><code>ButtonTriangle</code></td>
      <td><code>ButtonY</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonL1</code></td>
      <td><code>ButtonL1</code></td>
      <td><code>ButtonLB</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonL2</code></td>
      <td><code>ButtonL2</code></td>
      <td><code>ButtonLT</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonL3</code></td>
      <td><code>ButtonL3</code></td>
      <td><code>ButtonLS</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonR1</code></td>
      <td><code>ButtonR1</code></td>
      <td><code>ButtonRB</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonR2</code></td>
      <td><code>ButtonR2</code></td>
      <td><code>ButtonRT</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonR3</code></td>
      <td><code>ButtonR3</code></td>
      <td><code>ButtonRS</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonStart</code></td>
      <td><code>ButtonOptions</code></td>
      <td><code>ButtonStart</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonSelect</code></td>
      <td><code>ButtonTouchpad</code> and <code>ButtonShare</code></td>
      <td><code>ButtonSelect</code></td>
    </tr>
  </tbody>
</table>

#### Legacy System Images

When using a [KeyCode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md) that may be better represented as an image,
such as for an [ImageLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageLabel.md) in a user interface, you can use the
following legacy icons. However, it's recommended that you use
[GetImageForKeyCode()](GetImageForKeyCode%20-%20method.md) as a
more modern, cross‑platform method to retrieve Xbox and PlayStation
controller icons.

<table size="small">
  <thead>
    <tr>
      <th>KeyCode</th>
      <th>Asset ID</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Enum.KeyCode.ButtonX</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxX.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonY</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxY.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonA</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxA.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonB</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxB.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.DPadLeft</code></td>
      <td><code>rbxasset://textures/ui/Controls/dpadLeft.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.DPadRight</code></td>
      <td><code>rbxasset://textures/ui/Controls/dpadRight.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.DPadUp</code></td>
      <td><code>rbxasset://textures/ui/Controls/dpadUp.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.DPadDown</code></td>
      <td><code>rbxasset://textures/ui/Controls/dpadDown.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonSelect</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxView.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonStart</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxmenu.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonL1</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxLB.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonR1</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxRB.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonL2</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxLT.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonR2</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxRT.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonL3</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxLS.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.ButtonR3</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxRS.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Thumbstick1</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxLSDirectional.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Thumbstick2</code></td>
      <td><code>rbxasset://textures/ui/Controls/xboxRSDirectional.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Backspace</code></td>
      <td><code>rbxasset://textures/ui/Controls/backspace.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Return</code></td>
      <td><code>rbxasset://textures/ui/Controls/return.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.LeftShift</code></td>
      <td><code>rbxasset://textures/ui/Controls/shift.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.RightShift</code></td>
      <td><code>rbxasset://textures/ui/Controls/shift.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Tab</code></td>
      <td><code>rbxasset://textures/ui/Controls/tab.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Quote</code></td>
      <td><code>rbxasset://textures/ui/Controls/apostrophe.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Comma</code></td>
      <td><code>rbxasset://textures/ui/Controls/comma.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Backquote</code></td>
      <td><code>rbxasset://textures/ui/Controls/graveaccent.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Period</code></td>
      <td><code>rbxasset://textures/ui/Controls/period.png</code></td>
    </tr>
    <tr>
      <td><code>Enum.KeyCode.Space</code></td>
      <td><code>rbxasset://textures/ui/Controls/spacebar.png</code></td>
    </tr>
  </tbody>
</table>

### Parameters

**keyCode** — `KeyCode` — [KeyCode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [KeyCode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md) to get the display string for.

**format** — `KeyCodeStringFormat` — [KeyCodeStringFormat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCodeStringFormat.md)

Default field: `"Default"`.

An [KeyCodeStringFormat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCodeStringFormat.md) value that controls the format of the
returned string. Defaults to [KeyCodeStringFormat.Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCodeStringFormat.md). Pass
[KeyCodeStringFormat.Abbreviated](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCodeStringFormat.md) to get shortened labels
suitable for compact UI such as `"Bksp"`, `"LCtrl"`, or `"Esc"`.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

A string representing the key the user should press for the given key
code, formatted according to the specified [KeyCodeStringFormat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCodeStringFormat.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserInputService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UserInputService#GetStringForKeyCode) · [Exact member record](../../../Records/Members/e3443a3f3f9229cba646.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
