---
title: SurfaceGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SurfaceGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SurfaceGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Container for GuiObjects that are rendered on the surface of a part.


[SurfaceGui](SurfaceGui.md) allows for the rendering of UI objects onto a part's
surface in the 3D world while also allowing for basic user interaction to
occur. Similar to [Decals](Decal.md) and [Textures](Texture.md), UI
objects such as [TextLabels](TextLabel.md) and
[ImageLabels](ImageLabel.md) parented to a [SurfaceGui](SurfaceGui.md) face the same
direction as the surface they're on, editable through the
[Face](SurfaceGui.md) property.

[Upstream media: SurfaceGui on a 3D part in the place with an ImageLabel child to depict a screen console.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/in-experience/SurfaceGui-Diagram.jpg)

Note that interactive UI elements like [ImageButtons](ImageButton.md) and
[TextButtons](TextButton.md) inside a [SurfaceGui](SurfaceGui.md) will only receive
user input if they are parented to the [PlayerGui](PlayerGui.md), typically via
placing the [SurfaceGui](SurfaceGui.md) inside [StarterGui](StarterGui.md) (the
[Adornee](SurfaceGui.md) property can be used to target a part in
the 3D world while the [SurfaceGui](SurfaceGui.md) itself remains in the
[PlayerGui](https://create.roblox.com/docs/reference/engine/classes/PlayerGui.md%29). Additionally, the part's
[CanQuery](BasePart.md) property must be `true` for the interactive
UI element to receive input.

See [In-Experience UI](../../../ui/in-experience-containers.md#surface-ui) for
a guide on working with [SurfaceGui](SurfaceGui.md) containers.

##### Caching Behavior

To help improve performance, the appearance of a [SurfaceGui](SurfaceGui.md) is cached
until one of the following occurs, after which its appearance will be
recomputed on the next rendering frame.

- A descendant is added to or removed from the [SurfaceGui](SurfaceGui.md).
- A property of a descendant of the [SurfaceGui](SurfaceGui.md) changes.
- A property of the [SurfaceGui](SurfaceGui.md) itself changes.


**Inherits:** [SurfaceGuiBase](SurfaceGuiBase.md)

**Memory Category:** Instances

## Properties

### SurfaceGui.AlwaysOnTop

Determines whether the [SurfaceGui](SurfaceGui.md) will always be rendered on top
of other 3D objects.


This property determines whether the [SurfaceGui](SurfaceGui.md) will always render
on top of other 3D objects.

When set to `false` (default), the [SurfaceGui](SurfaceGui.md) renders like other
3D content and is occluded by other 3D objects. When set to `true`, the
[SurfaceGui](SurfaceGui.md) always renders on top of 3D content and the appearance
changes significantly:

- Colors match how they appear inside a [ScreenGui](ScreenGui.md).
- Text may appear sharper on high DPI devices.
- [LightInfluence](SurfaceGui.md) is treated as though
  it's `0`.
- [Brightness](SurfaceGui.md) has no effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGui.Brightness

Determines the factor by which the [SurfaceGui](SurfaceGui.md) container's light is
scaled when [LightInfluence](SurfaceGui.md) is `0`.


This property determines the factor by which the [SurfaceGui](SurfaceGui.md)
container's light is scaled when
[LightInfluence](SurfaceGui.md) is `0`. By default, this
property is `1` and can be set to any number between `0` and `1000`. By
modifying this property, the apparent brightness of a [SurfaceGui](SurfaceGui.md)
can be better matched to its environment. For instance, a video billboard
can be brightened inside a dark room by increasing
[Brightness](SurfaceGui.md) to `10`.

Note that [Brightness](SurfaceGui.md) is inaccessible in
Studio and has no effect when either
[LightInfluence](SurfaceGui.md) is `1` or
[AlwaysOnTop](SurfaceGui.md) is `true`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGui.CanvasSize

The size of a "virtual screen" in "virtual pixels" which makes
[SurfaceGuis](SurfaceGui.md) pixel-to-pixel compatible with
[ScreenGuis](ScreenGui.md).


The size of a "virtual screen" in "virtual pixels" which makes
[SurfaceGuis](SurfaceGui.md) pixel-to-pixel compatible with
[ScreenGuis](ScreenGui.md).


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Sizing

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGui.ClipsDescendants

Whether portions of [GuiObjects](GuiObject.md) that fall outside of the
[SurfaceGui](SurfaceGui.md) canvas borders will be drawn.


When set to `true` (default), portions of [GuiObjects](GuiObject.md)
that fall outside of the [SurfaceGui](SurfaceGui.md) canvas borders will not be
drawn.

Even when this property is `false`, [GuiObjects](GuiObject.md) that are
**completely** outside of the canvas will not render.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGui.LightInfluence

Controls how much the [SurfaceGui](SurfaceGui.md) is influenced by environmental
lighting.


Controls how much the [SurfaceGui](SurfaceGui.md) is influenced by environmental
lighting, in a range from `0` to `1`. Setting this to `1` means that
surrounding lighting has complete control over the appearance, while
setting it to `0` means that the lighting has no effect.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGui.MaxDistance

Controls how far away the [SurfaceGui](SurfaceGui.md) can be displayed before it
stops rendering.


This property controls how far from the camera the [SurfaceGui](SurfaceGui.md) will
be displayed before it stops rendering. A value of `0` means there is no
limit and it will render infinitely far away. The default value of `1000`
works fine for most cases.

For [SurfaceGuis](SurfaceGui.md) that appear outdoors, it's recommended
that [MaxDistance](SurfaceGui.md) is high enough to ensure
that the container's UI is sufficiently small on the screen when it
appears or disappears, minimizing the sudden pop‑in/out effect.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGui.PixelsPerStud

Determines the density of pixels used for each world-space stud to render
the contents of the [SurfaceGui](SurfaceGui.md).


This property determines the density of pixels used for each world-space
stud to render the contents of the [SurfaceGui](SurfaceGui.md). Higher values will
cause the various [GuiObjects](GuiObject.md) within to appear smaller if
they are kept the same size. Conversely, lower values will cause objects
to appear larger. However, if the [GuiObjects](GuiObject.md) are scaled
proportionally through use of [UIScale](UIScale.md), [GuiObject.Size](GuiObject.md),
[TextLabel.TextSize](TextLabel.md), or similar, this property allows for higher
definition to be used.

It's important to select a value based on how far away you expect a player
to view the [SurfaceGui](SurfaceGui.md). Also be mindful that a large pixel density
could negatively affect performance if the face of the adorned part is
large enough.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Sizing

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGui.SizingMode

Determines whether the [SurfaceGui](SurfaceGui.md) will render at a fixed size or
scale with its size in studs.


When set to [SurfaceGuiSizingMode.PixelsPerStud](../enums/SurfaceGuiSizingMode.md) (default), the
[SurfaceGui](SurfaceGui.md) renders with a variable size based on
[PixelsPerStud](SurfaceGui.md) and the surface's size in
studs.

When set to [SurfaceGuiSizingMode.FixedSize](../enums/SurfaceGuiSizingMode.md), the [SurfaceGui](SurfaceGui.md)
renders with a fixed size set through
[CanvasSize](SurfaceGui.md).


**Type:** SurfaceGuiSizingMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Sizing

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGui.ToolPunchThroughDistance

Sets the distance in which left clicking starts acting on the
[SurfaceGui](SurfaceGui.md) instead of for the held [Tool](Tool.md).


Sets the distance in which left clicking starts acting on the
[SurfaceGui](SurfaceGui.md) instead of for the held [Tool](Tool.md). If a character is
within this distance of the [SurfaceGui](SurfaceGui.md), the [Tool](Tool.md) will not
activate on click.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGui.ZOffset

Layers this [SurfaceGui](SurfaceGui.md) in relation to other
[SurfaceGuis](SurfaceGui.md) on the same face.


Layers this [SurfaceGui](SurfaceGui.md) in relation to others on the same face
(changing this does not visually "lift" or "sink" a [SurfaceGui](SurfaceGui.md)
from the surface).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#surfacegui) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
