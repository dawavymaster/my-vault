---
title: "Godot 4.7 - AnimatedTexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animatedtexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animatedtexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_animatedtexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimatedTexture


**Deprecated:** This class does not work properly in current versions and may be removed in the future. There is currently no equivalent workaround.

**Inherits:** [Texture2D](class_texture2d.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Proxy texture for simple frame-based animations.



## Description


**AnimatedTexture** is a resource format for frame-based animations, where multiple textures can be chained automatically with a predefined delay for each frame. Unlike [AnimationPlayer](class_animationplayer.md) or [AnimatedSprite2D](class_animatedsprite2d.md), it isn't a [Node](class_node.md), but has the advantage of being usable anywhere a [Texture2D](class_texture2d.md) resource can be used, e.g. in a [TileSet](class_tileset.md).

The playback of the animation is controlled by the `speed_scale` property, as well as each frame's duration (see `set_frame_duration()`). The animation loops, i.e. it will restart at frame 0 automatically after playing the last frame.

**AnimatedTexture** currently requires all frame textures to have the same size, otherwise the bigger ones will be cropped to match the smallest one.

**Note:** AnimatedTexture doesn't support using [AtlasTexture](class_atlastexture.md)\ s. Each frame needs to be a separate [Texture2D](class_texture2d.md).

**Warning:** The current implementation is not efficient for the modern renderers.



## Properties




```text
+---------------------------+--------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`int<class_int>`     | :ref:`current_frame<class_AnimatedTexture_property_current_frame>` |                                                                                        |
+---------------------------+--------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`int<class_int>`     | :ref:`frames<class_AnimatedTexture_property_frames>`               | ``1``                                                                                  |
+---------------------------+--------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`one_shot<class_AnimatedTexture_property_one_shot>`           | ``false``                                                                              |
+---------------------------+--------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`pause<class_AnimatedTexture_property_pause>`                 | ``false``                                                                              |
+---------------------------+--------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | resource_local_to_scene                                            | ``false`` (overrides :ref:`Resource<class_Resource_property_resource_local_to_scene>`) |
+---------------------------+--------------------------------------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`speed_scale<class_AnimatedTexture_property_speed_scale>`     | ``1.0``                                                                                |
+---------------------------+--------------------------------------------------------------------+----------------------------------------------------------------------------------------+
```




## Methods




```text
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`         | :ref:`get_frame_duration<class_AnimatedTexture_method_get_frame_duration>`\ (\ frame\: :ref:`int<class_int>`\ ) |const|                                    |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`get_frame_texture<class_AnimatedTexture_method_get_frame_texture>`\ (\ frame\: :ref:`int<class_int>`\ ) |const|                                      |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_frame_duration<class_AnimatedTexture_method_set_frame_duration>`\ (\ frame\: :ref:`int<class_int>`, duration\: :ref:`float<class_float>`\ )      |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_frame_texture<class_AnimatedTexture_method_set_frame_texture>`\ (\ frame\: :ref:`int<class_int>`, texture\: :ref:`Texture2D<class_Texture2D>`\ ) |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Constants




**MAX_FRAMES** = `256` `🔗`

The maximum number of frames supported by **AnimatedTexture**. If you need more frames in your animation, use [AnimationPlayer](class_animationplayer.md) or [AnimatedSprite2D](class_animatedsprite2d.md).


----



## Property Descriptions






- |void| **set_current_frame**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_current_frame**\ (\ )

Sets the currently visible frame of the texture. Setting this frame while playing resets the current frame time, so the newly selected frame plays for its whole configured frame duration.


----





- |void| **set_frames**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_frames**\ (\ )

Number of frames to use in the animation. While you can create the frames independently with `set_frame_texture()`, you need to set this value for the animation to take new frames into account. The maximum number of frames is `MAX_FRAMES`.


----





- |void| **set_one_shot**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_one_shot**\ (\ )

If `true`, the animation will only play once and will not loop back to the first frame after reaching the end. Note that reaching the end will not set `pause` to `true`.


----





- |void| **set_pause**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_pause**\ (\ )

If `true`, the animation will pause where it currently is (i.e. at `current_frame`). The animation will continue from where it was paused when changing this property to `false`.


----





- |void| **set_speed_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_speed_scale**\ (\ )

The animation speed is multiplied by this value. If set to a negative value, the animation is played in reverse.


----



## Method Descriptions





Returns the given `frame`'s duration, in seconds.


----




Returns the given frame's [Texture2D](class_texture2d.md).


----



|void| **set_frame_duration**\ (\ frame\: [int](class_int.md), duration\: [float](class_float.md)\ ) `🔗`

Sets the duration of any given `frame`. The final duration is affected by the `speed_scale`. If set to `0`, the frame is skipped during playback.


----



|void| **set_frame_texture**\ (\ frame\: [int](class_int.md), texture\: [Texture2D](class_texture2d.md)\ ) `🔗`

Assigns a [Texture2D](class_texture2d.md) to the given frame. Frame IDs start at 0, so the first frame has ID 0, and the last frame of the animation has ID `frames` - 1.

You can define any number of textures up to `MAX_FRAMES`, but keep in mind that only frames from 0 to `frames` - 1 will be part of the animation.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimationPlayer](class_animationplayer.md) · [AnimatedSprite2D](class_animatedsprite2d.md) · [Node](class_node.md) · [TileSet](class_tileset.md) · [AtlasTexture](class_atlastexture.md) · [int](class_int.md) · [bool](class_bool.md) · [float](class_float.md)
