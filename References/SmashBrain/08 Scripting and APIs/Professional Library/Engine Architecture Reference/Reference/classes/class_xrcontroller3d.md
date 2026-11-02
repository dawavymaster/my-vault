---
title: "Godot 4.7 - XRController3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrcontroller3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrcontroller3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrcontroller3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XRController3D


**Inherits:** [XRNode3D](class_xrnode3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A 3D node representing a spatially-tracked controller.



## Description


This is a helper 3D node that is linked to the tracking of controllers. It also offers several handy passthroughs to the state of buttons and such on the controllers.

Controllers are linked by their ID. You can create controller nodes before the controllers are available. If your game always uses two controllers (one for each hand), you can predefine the controllers with ID 1 and 2; they will become active as soon as the controllers are identified. If you expect additional controllers to be used, you should react to the signals and add XRController3D nodes to your scene.

The position of the controller node is automatically updated by the [XRServer](class_xrserver.md). This makes this node ideal to add child nodes to visualize the controller.

The current [XRInterface](class_xrinterface.md) defines the names of inputs. In the case of OpenXR, these are the names of actions in the current action set from the OpenXR action map.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Methods




```text
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                | :ref:`get_float<class_XRController3D_method_get_float>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                 |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                            | :ref:`get_input<class_XRController3D_method_get_input>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                 |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TrackerHand<enum_XRPositionalTracker_TrackerHand>` | :ref:`get_tracker_hand<class_XRController3D_method_get_tracker_hand>`\ (\ ) |const|                                               |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                            | :ref:`get_vector2<class_XRController3D_method_get_vector2>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|             |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                  | :ref:`is_button_pressed<class_XRController3D_method_is_button_pressed>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const| |
+----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**button_pressed**\ (\ action_name\: [String](class_string.md)\ ) `🔗`

Emitted when a button on this controller is pressed.


----



**button_released**\ (\ action_name\: [String](class_string.md)\ ) `🔗`

Emitted when a button on this controller is released.


----



**input_float_changed**\ (\ action_name\: [String](class_string.md), value\: [float](class_float.md)\ ) `🔗`

Emitted when a trigger or similar input on this controller changes value.


----



**input_vector2_changed**\ (\ action_name\: [String](class_string.md), value\: [Vector2](class_vector2.md)\ ) `🔗`

Emitted when a thumbstick or thumbpad on this controller is moved.


----



**profile_changed**\ (\ role\: [String](class_string.md)\ ) `🔗`

Emitted when the interaction profile on this controller is changed.


----



## Method Descriptions





Returns a numeric value for the input with the given `name`. This is used for triggers and grip sensors.

**Note:** The current [XRInterface](class_xrinterface.md) defines the `name` for each input. In the case of OpenXR, these are the names of actions in the current action set.


----




Returns a [Variant](class_variant.md) for the input with the given `name`. This works for any input type, the variant will be typed according to the actions configuration.

**Note:** The current [XRInterface](class_xrinterface.md) defines the `name` for each input. In the case of OpenXR, these are the names of actions in the current action set.


----




Returns the hand holding this controller, if known.


----




Returns a [Vector2](class_vector2.md) for the input with the given `name`. This is used for thumbsticks and thumbpads found on many controllers.

**Note:** The current [XRInterface](class_xrinterface.md) defines the `name` for each input. In the case of OpenXR, these are the names of actions in the current action set.


----




Returns `true` if the button with the given `name` is pressed.

**Note:** The current [XRInterface](class_xrinterface.md) defines the `name` for each input. In the case of OpenXR, these are the names of actions in the current action set.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [XRNode3D](class_xrnode3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [XRServer](class_xrserver.md) · [XRInterface](class_xrinterface.md) · [float](class_float.md) · [StringName](class_stringname.md) · [Variant](class_variant.md) · [XRPositionalTracker](class_xrpositionaltracker.md) · [Vector2](class_vector2.md) · [bool](class_bool.md) · [String](class_string.md)
