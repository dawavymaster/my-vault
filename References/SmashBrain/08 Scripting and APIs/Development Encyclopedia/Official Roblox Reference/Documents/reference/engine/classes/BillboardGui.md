---
title: BillboardGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BillboardGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BillboardGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container for [GuiObjects](GuiObject.md) that renders in 3D space facing
the camera.


[BillboardGui](BillboardGui.md) is a container for UI objects to appear in the 3D space
but always face the camera. The container's position is relative to the parent
[BasePart](BasePart.md) or [Attachment](Attachment.md) (or the
[Adornee](https://create.roblox.com/docs/reference/engine/classes/BillboardGui.md%29). For [BaseParts](BasePart.md), the
[Position](BasePart.md) property is used, while for
[Attachments](Attachment.md), the
[WorldPosition](Attachment.md) property is used.

[Upstream media: BillboardGui with a TextLabel describing the screen console it floats above.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/BillboardGui-Diagram.jpg)

A billboard's [Size](BillboardGui.md) property works slightly
differently than [GuiObject.Size](GuiObject.md). While the **offset** components work
the same, the **scale** components are used as stud sizes in 3D space.

When creating a size-scaled [BillboardGui](BillboardGui.md) that contains a
[TextLabel](TextLabel.md), it's useful to enable the label's
[TextScaled](TextLabel.md) property so that its text scales along
with the billboard canvas as the camera distance changes.

Note that interactive UI elements like [ImageButtons](ImageButton.md) and
[TextButtons](TextButton.md) inside a [BillboardGui](BillboardGui.md) will only receive
user input if they are parented to the [PlayerGui](PlayerGui.md), typically via
placing the [BillboardGui](BillboardGui.md) inside [StarterGui](StarterGui.md). The
[Adornee](BillboardGui.md) property can be used to target a part or
attachment in the 3D world while the [BillboardGui](BillboardGui.md) itself remains in
the [PlayerGui](PlayerGui.md).

See [In-Experience UI](../../../ui/in-experience-containers.md#billboard-ui)
for a guide on working with [BillboardGui](BillboardGui.md) containers.

##### Caching Behavior

To help improve performance, the appearance of a [BillboardGui](BillboardGui.md) is
cached until one of the following occurs, after which its appearance will be
recomputed on the next rendering frame.

- A descendant is added to or removed from the [BillboardGui](BillboardGui.md).
- A property of a descendant of the [BillboardGui](BillboardGui.md) changes.
- A property of the [BillboardGui](BillboardGui.md) itself changes.


**Inherits:** [LayerCollector](LayerCollector.md)

**Memory Category:** Instances

## Properties

### BillboardGui.Active

Controls whether the descendants will receive input events.


Controls whether the descendants will receive input events. If the
[BillboardGui](BillboardGui.md) contains a [GuiButton](GuiButton.md), that button will become
clickable only if [Active](BillboardGui.md) is set to `true` on
both the [BillboardGui](BillboardGui.md) **and** the button.

Note that interactive UI elements like [ImageButtons](ImageButton.md)
and [TextButtons](TextButton.md) inside a [BillboardGui](BillboardGui.md) will only
receive user input if they are parented to the [PlayerGui](PlayerGui.md),
typically via placing the [BillboardGui](BillboardGui.md) inside [StarterGui](StarterGui.md).
The [Adornee](BillboardGui.md) property can be used to target a
part or attachment in the 3D world while the [BillboardGui](BillboardGui.md) itself
remains in the [PlayerGui](PlayerGui.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.Adornee

Sets the target part or attachment that the [BillboardGui](BillboardGui.md) is
positioned relative to.


Sets the target [BasePart](BasePart.md) or [Attachment](Attachment.md) that the
[BillboardGui](BillboardGui.md) is positioned relative to, overriding the parent part
or attachment.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.AlwaysOnTop

Determines whether the [BillboardGui](BillboardGui.md) will always be rendered on top
of other 3D objects.


This property determines whether the [BillboardGui](BillboardGui.md) will always
render on top of other 3D objects.

When set to `false` (default), the [BillboardGui](BillboardGui.md) renders like other
3D content and is occluded by other 3D objects. When set to `true`, the
[BillboardGui](BillboardGui.md) always renders on top of 3D content and the
appearance changes significantly:

- Colors match how they appear inside a [ScreenGui](ScreenGui.md).
- Text may appear sharper on high DPI devices.
- [LightInfluence](BillboardGui.md) is treated as though
  it's `0`.
- [Brightness](BillboardGui.md) has no effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.Brightness

Determines the factor by which the [BillboardGui](BillboardGui.md) container's light
is scaled when [LightInfluence](BillboardGui.md) is `0`.


This property determines the factor by which the [BillboardGui](BillboardGui.md)
container's light is scaled when
[LightInfluence](BillboardGui.md) is `0`. By default,
this property is `1` and can be set to any number between `0` and `1000`.
By modifying this property, the apparent brightness of a
[BillboardGui](BillboardGui.md) can be better matched to its environment. For
instance, a video billboard can be brightened inside a dark room by
increasing [Brightness](BillboardGui.md) to `10`.

Note that [Brightness](BillboardGui.md) is inaccessible in
Studio and has no effect when either
[LightInfluence](BillboardGui.md) is `1` or
[AlwaysOnTop](BillboardGui.md) is `true`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.ClipsDescendants

Whether portions of [GuiObjects](GuiObject.md) that fall outside of the
[BillboardGui](BillboardGui.md) canvas borders will be drawn.


When set to `true` (default), portions of [GuiObjects](GuiObject.md)
that fall outside of the [BillboardGui](BillboardGui.md) canvas borders will not be
drawn.

Even when this property is `false`, [GuiObjects](GuiObject.md) that are
**completely** outside of the canvas will not render.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.CurrentDistance

The current distance in studs that the [BillboardGui](BillboardGui.md) is from the
player's camera.


The current distance in studs that the [BillboardGui](BillboardGui.md) is from the
player's camera. A changed event does not fire for this property unless
[DistanceStep](BillboardGui.md) is more than `0`.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### BillboardGui.DistanceLowerLimit

Determines the distance in studs at which the [BillboardGui](BillboardGui.md) will
stop scaling larger in size.


Determines the distance in studs at which the [BillboardGui](BillboardGui.md) will
stop scaling larger in size relative to the player's current camera, with
a default of `0`. If the
[CurrentDistance](BillboardGui.md) of the
[BillboardGui](BillboardGui.md) is below this value, it will not scale any larger
than it would at this distance.


**Type:** float

**Tags:** ["Deprecated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.DistanceStep

Determines the size [CurrentDistance](BillboardGui.md)
increments and decrements in studs as the player's camera moves closer and
further from the [BillboardGui](BillboardGui.md).


Determines the size [CurrentDistance](BillboardGui.md)
increments and decrements in studs as the player's camera moves closer and
further from the [BillboardGui](BillboardGui.md). The property defaults to `0`.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### BillboardGui.DistanceUpperLimit

Determines the distance in studs at which the [BillboardGui](BillboardGui.md) will
stop scaling smaller in size.


Determines the distance in studs at which the [BillboardGui](BillboardGui.md) will
stop scaling smaller in size relative to the player's current camera. If
the [CurrentDistance](BillboardGui.md) of the
[BillboardGui](BillboardGui.md) is above this value, it will not scale any smaller
than it would at this distance.

This property is ignored if the value is less than `0`. The default value
is `-1`, meaning the property is ignored by default.


**Type:** float

**Tags:** ["Deprecated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.ExtentsOffset

Determines how the [BillboardGui](BillboardGui.md) is offset from its
[Adornee](BillboardGui.md), relative to the [Camera](Camera.md)
orientation, in units half the dimensions of the model's
[Camera](Camera.md)-aligned bounding box.


This property determines how the [BillboardGui](BillboardGui.md) is offset from its
[Adornee](BillboardGui.md), relative to the [Camera](Camera.md)
orientation, in units half the dimensions of the model's
[Camera](Camera.md)-aligned bounding box.

See also [StudsOffset](BillboardGui.md) which works
similarly but uses stud units, or
[ExtentsOffsetWorldSpace](BillboardGui.md) which
works similarly except the offset orientation is relative to the global
axes.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.ExtentsOffsetWorldSpace

Determines how the [BillboardGui](BillboardGui.md) is offset from its
[Adornee](BillboardGui.md), relative to the global axes, in
units half the dimensions of the model's axis-aligned bounding box.


This property determines how the [BillboardGui](BillboardGui.md) is offset from its
[Adornee](BillboardGui.md), relative to the global axes, in
units half the dimensions of the model's axis-aligned bounding box.

See also [StudsOffset](BillboardGui.md) which works
similarly but uses stud units, or
[ExtentsOffset](BillboardGui.md) which works similarly
except the offset orientation is relative to the [Camera](Camera.md).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.LightInfluence

Controls how much the [BillboardGui](BillboardGui.md) is influenced by environmental
lighting.


Controls how much the [BillboardGui](BillboardGui.md) is influenced by environmental
lighting, in a range from `0` to `1`. Setting this to `1` means that
surrounding lighting has complete control over the appearance, while
setting it to `0` means that the lighting has no effect.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.MaxDistance

Controls how far away the [BillboardGui](BillboardGui.md) can be displayed before it
stops rendering.


This property controls how far from the camera the [BillboardGui](BillboardGui.md)
will be displayed before it stops rendering. A value of `0` or `inf`
(default) means there is no limit and it will render infinitely far away.

For [BillboardGuis](BillboardGui.md) that appear outdoors, it's
recommended that [MaxDistance](BillboardGui.md) is high
enough to ensure that the container's UI is sufficiently small on the
screen when it appears or disappears, minimizing the sudden pop‑in/out
effect.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.PlayerToHideFrom

Used by scripts to hide the [BillboardGui](BillboardGui.md) from a specific player.


Used by scripts to hide the [BillboardGui](BillboardGui.md) from a specific player.

To hide a [BillboardGui](BillboardGui.md) from more than one player, place it into
[StarterGui](StarterGui.md) and use a script to set the
[Enabled](BillboardGui.md) property according to whether the
[LocalPlayer](Players.md) should be able to see it. The
[Adornee](BillboardGui.md) property can be used to attach the
[BillboardGui](BillboardGui.md) to a [BasePart](BasePart.md) or [Attachment](Attachment.md) in the
[Workspace](Workspace.md), instead of parenting it.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.Size

Controls the size that the [BillboardGui](BillboardGui.md) will have on screen.


Controls the size that the [BillboardGui](BillboardGui.md) will have on screen.
Unlike [GuiObject.Size](GuiObject.md), the
[scale](../../../ui/position-and-size.md#size) components of this property
set the billboard's stud size in 3D space.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.SizeOffset

A 2D offset in size-relative units that acts like an anchor point.


A 2D offset in size-relative units that acts like an anchor point. This
can be used similarly to the [GuiObject.AnchorPoint](GuiObject.md) property, but
the values are different.

<table size="small">
<thead>
<th>Size Offset</th>
<th>Explanation</th>
</thead>
<tbody>
<tr>
<td><code>0, 0</code></td>
<td>The default in which UI will be anchored at its center.</td>
</tr>
<tr>
<td><code>0.5, 0.5</code></td>
<td>UI will anchor at the bottom left.</td>
</tr>
<tr>
<td><code>0.5, -0.5</code></td>
<td>UI will anchor at the top left.</td>
</tr>
<tr>
<td><code>-0.5, 0.5</code></td>
<td>UI will anchor at the top right.</td>
</tr>
<tr>
<td><code>-0.5, -0.5</code></td>
<td>UI will anchor at the bottom right.</td>
</tr>
</tbody>
</table>

See also [StudsOffset](BillboardGui.md),
[StudsOffsetWorldSpace](BillboardGui.md),
[ExtentsOffset](BillboardGui.md), and
[ExtentsOffsetWorldSpace](BillboardGui.md) which
are offset properties that work in 3D space instead.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.StudsOffset

Determines how the [BillboardGui](BillboardGui.md) is offset from its
[Adornee](BillboardGui.md) in studs, relative to the
[Camera](Camera.md) orientation.


This property determines how the [BillboardGui](BillboardGui.md) is offset from its
[Adornee](BillboardGui.md) in studs, relative to the
[Camera](Camera.md) orientation.

See also [StudsOffsetWorldSpace](BillboardGui.md)
which works similarly except the offset orientation is relative to the
global axes.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### BillboardGui.StudsOffsetWorldSpace

Determines how the [BillboardGui](BillboardGui.md) is offset from its
[Adornee](BillboardGui.md) in studs, relative to the global
axes.


This property determines how the [BillboardGui](BillboardGui.md) is offset from its
[Adornee](BillboardGui.md) in studs, relative to the global
axes.

See also [StudsOffset](BillboardGui.md) which works
similarly except the offset orientation is relative to the [Camera](Camera.md).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#billboardgui) — 18 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
