---
title: "Godot 4.7 - AnimationNodeTimeSeek"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationnodetimeseek.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationnodetimeseek.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationnodetimeseek.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationNodeTimeSeek


**Inherits:** [AnimationNode](class_animationnode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A time-seeking animation node used in [AnimationTree](class_animationtree.md).



## Description


This animation node can be used to cause a seek command to happen to any sub-children of the animation graph. Use to play an [Animation](class_animation.md) from the start or a certain playback position inside the [AnimationNodeBlendTree](class_animationnodeblendtree.md).

After setting the time and changing the animation playback, the time seek node automatically goes into sleep mode on the next process frame by setting its `seek_request` value to `-1.0`.




```gdscript
# Play child animation from the start.
animation_tree.set("parameters/TimeSeek/seek_request", 0.0)
# Alternative syntax (same result as above).
animation_tree["parameters/TimeSeek/seek_request"] = 0.0

# Play child animation from 12 second timestamp.
animation_tree.set("parameters/TimeSeek/seek_request", 12.0)
# Alternative syntax (same result as above).
animation_tree["parameters/TimeSeek/seek_request"] = 12.0
```


```csharp
// Play child animation from the start.
animationTree.Set("parameters/TimeSeek/seek_request", 0.0);

// Play child animation from 12 second timestamp.
animationTree.Set("parameters/TimeSeek/seek_request", 12.0);
```



## Tutorials


- [Using AnimationTree](../tutorials/animation/animation_tree.md)



## Properties




```text
+-------------------------+------------------------------------------------------------------------------+----------+
| :ref:`bool<class_bool>` | :ref:`explicit_elapse<class_AnimationNodeTimeSeek_property_explicit_elapse>` | ``true`` |
+-------------------------+------------------------------------------------------------------------------+----------+
```



----



## Property Descriptions






- |void| **set_explicit_elapse**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_explicit_elapse**\ (\ )

If `true`, some processes are executed to handle keys between seeks, such as calculating root motion and finding the nearest discrete key.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [AnimationNode](class_animationnode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimationTree](class_animationtree.md) · [Animation](class_animation.md) · [AnimationNodeBlendTree](class_animationnodeblendtree.md) · [bool](class_bool.md) · [Using AnimationTree](../tutorials/animation/animation_tree.md)
