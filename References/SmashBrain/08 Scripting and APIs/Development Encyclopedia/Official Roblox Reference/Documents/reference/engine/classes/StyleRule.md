---
title: StyleRule — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StyleRule.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleRule.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StyleRule

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleRule.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Defines style properties which override properties on the instances affected
by the [Selector](StyleRule.md) property.


Defines style properties which override properties on the instances affected
by the [Selector](StyleRule.md) property.


**Inherits:** [StyleBase](StyleBase.md)

**Memory Category:** Gui

## Properties

### StyleRule.Priority

A number that determines how properties of the `StyleRule` apply relative
to the same properties in other `StyleRules`. Higher priority values take
precedence over lower.


A number that determines how properties of the `StyleRule` apply relative
to the same properties in other [StyleRules](StyleRule.md). Higher
priority values take precedence over lower. For example, if a `StyleRule`
with a priority of `10` has an `AnchorPoint` property of 
`1, 0`
, it will take precedence over lower-priority
[StyleRules](StyleRule.md) with `AnchorPoint` properties.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### StyleRule.Selector

A string specifying which instances the `StyleRule` should affect.


A string specifying which instances the `StyleRule` should affect. This
can be a mix of selectors and combinators to match characteristics such as
the class name, instance name, and hierarchy relationships.

For example, `".Container > ImageLabel.BlueOnHover:Hover"` effectively
means the style rule overrides every [ImageLabel](ImageLabel.md) that's a child of
an instance tagged with `Container` (`.Container > ImageLabel`) **and** is
tagged with `BlueOnHover` (`.BlueOnHover`) **and** is in the
[GuiState.Hover](../enums/GuiState.md) state (`:Hover`).

#### Selectors

<table>
<thead>
  <tr>
    <th>Selector</th>
    <th>Description</th>
    <th>Examples</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>[class]</code></td>
    <td>Matches instances of a <code>Class.GuiObject</code> or <code>Class.UIComponent</code> class.</td>
    <td><code>"Frame"</code>
<code>"ImageButton"</code>
<code>"UICorner"</code></td>
  </tr>
  <tr>
    <td><code>.[tag]</code></td>
    <td>Matches instances <a href="../../../studio/properties.md#instance-tags">tagged</a> with a <code>Class.CollectionService</code> tag.</td>
    <td><code>".Container"</code>
<code>".BlueOnHover"</code></td>
  </tr>
  <tr>
    <td><code>#[name]</code></td>
    <td>Matches instances of a specific <code>Class.Instance.Name</code>.</td>
    <td><code>"#ModalFrame"</code>
<code>"#CloseButton"</code></td>
  </tr>
  <tr>
    <td><code>:[state]</code></td>
    <td>Matches instances currently in a <code>Enum.GuiState</code>.</td>
    <td><code>":Hover"</code></td>
  </tr>
  <tr>
    <td><code>@[StyleQuery name]</code></td>
    <td>Matches instances with child <code>Class.StyleQuery</code> that has <code>Class.StyleQuery.IsActive|IsActive</code> set to <code>true</code>.


    There are also built-in selectors for <code>"@ReducedMotionEnabledFalse"</code>, <code>"@ReducedMotionEnabledTrue"</code>, <code>"@PreferredInputGamepad"</code>, <code>"@PreferredInputKeyboardAndMouse"</code>, <code>"@PreferredInputTouch"</code>, <code>"@PreferredTextSizeMedium"</code>, <code>"@PreferredTextSizeLarge"</code>, <code>"@PreferredTextSizeLarger"</code>, <code>"@PreferredTextSizeLargest"</code>, <code>"@ViewportDisplaySizeSmall"</code>, <code>"@ViewportDisplaySizeMedium"</code>, and <code>"@ViewportDisplaySizeLarge"</code> that can match an instance without a <code>Class.StyleQuery</code> instance.</td>
    <td><code>"@StyleQuerySmall"</code></td>
  </tr>
</tbody>
</table>

#### Combinators

<table>
<thead>
  <tr>
    <th>Combinator</th>
    <th>Description</th>
    <th>Examples</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>&gt;</code></td>
    <td>Matches instances that are <b>direct children</b> of the previous filter matches.</td>
    <td width="40%"><code>"Frame &gt; .Inventory"</code></td>
  </tr>
  <tr>
    <td><code>&gt;&gt;</code></td>
    <td>Matches instances that are <b>descendants</b> of the previous filter matches.</td>
    <td><code>"ImageButton &gt;&gt; .BlueOnHover"</code></td>
  </tr>
  <tr>
    <td><code>,</code></td>
    <td>Specifies a list of multiple independent selectors for the style rule.</td>
    <td><code>"Frame.TagA, TextLabel.TagA"</code></td>
  </tr>
  <tr>
    <td><code>::</code></td>
    <td>Creates a phantom <code>Class.UIComponent</code> instance under the previous filter matches and applies the style rule's properties to it.


    Multiple instances can be created for <code>Class.StyleQuery</code> and <code>Class.UIStroke</code> by aliasing the instance with a name selector.
    Some nested instances are supported, including <code>Class.UIGradient</code> under <code>Class.UIStroke</code> or <code>Class.UIConstraint</code> under a <code>Class.UIGridLayout</code>.</td>
    <td><code>"Frame::UICorner" "::UIStroke #Outer"</code></td>
  </tr>
</tbody>
</table>


**Code Samples:** ["UI-Styling-Class", "UI-Styling-Tag", "UI-Styling-Modifier", "UI-Styling-StyleQuery"]

**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### StyleRule.SelectorError

A read-only string that displays errors from the
[Selector](StyleRule.md) property.


A read-only string that displays errors from the
[Selector](StyleRule.md) property such as syntax errors,
unsupported class types, etc.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

## Methods

### StyleRule:GetDefaultPropertyTransition

Returns the default transition applied to all properties of the
`StyleRule` that don't have an explicit transition set.


Returns the default transition applied to all properties of the
`StyleRule` that don't have an explicit transition set. This is equivalent
to calling
[GetPropertyTransitions()](StyleRule.md) and
reading the value at key `"*"`.


**Returns**

- result (`Variant`): The default transition as a [TweenInfo](../datatypes/TweenInfo.md) or string token, or
`nil` if no default transition is set.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleRule:GetProperties

Returns a dictionary of key-value pairs describing the properties of the
`StyleRule`.


Returns a dictionary of key-value pairs describing the properties of the
`StyleRule`, for example:


**Code Samples:** ["StyleRule-GetProperties"]

**Returns**

- result (`Dictionary`): Dictionary of key-value pairs describing the properties of the
`StyleRule`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleRule:GetProperty

Returns the value of a specific property in the `StyleRule`.


Returns the value of a specific property in the `StyleRule`.


**Code Samples:** ["StyleRule-GetProperty"]

**Parameters**

- name (`string`): String name of the property, for example `"AnchorPoint"` or
`"BackgroundColor3"`.


**Returns**

- result (`Variant`): Value of the property.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleRule:GetPropertyTransitions

Returns a dictionary of all property transitions set on the `StyleRule`.


Returns a dictionary of all property transitions set on the `StyleRule`.
Each key is a property name (string) and each value is a
[TweenInfo](../datatypes/TweenInfo.md) or a string token that defines the transition's
timing for that property.


**Code Samples:** ["StyleRule-GetPropertyTransitions"]

**Returns**

- result (`Dictionary`): Dictionary of key-value pairs mapping property names to their
transition parameters.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleRule:SetDefaultPropertyTransition

Sets or clears a default transition that applies to all properties of the
`StyleRule` that don't have an explicit transition set.


Sets or clears a default transition that applies to all properties of the
`StyleRule` that don't have an explicit transition set. This is equivalent
to calling
[SetPropertyTransition()](StyleRule.md) with
`"*"` as the property name.

The `transitionParams` parameter accepts a [TweenInfo](../datatypes/TweenInfo.md) that
configures the transition's timing. The following [TweenInfo](../datatypes/TweenInfo.md)
properties are used:

- [Time](../datatypes/TweenInfo.md) &mdash; Duration of the transition in
  seconds.
- [EasingStyle](../datatypes/TweenInfo.md) &mdash; The easing function
  used for interpolation.
- [EasingDirection](../datatypes/TweenInfo.md) &mdash; The
  direction of the easing function.
- [DelayTime](../datatypes/TweenInfo.md) &mdash; Delay in seconds before
  the transition starts.

Note that the [RepeatCount](../datatypes/TweenInfo.md) and
[Reverses](../datatypes/TweenInfo.md) fields of [TweenInfo](../datatypes/TweenInfo.md) are
ignored, as style transitions cannot repeat or reverse automatically.

A per-property transition set via
[SetPropertyTransition()](StyleRule.md) takes
precedence over the default transition for that property.


**Parameters**

- transitionParams (`Variant`): Either a [TweenInfo](../datatypes/TweenInfo.md), a token string defining the default
transition timing, or `nil` to remove the default transition.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleRule:SetProperties

Lets you declare and set multiple properties of the `StyleRule` at once.


Similar to [SetProperty()](StyleRule.md) but lets you
declare and set multiple properties of the `StyleRule` at once. Each
assignment should be a valid property of the affected [GuiObject](GuiObject.md) or
[UIComponent](UIComponent.md) ([UICorner](UICorner.md), [UIGradient](UIGradient.md), etc.), and each
assigned value should match its property's value type, for example
[Vector2](../datatypes/Vector2.md) for [AnchorPoint](GuiObject.md) or
[Color3](../datatypes/Color3.md) for [BackgroundColor3](GuiObject.md).

Attempts to assign invalid property names such as `"AnchorPt"` or
`"BkColor"` will silently fail. Type mismatches such as [CFrame](../datatypes/CFrame.md)
for [AnchorPoint](GuiObject.md) or [UDim2](../datatypes/UDim2.md) for
[BackgroundColor3](GuiObject.md) will also fail and an
error will appear in the [Output](../../../studio/output.md) window.

To set/update just one property of a `StyleRule`, see
[SetProperty()](StyleRule.md).

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local coreSheet = ReplicatedStorage:FindFirstChild("CoreSheet")

-- Get reference to style rule
local frameRule = coreSheet.Frame

-- Set rule properties
frameRule:SetProperties({
	["AnchorPoint"] = Vector2.new(0.5, 0),
	["BackgroundColor3"] = Color3.new(1, 0, 0.25)
})
```

Note that you can assign **tokens** as property values through the `$`
prefix:

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local coreSheet = ReplicatedStorage:FindFirstChild("CoreSheet")
local tokensSheet = ReplicatedStorage:FindFirstChild("Tokens")

-- Set tokens (attributes) on tokens sheet
tokensSheet:SetAttribute("TopCenterAnchor", Vector2.new(0.5, 0))
tokensSheet:SetAttribute("MainBackgroundColor", Color3.new(0.2, 0.2, 0.3))

-- Get reference to style rule
local frameRule = coreSheet.Frame

-- Set rule properties
frameRule:SetProperties({
	["AnchorPoint"] = "$TopCenterAnchor",
	["BackgroundColor3"] = "$MainBackgroundColor"
})
```


**Parameters**

- styleProperties (`Dictionary`): Dictionary of key-value pairs defining the properties to set.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleRule:SetProperty

Sets or updates a single property of the `StyleRule`.


Sets a new property (or modifies an existing property) for the
`StyleRule`. The `name` parameter should be a valid property of the
affected [GuiObject](GuiObject.md) or [UIComponent](UIComponent.md) ([UICorner](UICorner.md),
[UIGradient](UIGradient.md), etc.), and the assigned value should match the
property's value type, for example [Vector2](../datatypes/Vector2.md) for
[AnchorPoint](GuiObject.md) or [Color3](../datatypes/Color3.md) for
[BackgroundColor3](GuiObject.md).

Attempts to assign invalid property names such as `"AnchorPt"` or
`"BkColor"` will silently fail. Type mismatches such as [CFrame](../datatypes/CFrame.md)
for [AnchorPoint](GuiObject.md) or [UDim2](../datatypes/UDim2.md) for
[BackgroundColor3](GuiObject.md) will also fail and an
error will appear in the [Output](../../../studio/output.md) window.

To set multiple properties for a `StyleRule` at once, see
[SetProperties()](StyleRule.md).

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local coreSheet = ReplicatedStorage:FindFirstChild("CoreSheet")

-- Get reference to style rule
local frameRule = coreSheet.Frame

-- Set rule property
frameRule:SetProperty("BackgroundColor3", Color3.new(1, 0, 0.25))
```

Note that you can assign **tokens** as property values through the `$`
prefix:

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local coreSheet = ReplicatedStorage:FindFirstChild("CoreSheet")
local tokensSheet = ReplicatedStorage:FindFirstChild("Tokens")

-- Set new token (attribute) on tokens sheet
tokensSheet:SetAttribute("MainBackgroundColor", Color3.new(0.2, 0.2, 0.3))

-- Get reference to style rule
local frameRule = coreSheet.Frame
-- Set rule property to use the token as its value
frameRule:SetProperty("BackgroundColor3, "$MainBackgroundColor")
```


**Parameters**

- name (`string`): Property name to set, for example `"BackgroundColor3"`.


- value (`Variant`): Property value to set, for example [Color3.new(1, 0, 0.25)](../datatypes/Color3.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleRule:SetPropertyTransition

Sets or clears the transition for a single property on the `StyleRule`.


Sets or clears the transition for a single property on the `StyleRule`.
When a transition is set for a property, any change to that property's
styled value will be animated over time instead of applied immediately.

The `transitionParams` parameter accepts a [TweenInfo](../datatypes/TweenInfo.md) that
configures the transition's timing. The following [TweenInfo](../datatypes/TweenInfo.md)
properties are used:

- [Time](../datatypes/TweenInfo.md) &mdash; Duration of the transition in
  seconds.
- [EasingStyle](../datatypes/TweenInfo.md) &mdash; The easing function
  used for interpolation.
- [EasingDirection](../datatypes/TweenInfo.md) &mdash; The
  direction of the easing function.
- [DelayTime](../datatypes/TweenInfo.md) &mdash; Delay in seconds before
  the transition starts.

Note that the [RepeatCount](../datatypes/TweenInfo.md) and
[Reverses](../datatypes/TweenInfo.md) fields of [TweenInfo](../datatypes/TweenInfo.md) are
ignored, as style transitions cannot repeat or reverse automatically.

To set transitions for multiple properties at once, see
[SetPropertyTransitions()](StyleRule.md).


**Code Samples:** ["StyleRule-SetPropertyTransition", "StyleRule-SetPropertyTransition-Tokens"]

**Parameters**

- property (`string`): String name of the property to set a transition for, for example
`"BackgroundColor3"` or `"Size"`.


- transitionParams (`Variant`): A [TweenInfo](../datatypes/TweenInfo.md) or token string defining the transition timing,
or `nil` to remove the transition for this property.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleRule:SetPropertyTransitions

Lets you declare and set transitions for multiple properties of the
`StyleRule` at once.


Similar to
[SetPropertyTransition()](StyleRule.md) but lets
you declare and set transitions for multiple properties of the `StyleRule`
at once.

Calling this method **replaces** all existing transitions on the
`StyleRule` with the provided set. Each key should be a property name
(string) and each value should be a [TweenInfo](../datatypes/TweenInfo.md) or string token
defining the transition timing for that property. Passing `nil` as a value
for a key excludes that property from the resulting transitions.

The following [TweenInfo](../datatypes/TweenInfo.md) properties are used:

- [Time](../datatypes/TweenInfo.md) &mdash; Duration of the transition in
  seconds.
- [EasingStyle](../datatypes/TweenInfo.md) &mdash; The easing function
  used for interpolation.
- [EasingDirection](../datatypes/TweenInfo.md) &mdash; The
  direction of the easing function.
- [DelayTime](../datatypes/TweenInfo.md) &mdash; Delay in seconds before
  the transition starts.

Note that the [RepeatCount](../datatypes/TweenInfo.md) and
[Reverses](../datatypes/TweenInfo.md) fields of [TweenInfo](../datatypes/TweenInfo.md) are
ignored, as style transitions cannot repeat or reverse automatically.

To set/update just one property transition on a `StyleRule`, see
[SetPropertyTransition()](StyleRule.md).


**Code Samples:** ["StyleRule-SetPropertyTransitions", "StyleRule-SetPropertyTransitions-Tokens"]

**Parameters**

- properties (`Dictionary`): Dictionary of property names to transition parameters.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#stylerule) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
