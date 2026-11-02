---
title: "Godot 4.7 - InputMap"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_inputmap.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_inputmap.rst) · [Unmodified local source](../../Source%20Files/classes/class_inputmap.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# InputMap


**Inherits:** [Object](class_object.md)

A singleton that manages all [InputEventAction](class_inputeventaction.md)\ s.



## Description


Manages all [InputEventAction](class_inputeventaction.md) which can be created/modified from the project settings menu **Project > Project Settings > Input Map** or in code with `add_action()` and `action_add_event()`. See [Node._input()](class_node.md).



## Tutorials


- `Using InputEvent: InputMap <../tutorials/inputs/inputevent.html#inputmap>`__



## Methods




```text
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`action_add_event<class_InputMap_method_action_add_event>`\ (\ action\: :ref:`StringName<class_StringName>`, event\: :ref:`InputEvent<class_InputEvent>`\ )                                                      |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`action_erase_event<class_InputMap_method_action_erase_event>`\ (\ action\: :ref:`StringName<class_StringName>`, event\: :ref:`InputEvent<class_InputEvent>`\ )                                                  |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`action_erase_events<class_InputMap_method_action_erase_events>`\ (\ action\: :ref:`StringName<class_StringName>`\ )                                                                                             |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                        | :ref:`action_get_deadzone<class_InputMap_method_action_get_deadzone>`\ (\ action\: :ref:`StringName<class_StringName>`\ )                                                                                             |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`InputEvent<class_InputEvent>`\] | :ref:`action_get_events<class_InputMap_method_action_get_events>`\ (\ action\: :ref:`StringName<class_StringName>`\ )                                                                                                 |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`action_has_event<class_InputMap_method_action_has_event>`\ (\ action\: :ref:`StringName<class_StringName>`, event\: :ref:`InputEvent<class_InputEvent>`\ )                                                      |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`action_set_deadzone<class_InputMap_method_action_set_deadzone>`\ (\ action\: :ref:`StringName<class_StringName>`, deadzone\: :ref:`float<class_float>`\ )                                                       |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_action<class_InputMap_method_add_action>`\ (\ action\: :ref:`StringName<class_StringName>`, deadzone\: :ref:`float<class_float>` = 0.2\ )                                                                   |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`erase_action<class_InputMap_method_erase_action>`\ (\ action\: :ref:`StringName<class_StringName>`\ )                                                                                                           |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`event_is_action<class_InputMap_method_event_is_action>`\ (\ event\: :ref:`InputEvent<class_InputEvent>`, action\: :ref:`StringName<class_StringName>`, exact_match\: :ref:`bool<class_bool>` = false\ ) |const| |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                      | :ref:`get_action_description<class_InputMap_method_get_action_description>`\ (\ action\: :ref:`StringName<class_StringName>`\ ) |const|                                                                               |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`StringName<class_StringName>`\] | :ref:`get_actions<class_InputMap_method_get_actions>`\ (\ )                                                                                                                                                           |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_action<class_InputMap_method_has_action>`\ (\ action\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                       |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`load_from_project_settings<class_InputMap_method_load_from_project_settings>`\ (\ )                                                                                                                             |
+------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**project_settings_loaded**\ (\ ) `🔗`

Emitted when the [ProjectSettings](class_projectsettings.md) **InputMap** has been loaded.


----



## Method Descriptions




|void| **action_add_event**\ (\ action\: [StringName](class_stringname.md), event\: [InputEvent](class_inputevent.md)\ ) `🔗`

Adds an [InputEvent](class_inputevent.md) to an action. This [InputEvent](class_inputevent.md) will trigger the action.


----



|void| **action_erase_event**\ (\ action\: [StringName](class_stringname.md), event\: [InputEvent](class_inputevent.md)\ ) `🔗`

Removes an [InputEvent](class_inputevent.md) from an action.


----



|void| **action_erase_events**\ (\ action\: [StringName](class_stringname.md)\ ) `🔗`

Removes all events from an action.


----




Returns a deadzone value for the action.


----




Returns an array of [InputEvent](class_inputevent.md)\ s associated with a given action.

**Note:** When used in the editor (e.g. a tool script or [EditorPlugin](class_editorplugin.md)), this method will return events for the editor action. If you want to access your project's input binds from the editor, read the `input/*` settings from [ProjectSettings](class_projectsettings.md).


----




Returns `true` if the action has the given [InputEvent](class_inputevent.md) associated with it.


----



|void| **action_set_deadzone**\ (\ action\: [StringName](class_stringname.md), deadzone\: [float](class_float.md)\ ) `🔗`

Sets a deadzone value for the action.


----



|void| **add_action**\ (\ action\: [StringName](class_stringname.md), deadzone\: [float](class_float.md) = 0.2\ ) `🔗`

Adds an empty action to the **InputMap** with a configurable `deadzone`.

An [InputEvent](class_inputevent.md) can then be added to this action with `action_add_event()`.


----



|void| **erase_action**\ (\ action\: [StringName](class_stringname.md)\ ) `🔗`

Removes an action from the **InputMap**.


----




Returns `true` if the given event is part of an existing action. This method ignores keyboard modifiers if the given [InputEvent](class_inputevent.md) is not pressed (for proper release detection). See `action_has_event()` if you don't want this behavior.

If `exact_match` is `false`, it ignores additional input modifiers for [InputEventKey](class_inputeventkey.md) and [InputEventMouseButton](class_inputeventmousebutton.md) events, and the direction for [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html) events.


----




Returns the human-readable description of the given action.


----




Returns an array of all actions in the **InputMap**.


----




Returns `true` if the **InputMap** has a registered action with the given name.


----



|void| **load_from_project_settings**\ (\ ) `🔗`

Clears all [InputEventAction](class_inputeventaction.md) in the **InputMap** and load it anew from [ProjectSettings](class_projectsettings.md).

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [InputEventAction](class_inputeventaction.md) · [Node](class_node.md) · [StringName](class_stringname.md) · [InputEvent](class_inputevent.md) · [float](class_float.md) · [Array](class_array.md) · [bool](class_bool.md) · [String](class_string.md) · [ProjectSettings](class_projectsettings.md) · [EditorPlugin](class_editorplugin.md) · [InputEventKey](class_inputeventkey.md) · [InputEventMouseButton](class_inputeventmousebutton.md)
