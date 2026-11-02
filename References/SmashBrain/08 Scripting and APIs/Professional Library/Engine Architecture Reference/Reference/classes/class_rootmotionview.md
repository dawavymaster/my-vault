---
title: "Godot 4.7 - RootMotionView"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rootmotionview.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rootmotionview.rst) · [Unmodified local source](../../Source%20Files/classes/class_rootmotionview.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RootMotionView


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Editor-only helper for setting up root motion in [AnimationMixer](class_animationmixer.md).



## Description


*Root motion* refers to an animation technique where a mesh's skeleton is used to give impulse to a character. When working with 3D animations, a popular technique is for animators to use the root skeleton bone to give motion to the rest of the skeleton. This allows animating characters in a way where steps actually match the floor below. It also allows precise interaction with objects during cinematics. See also [AnimationMixer](class_animationmixer.md).

**Note:** **RootMotionView** is only visible in the editor. It will be hidden automatically in the running project.



## Tutorials


- `Using AnimationTree - Root motion <../tutorials/animation/animation_tree.html#root-motion>`__



## Properties




```text
+---------------------------------+---------------------------------------------------------------------+---------------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`animation_path<class_RootMotionView_property_animation_path>` | ``NodePath("")``          |
+---------------------------------+---------------------------------------------------------------------+---------------------------+
| :ref:`float<class_float>`       | :ref:`cell_size<class_RootMotionView_property_cell_size>`           | ``1.0``                   |
+---------------------------------+---------------------------------------------------------------------+---------------------------+
| :ref:`Color<class_Color>`       | :ref:`color<class_RootMotionView_property_color>`                   | ``Color(0.5, 0.5, 1, 1)`` |
+---------------------------------+---------------------------------------------------------------------+---------------------------+
| :ref:`float<class_float>`       | :ref:`radius<class_RootMotionView_property_radius>`                 | ``10.0``                  |
+---------------------------------+---------------------------------------------------------------------+---------------------------+
| :ref:`bool<class_bool>`         | :ref:`zero_y<class_RootMotionView_property_zero_y>`                 | ``true``                  |
+---------------------------------+---------------------------------------------------------------------+---------------------------+
```



----



## Property Descriptions






- |void| **set_animation_path**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_animation_path**\ (\ )

Path to an [AnimationMixer](class_animationmixer.md) node to use as a basis for root motion.


----





- |void| **set_cell_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_cell_size**\ (\ )

The grid's cell size in 3D units.


----





- |void| **set_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_color**\ (\ )

The grid's color.


----





- |void| **set_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_radius**\ (\ )

The grid's radius in 3D units. The grid's opacity will fade gradually as the distance from the origin increases until this `radius` is reached.


----





- |void| **set_zero_y**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_zero_y**\ (\ )

If `true`, the grid's points will all be on the same Y coordinate (*local* Y = 0). If `false`, the points' original Y coordinate is preserved.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [AnimationMixer](class_animationmixer.md) · [NodePath](class_nodepath.md) · [float](class_float.md) · [Color](class_color.md) · [bool](class_bool.md)
