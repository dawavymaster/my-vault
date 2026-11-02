---
title: "Godot 4.7 - AnimationMixer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationmixer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationmixer.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationmixer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationMixer


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [AnimationPlayer](class_animationplayer.md), [AnimationTree](class_animationtree.md)

Base class for [AnimationPlayer](class_animationplayer.md) and [AnimationTree](class_animationtree.md).



## Description


Base class for [AnimationPlayer](class_animationplayer.md) and [AnimationTree](class_animationtree.md) to manage animation lists. It also has general properties and methods for playback and blending.

After instantiating the playback information data within the extended class, the blending is processed by the **AnimationMixer**.



## Tutorials


- [Migrating Animations from Godot 4.0 to 4.3](https://godotengine.org/article/migrating-animations-from-godot-4-0-to-4-3/)



## Properties




```text
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`                                                                 | :ref:`active<class_AnimationMixer_property_active>`                                 | ``true``           |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`int<class_int>`                                                                   | :ref:`audio_max_polyphony<class_AnimationMixer_property_audio_max_polyphony>`       | ``32``             |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`AnimationCallbackModeDiscrete<enum_AnimationMixer_AnimationCallbackModeDiscrete>` | :ref:`callback_mode_discrete<class_AnimationMixer_property_callback_mode_discrete>` | ``1``              |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`AnimationCallbackModeMethod<enum_AnimationMixer_AnimationCallbackModeMethod>`     | :ref:`callback_mode_method<class_AnimationMixer_property_callback_mode_method>`     | ``0``              |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`AnimationCallbackModeProcess<enum_AnimationMixer_AnimationCallbackModeProcess>`   | :ref:`callback_mode_process<class_AnimationMixer_property_callback_mode_process>`   | ``1``              |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`                                                                 | :ref:`deterministic<class_AnimationMixer_property_deterministic>`                   | ``false``          |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`                                                                 | :ref:`reset_on_save<class_AnimationMixer_property_reset_on_save>`                   | ``true``           |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`bool<class_bool>`                                                                 | :ref:`root_motion_local<class_AnimationMixer_property_root_motion_local>`           | ``false``          |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`NodePath<class_NodePath>`                                                         | :ref:`root_motion_track<class_AnimationMixer_property_root_motion_track>`           | ``NodePath("")``   |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
| :ref:`NodePath<class_NodePath>`                                                         | :ref:`root_node<class_AnimationMixer_property_root_node>`                           | ``NodePath("..")`` |
+-----------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+--------------------+
```




## Methods




```text
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                                    | :ref:`_post_process_key_value<class_AnimationMixer_private_method__post_process_key_value>`\ (\ animation\: :ref:`Animation<class_Animation>`, track\: :ref:`int<class_int>`, value\: :ref:`Variant<class_Variant>`, object_id\: :ref:`int<class_int>`, object_sub_idx\: :ref:`int<class_int>`\ ) |virtual| |const| |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                            | :ref:`add_animation_library<class_AnimationMixer_method_add_animation_library>`\ (\ name\: :ref:`StringName<class_StringName>`, library\: :ref:`AnimationLibrary<class_AnimationLibrary>`\ )                                                                                                                        |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`advance<class_AnimationMixer_method_advance>`\ (\ delta\: :ref:`float<class_float>`\ )                                                                                                                                                                                                                        |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`capture<class_AnimationMixer_method_capture>`\ (\ name\: :ref:`StringName<class_StringName>`, duration\: :ref:`float<class_float>`, trans_type\: :ref:`TransitionType<enum_Tween_TransitionType>` = 0, ease_type\: :ref:`EaseType<enum_Tween_EaseType>` = 0\ )                                                |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`clear_caches<class_AnimationMixer_method_clear_caches>`\ (\ )                                                                                                                                                                                                                                                 |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                              | :ref:`find_animation<class_AnimationMixer_method_find_animation>`\ (\ animation\: :ref:`Animation<class_Animation>`\ ) |const|                                                                                                                                                                                      |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                              | :ref:`find_animation_library<class_AnimationMixer_method_find_animation_library>`\ (\ animation\: :ref:`Animation<class_Animation>`\ ) |const|                                                                                                                                                                      |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Animation<class_Animation>`                                | :ref:`get_animation<class_AnimationMixer_method_get_animation>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                                                           |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AnimationLibrary<class_AnimationLibrary>`                  | :ref:`get_animation_library<class_AnimationMixer_method_get_animation_library>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                                           |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`StringName<class_StringName>`\] | :ref:`get_animation_library_list<class_AnimationMixer_method_get_animation_library_list>`\ (\ ) |const|                                                                                                                                                                                                             |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`                | :ref:`get_animation_list<class_AnimationMixer_method_get_animation_list>`\ (\ ) |const|                                                                                                                                                                                                                             |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                    | :ref:`get_root_motion_position<class_AnimationMixer_method_get_root_motion_position>`\ (\ ) |const|                                                                                                                                                                                                                 |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                    | :ref:`get_root_motion_position_accumulator<class_AnimationMixer_method_get_root_motion_position_accumulator>`\ (\ ) |const|                                                                                                                                                                                         |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Quaternion<class_Quaternion>`                              | :ref:`get_root_motion_rotation<class_AnimationMixer_method_get_root_motion_rotation>`\ (\ ) |const|                                                                                                                                                                                                                 |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Quaternion<class_Quaternion>`                              | :ref:`get_root_motion_rotation_accumulator<class_AnimationMixer_method_get_root_motion_rotation_accumulator>`\ (\ ) |const|                                                                                                                                                                                         |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                    | :ref:`get_root_motion_scale<class_AnimationMixer_method_get_root_motion_scale>`\ (\ ) |const|                                                                                                                                                                                                                       |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                                    | :ref:`get_root_motion_scale_accumulator<class_AnimationMixer_method_get_root_motion_scale_accumulator>`\ (\ ) |const|                                                                                                                                                                                               |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_animation<class_AnimationMixer_method_has_animation>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                                                           |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_animation_library<class_AnimationMixer_method_has_animation_library>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                                                                           |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`remove_animation_library<class_AnimationMixer_method_remove_animation_library>`\ (\ name\: :ref:`StringName<class_StringName>`\ )                                                                                                                                                                             |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`rename_animation_library<class_AnimationMixer_method_rename_animation_library>`\ (\ name\: :ref:`StringName<class_StringName>`, newname\: :ref:`StringName<class_StringName>`\ )                                                                                                                              |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**animation_finished**\ (\ anim_name\: [StringName](class_stringname.md)\ ) `🔗`

Notifies when an animation finished playing.

**Note:** This signal is not emitted if an animation is looping.


----



**animation_libraries_updated**\ (\ ) `🔗`

Notifies when the animation libraries have changed.


----



**animation_list_changed**\ (\ ) `🔗`

Notifies when an animation list is changed.


----



**animation_started**\ (\ anim_name\: [StringName](class_stringname.md)\ ) `🔗`

Notifies when an animation starts playing.

**Note:** This signal is not emitted if an animation is looping.


----



**caches_cleared**\ (\ ) `🔗`

Notifies when the caches have been cleared, either automatically, or manually via `clear_caches()`.


----



**mixer_applied**\ (\ ) `🔗`

Notifies when the blending result related have been applied to the target objects.


----



**mixer_updated**\ (\ ) `🔗`

Notifies when the property related process have been updated.


----



## Enumerations




enum **AnimationCallbackModeProcess**: `🔗`




Process animation during physics frames (see [Node.NOTIFICATION_INTERNAL_PHYSICS_PROCESS](class_node.md)). This is especially useful when animating physics bodies.




Process animation during process frames (see [Node.NOTIFICATION_INTERNAL_PROCESS](class_node.md)).




Do not process animation. Use `advance()` to process the animation manually.


----



enum **AnimationCallbackModeMethod**: `🔗`




Batch method calls during the animation process, then do the calls after events are processed. This avoids bugs involving deleting nodes or modifying the AnimationPlayer while playing.




Make method calls immediately when reached in the animation.


----



enum **AnimationCallbackModeDiscrete**: `🔗`




An [Animation.UPDATE_DISCRETE](class_animation.md) track value takes precedence when blending [Animation.UPDATE_CONTINUOUS](class_animation.md) or [Animation.UPDATE_CAPTURE](class_animation.md) track values and [Animation.UPDATE_DISCRETE](class_animation.md) track values.




An [Animation.UPDATE_CONTINUOUS](class_animation.md) or [Animation.UPDATE_CAPTURE](class_animation.md) track value takes precedence when blending the [Animation.UPDATE_CONTINUOUS](class_animation.md) or [Animation.UPDATE_CAPTURE](class_animation.md) track values and the [Animation.UPDATE_DISCRETE](class_animation.md) track values. This is the default behavior for [AnimationPlayer](class_animationplayer.md).




Always treat the [Animation.UPDATE_DISCRETE](class_animation.md) track value as [Animation.UPDATE_CONTINUOUS](class_animation.md) with [Animation.INTERPOLATION_NEAREST](class_animation.md). This is the default behavior for [AnimationTree](class_animationtree.md).

If a value track has un-interpolatable type key values, it is internally converted to use `ANIMATION_CALLBACK_MODE_DISCRETE_RECESSIVE` with [Animation.UPDATE_DISCRETE](class_animation.md).

Un-interpolatable type list:

- [@GlobalScope.TYPE_NIL](class_@globalscope.md)\ 

- [@GlobalScope.TYPE_NODE_PATH](class_@globalscope.md)\ 

- [@GlobalScope.TYPE_RID](class_@globalscope.md)\ 

- [@GlobalScope.TYPE_OBJECT](class_@globalscope.md)\ 

- [@GlobalScope.TYPE_CALLABLE](class_@globalscope.md)\ 

- [@GlobalScope.TYPE_SIGNAL](class_@globalscope.md)\ 

- [@GlobalScope.TYPE_DICTIONARY](class_@globalscope.md)\ 

- [@GlobalScope.TYPE_PACKED_BYTE_ARRAY](class_@globalscope.md)\ 

\ [@GlobalScope.TYPE_BOOL](class_@globalscope.md) and [@GlobalScope.TYPE_INT](class_@globalscope.md) are treated as [@GlobalScope.TYPE_FLOAT](class_@globalscope.md) during blending and rounded when the result is retrieved.

It is same for arrays and vectors with them such as [@GlobalScope.TYPE_PACKED_INT32_ARRAY](class_@globalscope.md) or [@GlobalScope.TYPE_VECTOR2I](class_@globalscope.md), they are treated as [@GlobalScope.TYPE_PACKED_FLOAT32_ARRAY](class_@globalscope.md) or [@GlobalScope.TYPE_VECTOR2](class_@globalscope.md). Also note that for arrays, the size is also interpolated.

\ [@GlobalScope.TYPE_STRING](class_@globalscope.md) and [@GlobalScope.TYPE_STRING_NAME](class_@globalscope.md) are interpolated between character codes and lengths, but note that there is a difference in algorithm between interpolation between keys and interpolation by blending.


----



## Property Descriptions






- |void| **set_active**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_active**\ (\ )

If `true`, the **AnimationMixer** will be processing.


----





- |void| **set_audio_max_polyphony**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_audio_max_polyphony**\ (\ )

The number of possible simultaneous sounds for each of the assigned AudioStreamPlayers.

For example, if this value is `32` and the animation has two audio tracks, the two [AudioStreamPlayer](class_audiostreamplayer.md)\ s assigned can play simultaneously up to `32` voices each.


----





- |void| **set_callback_mode_discrete**\ (\ value\: `AnimationCallbackModeDiscrete`\ )
- `AnimationCallbackModeDiscrete` **get_callback_mode_discrete**\ (\ )

Ordinarily, tracks can be set to [Animation.UPDATE_DISCRETE](class_animation.md) to update infrequently, usually when using nearest interpolation.

However, when blending with [Animation.UPDATE_CONTINUOUS](class_animation.md) several results are considered. The `callback_mode_discrete` specify it explicitly. See also `AnimationCallbackModeDiscrete`.

To make the blended results look good, it is recommended to set this to `ANIMATION_CALLBACK_MODE_DISCRETE_FORCE_CONTINUOUS` to update every frame during blending. Other values exist for compatibility and they are fine if there is no blending, but not so, may produce artifacts.


----





- |void| **set_callback_mode_method**\ (\ value\: `AnimationCallbackModeMethod`\ )
- `AnimationCallbackModeMethod` **get_callback_mode_method**\ (\ )

The call mode used for "Call Method" tracks.


----





- |void| **set_callback_mode_process**\ (\ value\: `AnimationCallbackModeProcess`\ )
- `AnimationCallbackModeProcess` **get_callback_mode_process**\ (\ )

The process notification in which to update animations.


----





- |void| **set_deterministic**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_deterministic**\ (\ )

If `true`, the blending uses the deterministic algorithm. The total weight is not normalized and the result is accumulated with an initial value (`0` or a `"RESET"` animation if present).

This means that if the total amount of blending is `0.0`, the result is equal to the `"RESET"` animation.

If the number of tracks between the blended animations is different, the animation with the missing track is treated as if it had the initial value.

If `false`, The blend does not use the deterministic algorithm. The total weight is normalized and always `1.0`. If the number of tracks between the blended animations is different, nothing is done about the animation that is missing a track.

**Note:** In [AnimationTree](class_animationtree.md), the blending with [AnimationNodeAdd2](https://docs.godotengine.org/en/4.7/classes/class_animationnodeadd2.html), [AnimationNodeAdd3](https://docs.godotengine.org/en/4.7/classes/class_animationnodeadd3.html), [AnimationNodeSub2](https://docs.godotengine.org/en/4.7/classes/class_animationnodesub2.html) or the weight greater than `1.0` may produce unexpected results.

For example, if [AnimationNodeAdd2](https://docs.godotengine.org/en/4.7/classes/class_animationnodeadd2.html) blends two nodes with the amount `1.0`, then total weight is `2.0` but it will be normalized to make the total amount `1.0` and the result will be equal to [AnimationNodeBlend2](https://docs.godotengine.org/en/4.7/classes/class_animationnodeblend2.html) with the amount `0.5`.


----





- |void| **set_reset_on_save_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_reset_on_save_enabled**\ (\ )

This is used by the editor. If set to `true`, the scene will be saved with the effects of the reset animation (the animation with the key `"RESET"`) applied as if it had been seeked to time 0, with the editor keeping the values that the scene had before saving.

This makes it more convenient to preview and edit animations in the editor, as changes to the scene will not be saved as long as they are set in the reset animation.


----





- |void| **set_root_motion_local**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_root_motion_local**\ (\ )

If `true`, `get_root_motion_position()` value is extracted as a local translation value before blending. In other words, it is treated like the translation is done after the rotation.


----





- |void| **set_root_motion_track**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_root_motion_track**\ (\ )

The path to the Animation track used for root motion. Paths must be valid scene-tree paths to a node, and must be specified starting from the parent node of the node that will reproduce the animation. The `root_motion_track` uses the same format as [Animation.track_set_path()](class_animation.md), but note that a bone must be specified.

If the track has type [Animation.TYPE_POSITION_3D](class_animation.md), [Animation.TYPE_ROTATION_3D](class_animation.md), or [Animation.TYPE_SCALE_3D](class_animation.md) the transformation will be canceled visually, and the animation will appear to stay in place. See also `get_root_motion_position()`, `get_root_motion_rotation()`, `get_root_motion_scale()`, and [RootMotionView](class_rootmotionview.md).


----





- |void| **set_root_node**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_root_node**\ (\ )

The node which node path references will travel from.


----



## Method Descriptions





A virtual function for processing after getting a key during playback.


----




Adds `library` to the animation player, under the key `name`.

AnimationMixer has a global library by default with an empty string as key. For adding an animation to the global library:




```gdscript
var global_library = mixer.get_animation_library("")
global_library.add_animation("animation_name", animation_resource)
```


----



|void| **advance**\ (\ delta\: [float](class_float.md)\ ) `🔗`

Manually advance the animations by the specified time (in seconds).


----



|void| **capture**\ (\ name\: [StringName](class_stringname.md), duration\: [float](class_float.md), trans_type\: [TransitionType](class_tween.md) = 0, ease_type\: [EaseType](class_tween.md) = 0\ ) `🔗`

If the animation track specified by `name` has an option [Animation.UPDATE_CAPTURE](class_animation.md), stores current values of the objects indicated by the track path as a cache. If there is already a captured cache, the old cache is discarded.

After this it will interpolate with current animation blending result during the playback process for the time specified by `duration`, working like a crossfade.

You can specify `trans_type` as the curve for the interpolation. For better results, it may be appropriate to specify [Tween.TRANS_LINEAR](class_tween.md) for cases where the first key of the track begins with a non-zero value or where the key value does not change, and [Tween.TRANS_QUAD](class_tween.md) for cases where the key value changes linearly.


----



|void| **clear_caches**\ (\ ) `🔗`

**AnimationMixer** caches animated nodes. It may not notice if a node disappears; `clear_caches()` forces it to update the cache again.


----




Returns the key of `animation` or an empty [StringName](class_stringname.md) if not found.


----




Returns the key for the [AnimationLibrary](class_animationlibrary.md) that contains `animation` or an empty [StringName](class_stringname.md) if not found.


----




Returns the [Animation](class_animation.md) with the key `name`. If the animation does not exist, `null` is returned and an error is logged.


----




Returns the first [AnimationLibrary](class_animationlibrary.md) with key `name` or `null` if not found.

To get the **AnimationMixer**'s global animation library, use `get_animation_library("")`.


----




Returns the list of stored library keys.


----




Returns the list of stored animation keys.


----




Retrieve the motion delta of position with the `root_motion_track` as a [Vector3](class_vector3.md) that can be used elsewhere.

If `root_motion_track` is not a path to a track of type [Animation.TYPE_POSITION_3D](class_animation.md), returns `Vector3(0, 0, 0)`.

See also `root_motion_track` and [RootMotionView](class_rootmotionview.md).

The most basic example is applying position to [CharacterBody3D](class_characterbody3d.md):




```gdscript
var current_rotation

func _process(delta):
    if Input.is_action_just_pressed("animate"):
        current_rotation = get_quaternion()
        state_machine.travel("Animate")
    var velocity = current_rotation * animation_tree.get_root_motion_position() / delta
    set_velocity(velocity)
    move_and_slide()
```

By using this in combination with `get_root_motion_rotation_accumulator()`, you can apply the root motion position more correctly to account for the rotation of the node.




```gdscript
func _process(delta):
    if Input.is_action_just_pressed("animate"):
        state_machine.travel("Animate")
    set_quaternion(get_quaternion() * animation_tree.get_root_motion_rotation())
    var velocity = (animation_tree.get_root_motion_rotation_accumulator().inverse() * get_quaternion()) * animation_tree.get_root_motion_position() / delta
    set_velocity(velocity)
    move_and_slide()
```

If `root_motion_local` is `true`, returns the pre-multiplied translation value with the inverted rotation.

In this case, the code can be written as follows:




```gdscript
func _process(delta):
    if Input.is_action_just_pressed("animate"):
        state_machine.travel("Animate")
    set_quaternion(get_quaternion() * animation_tree.get_root_motion_rotation())
    var velocity = get_quaternion() * animation_tree.get_root_motion_position() / delta
    set_velocity(velocity)
    move_and_slide()
```


----




Retrieve the blended value of the position tracks with the `root_motion_track` as a [Vector3](class_vector3.md) that can be used elsewhere.

This is useful in cases where you want to respect the initial key values of the animation.

For example, if an animation with only one key `Vector3(0, 0, 0)` is played in the previous frame and then an animation with only one key `Vector3(1, 0, 1)` is played in the next frame, the difference can be calculated as follows:




```gdscript
var prev_root_motion_position_accumulator

func _process(delta):
    if Input.is_action_just_pressed("animate"):
        state_machine.travel("Animate")
    var current_root_motion_position_accumulator = animation_tree.get_root_motion_position_accumulator()
    var difference = current_root_motion_position_accumulator - prev_root_motion_position_accumulator
    prev_root_motion_position_accumulator = current_root_motion_position_accumulator
    transform.origin += difference
```

However, if the animation loops, an unintended discrete change may occur, so this is only useful for some simple use cases.


----




Retrieve the motion delta of rotation with the `root_motion_track` as a [Quaternion](class_quaternion.md) that can be used elsewhere.

If `root_motion_track` is not a path to a track of type [Animation.TYPE_ROTATION_3D](class_animation.md), returns `Quaternion(0, 0, 0, 1)`.

See also `root_motion_track` and [RootMotionView](class_rootmotionview.md).

The most basic example is applying rotation to [CharacterBody3D](class_characterbody3d.md):




```gdscript
func _process(delta):
    if Input.is_action_just_pressed("animate"):
        state_machine.travel("Animate")
    set_quaternion(get_quaternion() * animation_tree.get_root_motion_rotation())
```


----




Retrieve the blended value of the rotation tracks with the `root_motion_track` as a [Quaternion](class_quaternion.md) that can be used elsewhere.

This is necessary to apply the root motion position correctly, taking rotation into account. See also `get_root_motion_position()`.

Also, this is useful in cases where you want to respect the initial key values of the animation.

For example, if an animation with only one key `Quaternion(0, 0, 0, 1)` is played in the previous frame and then an animation with only one key `Quaternion(0, 0.707, 0, 0.707)` is played in the next frame, the difference can be calculated as follows:




```gdscript
var prev_root_motion_rotation_accumulator

func _process(delta):
    if Input.is_action_just_pressed("animate"):
        state_machine.travel("Animate")
    var current_root_motion_rotation_accumulator = animation_tree.get_root_motion_rotation_accumulator()
    var difference = prev_root_motion_rotation_accumulator.inverse() * current_root_motion_rotation_accumulator
    prev_root_motion_rotation_accumulator = current_root_motion_rotation_accumulator
    transform.basis *=  Basis(difference)
```

However, if the animation loops, an unintended discrete change may occur, so this is only useful for some simple use cases.


----




Retrieve the motion delta of scale with the `root_motion_track` as a [Vector3](class_vector3.md) that can be used elsewhere.

If `root_motion_track` is not a path to a track of type [Animation.TYPE_SCALE_3D](class_animation.md), returns `Vector3(0, 0, 0)`.

See also `root_motion_track` and [RootMotionView](class_rootmotionview.md).

The most basic example is applying scale to [CharacterBody3D](class_characterbody3d.md):




```gdscript
var current_scale = Vector3(1, 1, 1)
var scale_accum = Vector3(1, 1, 1)

func _process(delta):
    if Input.is_action_just_pressed("animate"):
        current_scale = get_scale()
        scale_accum = Vector3(1, 1, 1)
        state_machine.travel("Animate")
    scale_accum += animation_tree.get_root_motion_scale()
    set_scale(current_scale * scale_accum)
```


----




Retrieve the blended value of the scale tracks with the `root_motion_track` as a [Vector3](class_vector3.md) that can be used elsewhere.

For example, if an animation with only one key `Vector3(1, 1, 1)` is played in the previous frame and then an animation with only one key `Vector3(2, 2, 2)` is played in the next frame, the difference can be calculated as follows:




```gdscript
var prev_root_motion_scale_accumulator

func _process(delta):
    if Input.is_action_just_pressed("animate"):
        state_machine.travel("Animate")
    var current_root_motion_scale_accumulator = animation_tree.get_root_motion_scale_accumulator()
    var difference = current_root_motion_scale_accumulator - prev_root_motion_scale_accumulator
    prev_root_motion_scale_accumulator = current_root_motion_scale_accumulator
    transform.basis = transform.basis.scaled(difference)
```

However, if the animation loops, an unintended discrete change may occur, so this is only useful for some simple use cases.


----




Returns `true` if the **AnimationMixer** stores an [Animation](class_animation.md) with key `name`.


----




Returns `true` if the **AnimationMixer** stores an [AnimationLibrary](class_animationlibrary.md) with key `name`.


----



|void| **remove_animation_library**\ (\ name\: [StringName](class_stringname.md)\ ) `🔗`

Removes the [AnimationLibrary](class_animationlibrary.md) associated with the key `name`.


----



|void| **rename_animation_library**\ (\ name\: [StringName](class_stringname.md), newname\: [StringName](class_stringname.md)\ ) `🔗`

Moves the [AnimationLibrary](class_animationlibrary.md) associated with the key `name` to the key `newname`.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [AnimationPlayer](class_animationplayer.md) · [AnimationTree](class_animationtree.md) · [bool](class_bool.md) · [int](class_int.md) · [NodePath](class_nodepath.md) · [Variant](class_variant.md) · [Animation](class_animation.md) · [@GlobalScope](class_@globalscope.md) · [StringName](class_stringname.md) · [AnimationLibrary](class_animationlibrary.md) · [float](class_float.md) · [Tween](class_tween.md) · [Array](class_array.md) · [PackedStringArray](class_packedstringarray.md) · [Vector3](class_vector3.md) · [Quaternion](class_quaternion.md) · [AudioStreamPlayer](class_audiostreamplayer.md) · [RootMotionView](class_rootmotionview.md) · [CharacterBody3D](class_characterbody3d.md)
