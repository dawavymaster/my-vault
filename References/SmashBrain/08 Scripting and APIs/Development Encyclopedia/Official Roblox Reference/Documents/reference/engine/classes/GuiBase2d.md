---
title: GuiBase2d — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GuiBase2d.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase2d.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GuiBase2d

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase2d.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class inherited by 2D [GuiObjects](GuiObject.md).


[GuiBase2d](GuiBase2d.md) is an abstract class inherited by 2D
[GuiObjects](GuiObject.md).


**Inherits:** [GuiBase](GuiBase.md)

**Descendants:** [GuiObject](GuiObject.md), [LayerCollector](LayerCollector.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### GuiBase2d.AbsolutePosition

Describes the actual screen position of a [GuiBase2d](GuiBase2d.md) element, in
pixels.


[AbsolutePosition](GuiBase2d.md) is a read-only
property that provides the screen position of a [GuiBase2d](GuiBase2d.md) element
in pixels. This represents the actual pixel position at which an element
renders as a result of its ancestors' sizes and positions. Note that
[AbsolutePosition](GuiBase2d.md) always represents the
top-left corner of the [GuiBase2d](GuiBase2d.md) element.

If the [GuiBase2d](GuiBase2d.md) is in a [ScreenGui](ScreenGui.md), the
[AbsolutePosition](GuiBase2d.md) property uses the
[CoreUISafeInsets](../enums/ScreenInsets.md) viewport coordinate system. The
origin of this coordinate system is located at the bottom-left corner of
the Roblox top bar. Note that this is the same coordinate system used by
the [InputObject.Position](InputObject.md) property.

[Upstream media: Diagram showing the origin of the AbsolutePosition coordinate system.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/GuiBase2d/AbsolutePositionCoordinateSystem.png)

See also [AbsoluteRotation](GuiBase2d.md) and
[AbsoluteSize](GuiBase2d.md).


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### GuiBase2d.AbsoluteRotation

Describes the actual screen rotation of a [GuiBase2d](GuiBase2d.md) element, in
degrees.


[AbsoluteRotation](GuiBase2d.md) is a read-only
property that describes the actual screen rotation of a [GuiBase2d](GuiBase2d.md)
element, in degrees. It does **not** perform bounds checking, so its value
may not be in the range `0` to `360`.

See also [AbsolutePosition](GuiBase2d.md) and
[AbsoluteSize](GuiBase2d.md).


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### GuiBase2d.AbsoluteSize

Describes the actual screen size of a [GuiBase2d](GuiBase2d.md) element, in
pixels.


[AbsoluteSize](GuiBase2d.md) is a read-only property that
describes the actual screen size of a [GuiBase2d](GuiBase2d.md) element, in
pixels.

See also [AbsolutePosition](GuiBase2d.md) and
[AbsoluteRotation](GuiBase2d.md).


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### GuiBase2d.AutoLocalize

When set to `true`, localization will be applied to this [GuiBase2d](GuiBase2d.md)
and its descendants.


When set to `true`, localization will be applied to this [GuiBase2d](GuiBase2d.md)
and its descendants. The entries used for localization are the same set of
entries returned by [LocalizationService:GetTableEntries()](LocalizationService.md). Entries
with [AutoLocalize](GuiBase2d.md) enabled are automatically
re-translated after the cloud table loads if necessary.

See also [RootLocalizationTable](GuiBase2d.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Localization

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiBase2d.Localize

Automatically set to true when a localization table's
[LocalizationTable.Root](LocalizationTable.md) targets this object, or an ancestor of this
object.


This property is automatically set to true when a localization table's
[LocalizationTable.Root](LocalizationTable.md) targets this object, or an ancestor of this
object. [LocalizationTables](LocalizationTable.md) with their
[LocalizationTable.Root](LocalizationTable.md) property pointed at an instance will
localize all [TextLabel.TextButton](TextLabel.md) that are descendants of the root
instance.


**Type:** boolean

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This item is deprecated. Do not use it for new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Localization

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### GuiBase2d.RootLocalizationTable

A reference to a [LocalizationTable](LocalizationTable.md) to be used to apply automated
localization to this [GuiBase2d](GuiBase2d.md) and its descendants.


A reference to a [LocalizationTable](LocalizationTable.md) to be used to apply automated
localization to this [GuiBase2d](GuiBase2d.md) and its descendants.
[AutoLocalize](GuiBase2d.md) must be set to `true` on the
[GuiBase2d](GuiBase2d.md) and its ancestors for automated localization to be
applied.

You can set this to reference a [LocalizationTable](LocalizationTable.md) anywhere in the
[DataModel](DataModel.md). The [GuiBase2d](GuiBase2d.md) object and all of its children
will try to use that specific [LocalizationTable](LocalizationTable.md) and its ancestors
for automatic text replacement before using the tables under
[LocalizationService](LocalizationService.md) in an undefined order and the cloud table.

If there is no translation available in the referenced table, it will look
for a translation in the parent of that table, if it is also a
[LocalizationTable](LocalizationTable.md), and so on.

See also [LocalizationService:GetTableEntries()](LocalizationService.md) which explains how
the [RootLocalizationTable](GuiBase2d.md) is used
for automated localization.


**Type:** LocalizationTable

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Localization

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiBase2d.SelectionBehaviorDown

Customizes gamepad selection behavior in the down direction.


[SelectionBehaviorDown](GuiBase2d.md) customizes
how gamepad selection moves in the down direction out of a selection
group. It only has an effect when
[SelectionGroup](GuiBase2d.md) is `true`;
`SelectionGroup` is `false` by default, and while it remains `false` this
property has no effect.

Its default value is [SelectionBehavior.Escape](../enums/SelectionBehavior.md), which prioritizes
buttons within the selection group but allows the selection to move to a
[GuiObject](GuiObject.md) outside the group in the down direction if no suitable
button is found inside. Setting it to [SelectionBehavior.Stop](../enums/SelectionBehavior.md)
instead constrains the selection to the group, preventing it from moving
downward out of the group.

See also [SelectionGroup](GuiBase2d.md).


**Type:** SelectionBehavior

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiBase2d.SelectionBehaviorLeft

Customizes gamepad selection behavior in the left direction.


[SelectionBehaviorLeft](GuiBase2d.md) customizes
how gamepad selection moves in the left direction out of a selection
group. It only has an effect when
[SelectionGroup](GuiBase2d.md) is `true`;
`SelectionGroup` is `false` by default, and while it remains `false` this
property has no effect.

Its default value is [SelectionBehavior.Escape](../enums/SelectionBehavior.md), which prioritizes
buttons within the selection group but allows the selection to move to a
[GuiObject](GuiObject.md) outside the group in the left direction if no suitable
button is found inside. Setting it to [SelectionBehavior.Stop](../enums/SelectionBehavior.md)
instead constrains the selection to the group, preventing it from moving
leftward out of the group.

See also [SelectionGroup](GuiBase2d.md).


**Type:** SelectionBehavior

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiBase2d.SelectionBehaviorRight

Customizes gamepad selection behavior in the right direction.


[SelectionBehaviorRight](GuiBase2d.md) customizes
how gamepad selection moves in the right direction out of a selection
group. It only has an effect when
[SelectionGroup](GuiBase2d.md) is `true`;
`SelectionGroup` is `false` by default, and while it remains `false` this
property has no effect.

Its default value is [SelectionBehavior.Escape](../enums/SelectionBehavior.md), which prioritizes
buttons within the selection group but allows the selection to move to a
[GuiObject](GuiObject.md) outside the group in the right direction if no suitable
button is found inside. Setting it to [SelectionBehavior.Stop](../enums/SelectionBehavior.md)
instead constrains the selection to the group, preventing it from moving
rightward out of the group.

See also [SelectionGroup](GuiBase2d.md).


**Type:** SelectionBehavior

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiBase2d.SelectionBehaviorUp

Customizes gamepad selection behavior in the up direction.


[SelectionBehaviorUp](GuiBase2d.md) customizes how
gamepad selection moves in the up direction out of a selection group. It
only has an effect when [SelectionGroup](GuiBase2d.md) is
`true`; `SelectionGroup` is `false` by default, and while it remains
`false` this property has no effect.

Its default value is [SelectionBehavior.Escape](../enums/SelectionBehavior.md), which prioritizes
buttons within the selection group but allows the selection to move to a
[GuiObject](GuiObject.md) outside the group in the up direction if no suitable
button is found inside. Setting it to [SelectionBehavior.Stop](../enums/SelectionBehavior.md)
instead constrains the selection to the group, preventing it from moving
upward out of the group.

See also [SelectionGroup](GuiBase2d.md).


**Type:** SelectionBehavior

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiBase2d.SelectionGroup

Allows customization of gamepad selection movement.


Allows for customization of how gamepad selection can move between
buttons, which are descendants of the selection group, leave the group,
and select other buttons.

Setting [SelectionGroup](GuiBase2d.md) to `true` exposes
the [SelectionBehaviorUp](GuiBase2d.md),
[SelectionBehaviorDown](GuiBase2d.md),
[SelectionBehaviorLeft](GuiBase2d.md), and
[SelectionBehaviorRight](GuiBase2d.md)
properties. For these selection behaviors, a setting of
[SelectionBehavior.Escape](../enums/SelectionBehavior.md) (default) means the gamepad selection
tries to first find a selection within the selection group and only moves
outside if it does not find a suitable button. Alternatively, a setting of
[SelectionBehavior.Stop](../enums/SelectionBehavior.md) means gamepad selection only looks within
the selection group and does not move outside of the group from the
selection behavior direction.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Events

### GuiBase2d.SelectionChanged

Fires when the gamepad selection moves to, leaves, or changes within the
connected [GuiBase2d](GuiBase2d.md) or any descendant
[GuiObjects](GuiObject.md).


This event fires when the gamepad selection moves to, leaves, or changes
within the connected [GuiBase2d](GuiBase2d.md) or any descendant
[GuiObjects](GuiObject.md). When the selection highlight moves to a
[GuiObject](GuiObject.md), the event bubbles from that [GuiObject](GuiObject.md) to all of
its ancestors, informing them that the selection has
changed/entered/exited to a [GuiObject](GuiObject.md) in their descendant tree.


**Parameters**

- amISelected (`boolean`): True if the new selection matches the attached GuiBase2d.


- previousSelection (`GuiObject`): The [GuiObject](GuiObject.md) that was previously selected before the
selection changed, or nil if nothing was selected.


- newSelection (`GuiObject`): The [GuiObject](GuiObject.md) that is now selected after the selection
changed, or nil if nothing is selected.


**Security:** None

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#guibase2d) — 12 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
