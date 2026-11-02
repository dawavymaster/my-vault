---
title: StyleQuery — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StyleQuery.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleQuery.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StyleQuery

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleQuery.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Instance used to set conditions such as `"MaxSize"` and `"PreferredInput"` for
a [StyleRule](StyleRule.md).


`StyleQuery` is an instance used to set conditions like `"MaxSize"` and
`"PreferredInput"` for a [StyleRule](StyleRule.md). If the conditions are `true`, the
rule's `@` selector is enabled. This is helpful to author styling with dynamic
container sizes and cross-platform UI.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### StyleQuery.IsActive

A boolean that determines whether a [StyleRule.Selector](StyleRule.md) of `@` will
match the [StyleQuery](StyleQuery.md) name.


A boolean that determines whether a [StyleRule.Selector](StyleRule.md) of `@` will
match the `StyleQuery` name. For example, if a `StyleQuery` named
`SmGamepad` has conditions set for [UserInputService.PreferredInput](UserInputService.md)
of [Gamepad](../enums/PreferredInput.md) and
[GuiService.ViewportDisplaySize](GuiService.md) of [Small](../enums/DisplaySize.md)
and both of these conditions are `true` (player is playing on a small
display size and using a gamepad), the parent of the `StyleQuery` will
match any [StyleRule.Selector](StyleRule.md) `@SmGamepad`.

#### Conditions

<table>
<thead>
  <tr>
    <th>Condition</th>
    <th>Type</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>AspectRatioRange</code></td>
    <td><code>Datatype.NumberRange</code></td>
    <td>Evaluates to <code>true</code> if the parent width-to-height ratio of <code>Class.GuiBase2d.AbsoluteSize</code> is greater than or equal to <code>AspectRatioRange.Min</code> and less than <code>AspectRatioRange.Max</code>.</td>
  </tr>
  <tr>
    <td><code>MaxSize</code></td>
    <td><code>Datatype.Vector2</code></td>
    <td>Evaluates to <code>true</code> if the parent <code>Class.GuiBase2d.AbsoluteSize</code> is less than <code>MaxSize</code>.</td>
  </tr>
  <tr>
    <td><code>MinSize</code></td>
    <td><code>Datatype.Vector2</code></td>
    <td>Evaluates to <code>true</code> if the parent <code>Class.GuiBase2d.AbsoluteSize</code> is greater than or equal to <code>MinSize</code>.</td>
  </tr>
  <tr>
    <td><code>PreferredInput</code></td>
    <td><code>Enum.PreferredInput</code></td>
    <td>Evaluates to <code>true</code> if <code>PreferredInput</code> matches <code>Class.UserInputService.PreferredInput</code>.</td>
  </tr>
  <tr>
    <td><code>PreferredTextSize</code></td>
    <td><code>Enum.PreferredTextSize</code></td>
    <td>Evaluates to <code>true</code> if <code>PreferredTextSize</code> matches <code>Class.GuiService.PreferredTextSize</code>.</td>
  </tr>
  <tr>
    <td><code>ReducedMotionEnabled</code></td>
    <td>boolean</td>
    <td>Evaluates to <code>true</code> if <code>ReducedMotionEnabled</code> matches <code>Class.GuiService.ReducedMotionEnabled</code>.</td>
  </tr>
  <tr>
    <td><code>ViewportDisplaySize</code></td>
    <td><code>Enum.DisplaySize</code></td>
    <td>Evaluates to <code>true</code> if <code>ViewportDisplaySize</code> matches <code>Class.GuiService.ViewportDisplaySize</code>.</td>
  </tr>
</tbody>
</table>


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### StyleQuery:GetCondition

Returns the value of a specific condition in the `StyleQuery`.


Returns the value of a specific condition in the `StyleQuery`.


**Parameters**

- name (`string`): String name of the condition, for example `"MaxSize"` or
`"ViewportDisplaySize"`.


**Returns**

- result (`Variant`): Value of the condition.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleQuery:GetConditions

Returns a dictionary of key-value pairs describing the conditoins set on
the `StyleQuery`.


Returns a dictionary of key-value pairs describing the conditoins set on
the `StyleQuery`.


**Returns**

- result (`Dictionary`): Dictionary of key-value pairs describing the conditions set on the
`StyleQuery`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleQuery:SetCondition

Sets a new condition (or modifies an existing condition) for the
`StyleQuery`. The `name` parameter should be a valid condition of
`StyleQuery`, and the assigned value should match the condition's value
type, for example [Vector2](../datatypes/Vector2.md) for `MaxSize` or
[PreferredInput](../enums/PreferredInput.md) for `PreferredInput`.

Attempts to assign invalid condition names such as `"Size"` or `"Input"`
will silently fail. Type mismatches such as [UDim2](../datatypes/UDim2.md) for `MaxSize`
or `string` for `ReducedMotionEnabled` will also fail.

To set multiple conditions for a `StyleQuery` at once, see
[SetConditions()](StyleQuery.md).


**Code Samples:** ["StyleQuery-SetCondition"]

**Parameters**

- name (`string`): Condition name to set, for example `"MinSize"`.


- value (`Variant`): Condition value to set, for example [Vector2.new(100, 0)](../datatypes/Vector2.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleQuery:SetConditions

Lets you declare and set multiple conditions of the `StyleQuery` at once.


Similar to [SetCondition()](StyleQuery.md) but lets you
declare and set multiple conditions of the `StyleQuery` at once. Each
`name` parameter should be a valid condition of `StyleQuery`, and the
assigned value should match the condition's value type, for example
[Vector2](../datatypes/Vector2.md) for `MaxSize` or [PreferredInput](../enums/PreferredInput.md) for
`PreferredInput`.

Attempts to assign invalid condition names such as `"Size"` or `"Input"`
will silently fail. Type mismatches such as [UDim2](../datatypes/UDim2.md) for `MaxSize`
or `string` for `ReducedMotionEnabled` will also fail.

To set/update just one condition of a `StyleQuery`, see
[SetCondition()](StyleQuery.md).


**Code Samples:** ["StyleQuery-SetConditions"]

**Parameters**

- conditions (`Dictionary`): Dictionary of key-value pairs defining the conditions to set.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#stylequery) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
