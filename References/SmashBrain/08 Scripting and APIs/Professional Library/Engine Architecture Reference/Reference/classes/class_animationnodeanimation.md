---
title: "Godot 4.7 - AnimationNodeAnimation"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationnodeanimation.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationnodeanimation.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationnodeanimation.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationNodeAnimation


**Inherits:** [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html) **<** [AnimationNode](class_animationnode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

An input animation for an [AnimationNodeBlendTree](class_animationnodeblendtree.md).



## Description


A resource to add to an [AnimationNodeBlendTree](class_animationnodeblendtree.md). Only has one output port using the `animation` property. Used as an input for [AnimationNode](class_animationnode.md)\ s that blend animations together.



## Tutorials


- [Using AnimationTree](../tutorials/animation/animation_tree.md)

- [3D Platformer Demo](https://godotengine.org/asset-library/asset/2748)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+-------------------------------------------------------+---------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                               | :ref:`advance_on_start<class_AnimationNodeAnimation_property_advance_on_start>`       | ``false`` |
+-------------------------------------------------------+---------------------------------------------------------------------------------------+-----------+
| :ref:`StringName<class_StringName>`                   | :ref:`animation<class_AnimationNodeAnimation_property_animation>`                     | ``&""``   |
+-------------------------------------------------------+---------------------------------------------------------------------------------------+-----------+
| :ref:`LoopMode<enum_Animation_LoopMode>`              | :ref:`loop_mode<class_AnimationNodeAnimation_property_loop_mode>`                     |           |
+-------------------------------------------------------+---------------------------------------------------------------------------------------+-----------+
| :ref:`PlayMode<enum_AnimationNodeAnimation_PlayMode>` | :ref:`play_mode<class_AnimationNodeAnimation_property_play_mode>`                     | ``0``     |
+-------------------------------------------------------+---------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`start_offset<class_AnimationNodeAnimation_property_start_offset>`               |           |
+-------------------------------------------------------+---------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                               | :ref:`stretch_time_scale<class_AnimationNodeAnimation_property_stretch_time_scale>`   |           |
+-------------------------------------------------------+---------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`timeline_length<class_AnimationNodeAnimation_property_timeline_length>`         |           |
+-------------------------------------------------------+---------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                               | :ref:`use_custom_timeline<class_AnimationNodeAnimation_property_use_custom_timeline>` | ``false`` |
+-------------------------------------------------------+---------------------------------------------------------------------------------------+-----------+
```



----



## Enumerations




enum **PlayMode**: `🔗`




Plays animation in forward direction.




Plays animation in backward direction.


----



## Property Descriptions






- |void| **set_advance_on_start**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_advance_on_start**\ (\ )

If `true`, on receiving a request to play an animation from the start, the first frame is not drawn, but only processed, and playback starts from the next frame.

See also the notes of [AnimationPlayer.play()](class_animationplayer.md).


----





- |void| **set_animation**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_animation**\ (\ )

Animation to use as an output. It is one of the animations provided by [AnimationTree.anim_player](class_animationtree.md).


----





- |void| **set_loop_mode**\ (\ value\: [LoopMode](class_animation.md)\ )
- [LoopMode](class_animation.md) **get_loop_mode**\ (\ )

If `use_custom_timeline` is `true`, override the loop settings of the original [Animation](class_animation.md) resource with the value.

**Note:** If the [Animation.loop_mode](class_animation.md) isn't set to looping, the [Animation.track_set_interpolation_loop_wrap()](class_animation.md) option will not be respected. If you cannot get the expected behavior, consider duplicating the [Animation](class_animation.md) resource and changing the loop settings.


----





- |void| **set_play_mode**\ (\ value\: `PlayMode`\ )
- `PlayMode` **get_play_mode**\ (\ )

Determines the playback direction of the animation.


----





- |void| **set_start_offset**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_start_offset**\ (\ )

If `use_custom_timeline` is `true`, offset the start position of the animation.

This is useful for adjusting which foot steps first in 3D walking animations.


----





- |void| **set_stretch_time_scale**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_stretching_time_scale**\ (\ )

If `true`, scales the time so that the length specified in `timeline_length` is one cycle.

This is useful for matching the periods of walking and running animations.

If `false`, the original animation length is respected. If you set the loop to `loop_mode`, the animation will loop in `timeline_length`.


----





- |void| **set_timeline_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_timeline_length**\ (\ )

The length of the custom timeline.

If `stretch_time_scale` is `true`, scales the animation to this length.


----





- |void| **set_use_custom_timeline**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_custom_timeline**\ (\ )

If `true`, [AnimationNode](class_animationnode.md) provides an animation based on the [Animation](class_animation.md) resource with some parameters adjusted.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [AnimationNode](class_animationnode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimationNodeBlendTree](class_animationnodeblendtree.md) · [bool](class_bool.md) · [StringName](class_stringname.md) · [Animation](class_animation.md) · [float](class_float.md) · [AnimationPlayer](class_animationplayer.md) · [AnimationTree](class_animationtree.md) · [Using AnimationTree](../tutorials/animation/animation_tree.md)
