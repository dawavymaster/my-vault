---
title: "Godot 4.7 - AnimatedSprite3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animatedsprite3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animatedsprite3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_animatedsprite3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimatedSprite3D


**Inherits:** [SpriteBase3D](class_spritebase3d.md) **<** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

2D sprite node in 3D world, that can use multiple 2D textures for animation.



## Description


**AnimatedSprite3D** is similar to the [Sprite3D](class_sprite3d.md) node, except it carries multiple textures as animation `sprite_frames`. Animations are created using a [SpriteFrames](class_spriteframes.md) resource, which allows you to import image files (or a folder containing said files) to provide the animation frames for the sprite. The [SpriteFrames](class_spriteframes.md) resource can be configured in the editor via the SpriteFrames bottom panel.



## Tutorials


- [2D Sprite animation (also applies to 3D)](../tutorials/2d/2d_sprite_animation.md)



## Properties




```text
+-----------------------------------------+-----------------------------------------------------------------------+----------------+
| :ref:`StringName<class_StringName>`     | :ref:`animation<class_AnimatedSprite3D_property_animation>`           | ``&"default"`` |
+-----------------------------------------+-----------------------------------------------------------------------+----------------+
| :ref:`String<class_String>`             | :ref:`autoplay<class_AnimatedSprite3D_property_autoplay>`             | ``""``         |
+-----------------------------------------+-----------------------------------------------------------------------+----------------+
| :ref:`int<class_int>`                   | :ref:`frame<class_AnimatedSprite3D_property_frame>`                   | ``0``          |
+-----------------------------------------+-----------------------------------------------------------------------+----------------+
| :ref:`float<class_float>`               | :ref:`frame_progress<class_AnimatedSprite3D_property_frame_progress>` | ``0.0``        |
+-----------------------------------------+-----------------------------------------------------------------------+----------------+
| :ref:`float<class_float>`               | :ref:`speed_scale<class_AnimatedSprite3D_property_speed_scale>`       | ``1.0``        |
+-----------------------------------------+-----------------------------------------------------------------------+----------------+
| :ref:`SpriteFrames<class_SpriteFrames>` | :ref:`sprite_frames<class_AnimatedSprite3D_property_sprite_frames>`   |                |
+-----------------------------------------+-----------------------------------------------------------------------+----------------+
```




## Methods




```text
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_playing_speed<class_AnimatedSprite3D_method_get_playing_speed>`\ (\ ) |const|                                                                                                             |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`is_playing<class_AnimatedSprite3D_method_is_playing>`\ (\ ) |const|                                                                                                                           |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`pause<class_AnimatedSprite3D_method_pause>`\ (\ )                                                                                                                                             |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`play<class_AnimatedSprite3D_method_play>`\ (\ name\: :ref:`StringName<class_StringName>` = &"", custom_speed\: :ref:`float<class_float>` = 1.0, from_end\: :ref:`bool<class_bool>` = false\ ) |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`play_backwards<class_AnimatedSprite3D_method_play_backwards>`\ (\ name\: :ref:`StringName<class_StringName>` = &""\ )                                                                         |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_frame_and_progress<class_AnimatedSprite3D_method_set_frame_and_progress>`\ (\ frame\: :ref:`int<class_int>`, progress\: :ref:`float<class_float>`\ )                                      |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`stop<class_AnimatedSprite3D_method_stop>`\ (\ )                                                                                                                                               |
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





- |void| **set_frame**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_frame**\ (\ )

The displayed animation frame's index. Setting this property also resets `frame_progress`. If this is not desired, use `set_frame_and_progress()`.


----





- |void| **set_frame_progress**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_frame_progress**\ (\ )

The progress value between `0.0` and `1.0` until the current frame transitions to the next frame. If the animation is playing backwards, the value transitions from `1.0` to `0.0`.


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

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [SpriteBase3D](class_spritebase3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Sprite3D](class_sprite3d.md) · [SpriteFrames](class_spriteframes.md) · [StringName](class_stringname.md) · [String](class_string.md) · [int](class_int.md) · [float](class_float.md) · [bool](class_bool.md) · [2D sprite animation](../tutorials/2d/2d_sprite_animation.md)
