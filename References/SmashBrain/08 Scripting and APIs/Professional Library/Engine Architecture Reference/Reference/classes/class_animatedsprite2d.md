---
title: "Godot 4.7 - AnimatedSprite2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animatedsprite2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animatedsprite2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_animatedsprite2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimatedSprite2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Sprite node that contains multiple textures as frames to play for animation.



## Description


**AnimatedSprite2D** is similar to the [Sprite2D](class_sprite2d.md) node, except it carries multiple textures as animation frames. Animations are created using a [SpriteFrames](class_spriteframes.md) resource, which allows you to import image files (or a folder containing said files) to provide the animation frames for the sprite. The [SpriteFrames](class_spriteframes.md) resource can be configured in the editor via the SpriteFrames bottom panel.



## Tutorials


- [2D Sprite animation](../tutorials/2d/2d_sprite_animation.md)

- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)



## Properties




```text
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`StringName<class_StringName>`     | :ref:`animation<class_AnimatedSprite2D_property_animation>`           | ``&"default"``    |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`String<class_String>`             | :ref:`autoplay<class_AnimatedSprite2D_property_autoplay>`             | ``""``            |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                 | :ref:`centered<class_AnimatedSprite2D_property_centered>`             | ``true``          |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                 | :ref:`flip_h<class_AnimatedSprite2D_property_flip_h>`                 | ``false``         |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                 | :ref:`flip_v<class_AnimatedSprite2D_property_flip_v>`                 | ``false``         |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`                   | :ref:`frame<class_AnimatedSprite2D_property_frame>`                   | ``0``             |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`               | :ref:`frame_progress<class_AnimatedSprite2D_property_frame_progress>` | ``0.0``           |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`           | :ref:`offset<class_AnimatedSprite2D_property_offset>`                 | ``Vector2(0, 0)`` |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`               | :ref:`speed_scale<class_AnimatedSprite2D_property_speed_scale>`       | ``1.0``           |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
| :ref:`SpriteFrames<class_SpriteFrames>` | :ref:`sprite_frames<class_AnimatedSprite2D_property_sprite_frames>`   |                   |
+-----------------------------------------+-----------------------------------------------------------------------+-------------------+
```




## Methods




```text
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_playing_speed<class_AnimatedSprite2D_method_get_playing_speed>`\ (\ ) |const|                                                                                                             |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`is_playing<class_AnimatedSprite2D_method_is_playing>`\ (\ ) |const|                                                                                                                           |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`pause<class_AnimatedSprite2D_method_pause>`\ (\ )                                                                                                                                             |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`play<class_AnimatedSprite2D_method_play>`\ (\ name\: :ref:`StringName<class_StringName>` = &"", custom_speed\: :ref:`float<class_float>` = 1.0, from_end\: :ref:`bool<class_bool>` = false\ ) |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`play_backwards<class_AnimatedSprite2D_method_play_backwards>`\ (\ name\: :ref:`StringName<class_StringName>` = &""\ )                                                                         |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_frame_and_progress<class_AnimatedSprite2D_method_set_frame_and_progress>`\ (\ frame\: :ref:`int<class_int>`, progress\: :ref:`float<class_float>`\ )                                      |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`stop<class_AnimatedSprite2D_method_stop>`\ (\ )                                                                                                                                               |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**animation_changed**\ (\ ) `🔗`

Emitted when `animation` changes.


----



**animation_finished**\ (\ ) `🔗`

Emitted when the animation reaches the end, or the start if it is played in reverse. When the animation finishes, it pauses the playback.

**Note:** This signal is not emitted if an animation is looping.


----



**animation_looped**\ (\ ) `🔗`

Emitted when the animation loops.


----



**frame_changed**\ (\ ) `🔗`

Emitted when `frame` changes.


----



**sprite_frames_changed**\ (\ ) `🔗`

Emitted when `sprite_frames` changes.


----



## Property Descriptions






- |void| **set_animation**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_animation**\ (\ )

The current animation from the `sprite_frames` resource. If this value is changed, the `frame` counter and the `frame_progress` are reset.


----





- |void| **set_autoplay**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_autoplay**\ (\ )

The key of the animation to play when the scene loads.


----





- |void| **set_centered**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_centered**\ (\ )

If `true`, texture will be centered.

**Note:** For games with a pixel art aesthetic, textures may appear deformed when centered. This is caused by their position being between pixels. To prevent this, set this property to `false`, or consider enabling [ProjectSettings.rendering/2d/snap/snap_2d_vertices_to_pixel](class_projectsettings.md) and [ProjectSettings.rendering/2d/snap/snap_2d_transforms_to_pixel](class_projectsettings.md).


----





- |void| **set_flip_h**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flipped_h**\ (\ )

If `true`, texture is flipped horizontally.


----





- |void| **set_flip_v**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flipped_v**\ (\ )

If `true`, texture is flipped vertically.


----





- |void| **set_frame**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_frame**\ (\ )

The displayed animation frame's index. Setting this property also resets `frame_progress`. If this is not desired, use `set_frame_and_progress()`.


----





- |void| **set_frame_progress**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_frame_progress**\ (\ )

The progress value between `0.0` and `1.0` until the current frame transitions to the next frame. If the animation is playing backwards, the value transitions from `1.0` to `0.0`.


----





- |void| **set_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_offset**\ (\ )

The texture's drawing offset.


----





- |void| **set_speed_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_speed_scale**\ (\ )

The speed scaling ratio. For example, if this value is `1`, then the animation plays at normal speed. If it's `0.5`, then it plays at half speed. If it's `2`, then it plays at double speed.

If set to a negative value, the animation is played in reverse. If set to `0`, the animation will not advance.


----





- |void| **set_sprite_frames**\ (\ value\: [SpriteFrames](class_spriteframes.md)\ )
- [SpriteFrames](class_spriteframes.md) **get_sprite_frames**\ (\ )

The [SpriteFrames](class_spriteframes.md) resource containing the animation(s). Allows you the option to load, edit, clear, make unique and save the states of the [SpriteFrames](class_spriteframes.md) resource.


----



## Method Descriptions





Returns the actual playing speed of current animation or `0` if not playing. This speed is the `speed_scale` property multiplied by `custom_speed` argument specified when calling the `play()` method.

Returns a negative value if the current animation is playing backwards.


----




Returns `true` if an animation is currently playing (even if `speed_scale` and/or `custom_speed` are `0`).


----



|void| **pause**\ (\ ) `🔗`

Pauses the currently playing animation. The `frame` and `frame_progress` will be kept and calling `play()` or `play_backwards()` without arguments will resume the animation from the current playback position.

See also `stop()`.


----



|void| **play**\ (\ name\: [StringName](class_stringname.md) = &"", custom_speed\: [float](class_float.md) = 1.0, from_end\: [bool](class_bool.md) = false\ ) `🔗`

Plays the animation with key `name`. If `custom_speed` is negative and `from_end` is `true`, the animation will play backwards (which is equivalent to calling `play_backwards()`).

If this method is called with that same animation `name`, or with no `name` parameter, the assigned animation will resume playing if it was paused.


----



|void| **play_backwards**\ (\ name\: [StringName](class_stringname.md) = &""\ ) `🔗`

Plays the animation with key `name` in reverse.

This method is a shorthand for `play()` with `custom_speed = -1.0` and `from_end = true`, so see its description for more information.


----



|void| **set_frame_and_progress**\ (\ frame\: [int](class_int.md), progress\: [float](class_float.md)\ ) `🔗`

Sets `frame` and `frame_progress` to the given values. Unlike setting `frame`, this method does not reset the `frame_progress` to `0.0` implicitly.

**Example:** Change the animation while keeping the same `frame` and `frame_progress`:




```gdscript
var current_frame = animated_sprite.get_frame()
var current_progress = animated_sprite.get_frame_progress()
animated_sprite.play("walk_another_skin")
animated_sprite.set_frame_and_progress(current_frame, current_progress)
```


----



|void| **stop**\ (\ ) `🔗`

Stops the currently playing animation. The animation position is reset to `0` and the `custom_speed` is reset to `1.0`. See also `pause()`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Sprite2D](class_sprite2d.md) · [SpriteFrames](class_spriteframes.md) · [StringName](class_stringname.md) · [String](class_string.md) · [bool](class_bool.md) · [int](class_int.md) · [float](class_float.md) · [Vector2](class_vector2.md) · [ProjectSettings](class_projectsettings.md) · [2D sprite animation](../tutorials/2d/2d_sprite_animation.md)
