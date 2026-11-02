---
title: GamepadService:EnableGamepadCursor — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GamepadService/methods/GamepadService:EnableGamepadCursor
owner: GamepadService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GamepadService.yaml
source_sha256: 07b06f17ff7c42ea5f617c4656babc12535e62ab05a1787b3df7794fa80369ba
member_sha256: 097f458b90080c5ddf0e958d0c45618ffa2cc66cedcda66e1a018e74dd6d2556
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GamepadService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GamepadService:EnableGamepadCursor — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GamepadService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#gamepadservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GamepadService:EnableGamepadCursor(guiObject: Instance) -> ()
```

Enables the gamepad cursor or updates its position.

This function enables the gamepad cursor if it's currently disabled. If
the cursor is already enabled, calling the API updates the cursor's
position. The function accepts a [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) parameter,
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

### Parameters

**guiObject** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) to center the virtual cursor on when enabled, or
`nil` to use the default cursor position.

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
    "Input"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GamepadService-EnableGamepadCursor"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GamepadService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GamepadService#EnableGamepadCursor) · [Exact member record](../../../Records/Members/bd24d89b1c15081a1bb5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
