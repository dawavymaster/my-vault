---
title: "Godot 4.7 - AnimationNodeOneShot"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationnodeoneshot.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationnodeoneshot.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationnodeoneshot.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationNodeOneShot


**Inherits:** [AnimationNodeSync](https://docs.godotengine.org/en/4.7/classes/class_animationnodesync.html) **<** [AnimationNode](class_animationnode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Plays an animation once in an [AnimationNodeBlendTree](class_animationnodeblendtree.md).



## Description


A resource to add to an [AnimationNodeBlendTree](class_animationnodeblendtree.md). This animation node will execute a sub-animation and return once it finishes. Blend times for fading in and out can be customized, as well as filters.

After setting the request and changing the animation playback, the one-shot node automatically clears the request on the next process frame by setting its `request` value to `ONE_SHOT_REQUEST_NONE`.




```gdscript
# Play child animation connected to "shot" port.
animation_tree.set("parameters/OneShot/request", AnimationNodeOneShot.ONE_SHOT_REQUEST_FIRE)
# Alternative syntax (same result as above).
animation_tree["parameters/OneShot/request"] = AnimationNodeOneShot.ONE_SHOT_REQUEST_FIRE

# Abort child animation connected to "shot" port.
animation_tree.set("parameters/OneShot/request", AnimationNodeOneShot.ONE_SHOT_REQUEST_ABORT)
# Alternative syntax (same result as above).
animation_tree["parameters/OneShot/request"] = AnimationNodeOneShot.ONE_SHOT_REQUEST_ABORT

# Abort child animation with fading out connected to "shot" port.
animation_tree.set("parameters/OneShot/request", AnimationNodeOneShot.ONE_SHOT_REQUEST_FADE_OUT)
# Alternative syntax (same result as above).
animation_tree["parameters/OneShot/request"] = AnimationNodeOneShot.ONE_SHOT_REQUEST_FADE_OUT

# Get current state (read-only).
animation_tree.get("parameters/OneShot/active")
# Alternative syntax (same result as above).
animation_tree["parameters/OneShot/active"]

# Get current internal state (read-only).
animation_tree.get("parameters/OneShot/internal_active")
# Alternative syntax (same result as above).
animation_tree["parameters/OneShot/internal_active"]
```


```csharp
// Play child animation connected to "shot" port.
animationTree.Set("parameters/OneShot/request", (int)AnimationNodeOneShot.OneShotRequest.Fire);

// Abort child animation connected to "shot" port.
animationTree.Set("parameters/OneShot/request", (int)AnimationNodeOneShot.OneShotRequest.Abort);

// Abort child animation with fading out connected to "shot" port.
animationTree.Set("parameters/OneShot/request", (int)AnimationNodeOneShot.OneShotRequest.FadeOut);

// Get current state (read-only).
animationTree.Get("parameters/OneShot/active");

// Get current internal state (read-only).
animationTree.Get("parameters/OneShot/internal_active");
```



## Tutorials


- [Using AnimationTree](../tutorials/animation/animation_tree.md)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`abort_on_reset<class_AnimationNodeOneShot_property_abort_on_reset>`                     | ``false`` |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`autorestart<class_AnimationNodeOneShot_property_autorestart>`                           | ``false`` |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                         | :ref:`autorestart_delay<class_AnimationNodeOneShot_property_autorestart_delay>`               | ``1.0``   |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                         | :ref:`autorestart_random_delay<class_AnimationNodeOneShot_property_autorestart_random_delay>` | ``0.0``   |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`break_loop_at_end<class_AnimationNodeOneShot_property_break_loop_at_end>`               | ``false`` |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`Curve<class_Curve>`                         | :ref:`fadein_curve<class_AnimationNodeOneShot_property_fadein_curve>`                         |           |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                         | :ref:`fadein_time<class_AnimationNodeOneShot_property_fadein_time>`                           | ``0.0``   |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`Curve<class_Curve>`                         | :ref:`fadeout_curve<class_AnimationNodeOneShot_property_fadeout_curve>`                       |           |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                         | :ref:`fadeout_time<class_AnimationNodeOneShot_property_fadeout_time>`                         | ``0.0``   |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`MixMode<enum_AnimationNodeOneShot_MixMode>` | :ref:`mix_mode<class_AnimationNodeOneShot_property_mix_mode>`                                 | ``0``     |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
```



----



## Enumerations




enum **OneShotRequest**: `🔗`




The default state of the request. Nothing is done.




The request to play the animation connected to "shot" port.




The request to stop the animation connected to "shot" port.




The request to fade out the animation connected to "shot" port.


----



enum **MixMode**: `🔗`




Blends two animations. See also [AnimationNodeBlend2](https://docs.godotengine.org/en/4.7/classes/class_animationnodeblend2.html).




Blends two animations additively. See also [AnimationNodeAdd2](https://docs.godotengine.org/en/4.7/classes/class_animationnodeadd2.html).


----



## Property Descriptions






- |void| **set_abort_on_reset**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_aborted_on_reset**\ (\ )

If `true`, the sub-animation will abort if resumed with a reset after a prior interruption.


----





- |void| **set_autorestart**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_autorestart**\ (\ )

If `true`, the sub-animation will restart automatically after finishing.

In other words, to start auto restarting, the animation must be played once with the `ONE_SHOT_REQUEST_FIRE` request. The `ONE_SHOT_REQUEST_ABORT` request stops the auto restarting, but it does not disable the `autorestart` itself. So, the `ONE_SHOT_REQUEST_FIRE` request will start auto restarting again.


----





- |void| **set_autorestart_delay**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_autorestart_delay**\ (\ )

The delay after which the automatic restart is triggered, in seconds.


----





- |void| **set_autorestart_random_delay**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_autorestart_random_delay**\ (\ )

If `autorestart` is `true`, a random additional delay (in seconds) between 0 and this value will be added to `autorestart_delay`.


----





- |void| **set_break_loop_at_end**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_loop_broken_at_end**\ (\ )

If `true`, breaks the loop at the end of the loop cycle for transition, even if the animation is looping.


----





- |void| **set_fadein_curve**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_fadein_curve**\ (\ )

Determines how cross-fading between animations is eased. If empty, the transition will be linear. Should be a unit [Curve](class_curve.md).


----





- |void| **set_fadein_time**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fadein_time**\ (\ )

The fade-in duration. For example, setting this to `1.0` for a 5 second length animation will produce a cross-fade that starts at 0 second and ends at 1 second during the animation.

**Note:** **AnimationNodeOneShot** transitions the current state after the fading has finished.


----





- |void| **set_fadeout_curve**\ (\ value\: [Curve](class_curve.md)\ )
- [Curve](class_curve.md) **get_fadeout_curve**\ (\ )

Determines how cross-fading between animations is eased. If empty, the transition will be linear. Should be a unit [Curve](class_curve.md).


----





- |void| **set_fadeout_time**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fadeout_time**\ (\ )

The fade-out duration. For example, setting this to `1.0` for a 5 second length animation will produce a cross-fade that starts at 4 second and ends at 5 second during the animation.

**Note:** **AnimationNodeOneShot** transitions the current state after the fading has finished.


----





- |void| **set_mix_mode**\ (\ value\: `MixMode`\ )
- `MixMode` **get_mix_mode**\ (\ )

The blend type.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [AnimationNode](class_animationnode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimationNodeBlendTree](class_animationnodeblendtree.md) · [bool](class_bool.md) · [float](class_float.md) · [Curve](class_curve.md) · [Using AnimationTree](../tutorials/animation/animation_tree.md)
