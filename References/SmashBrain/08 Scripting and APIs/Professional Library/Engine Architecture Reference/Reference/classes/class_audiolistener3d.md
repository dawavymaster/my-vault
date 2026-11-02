---
title: "Godot 4.7 - AudioListener3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiolistener3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiolistener3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiolistener3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioListener3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Overrides the location sounds are heard from.



## Description


Once added to the scene tree and enabled using `make_current()`, this node will override the location sounds are heard from. This can be used to listen from a location different from the [Camera3D](class_camera3d.md).



## Properties




```text
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
| :ref:`DopplerTracking<enum_AudioListener3D_DopplerTracking>` | :ref:`doppler_tracking<class_AudioListener3D_property_doppler_tracking>` | ``0`` |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-------+
```




## Methods




```text
+---------------------------------------+--------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`clear_current<class_AudioListener3D_method_clear_current>`\ (\ )                           |
+---------------------------------------+--------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`get_listener_transform<class_AudioListener3D_method_get_listener_transform>`\ (\ ) |const| |
+---------------------------------------+--------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`is_current<class_AudioListener3D_method_is_current>`\ (\ ) |const|                         |
+---------------------------------------+--------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`make_current<class_AudioListener3D_method_make_current>`\ (\ )                             |
+---------------------------------------+--------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **DopplerTracking**: `🔗`




Disables [Doppler effect](https://en.wikipedia.org/wiki/Doppler_effect) simulation (default).




Simulate [Doppler effect](https://en.wikipedia.org/wiki/Doppler_effect) by tracking positions of objects that are changed in `_process`. Changes in the relative velocity of this listener compared to those objects affect how audio is perceived (changing the audio's [AudioStreamPlayer3D.pitch_scale](class_audiostreamplayer3d.md)).




Simulate [Doppler effect](https://en.wikipedia.org/wiki/Doppler_effect) by tracking positions of objects that are changed in `_physics_process`. Changes in the relative velocity of this listener compared to those objects affect how audio is perceived (changing the audio's [AudioStreamPlayer3D.pitch_scale](class_audiostreamplayer3d.md)).


----



## Property Descriptions






- |void| **set_doppler_tracking**\ (\ value\: `DopplerTracking`\ )
- `DopplerTracking` **get_doppler_tracking**\ (\ )

If not `DOPPLER_TRACKING_DISABLED`, this listener will simulate the [Doppler effect](https://en.wikipedia.org/wiki/Doppler_effect) for objects changed in particular `_process` methods.

**Note:** The Doppler effect will only be heard on [AudioStreamPlayer3D](class_audiostreamplayer3d.md)\ s if [AudioStreamPlayer3D.doppler_tracking](class_audiostreamplayer3d.md) is not set to [AudioStreamPlayer3D.DOPPLER_TRACKING_DISABLED](class_audiostreamplayer3d.md).


----



## Method Descriptions




|void| **clear_current**\ (\ ) `🔗`

Disables the listener to use the current camera's listener instead.


----




Returns the listener's global orthonormalized [Transform3D](class_transform3d.md).


----




Returns `true` if the listener was made current using `make_current()`, `false` otherwise.

**Note:** There may be more than one AudioListener3D marked as "current" in the scene tree, but only the one that was made current last will be used.


----



|void| **make_current**\ (\ ) `🔗`

Enables the listener. This will override the current camera's listener.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Camera3D](class_camera3d.md) · [Transform3D](class_transform3d.md) · [bool](class_bool.md) · [AudioStreamPlayer3D](class_audiostreamplayer3d.md)
