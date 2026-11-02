---
title: "Godot 4.7 - Shortcut"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_shortcut.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_shortcut.rst) · [Unmodified local source](../../Source%20Files/classes/class_shortcut.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Shortcut


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A shortcut for binding input.



## Description


Shortcuts (also known as hotkeys) are containers of [InputEvent](class_inputevent.md) resources. They are commonly used to interact with a [Control](class_control.md) element from an [InputEvent](class_inputevent.md).

One shortcut can contain multiple [InputEvent](class_inputevent.md) resources, making it possible to trigger one action with multiple different inputs.

**Example:** Capture the `Ctrl + S` shortcut using a **Shortcut** resource:




```gdscript
extends Node

var save_shortcut = Shortcut.new()
func _ready():
    var key_event = InputEventKey.new()
    key_event.keycode = KEY_S
    key_event.ctrl_pressed = true
    key_event.command_or_control_autoremap = true # Swaps Ctrl for Command on Mac.
    save_shortcut.events = [key_event]

func _input(event):
    if save_shortcut.matches_event(event) and event.is_pressed() and not event.is_echo():
        print("Save shortcut pressed!")
        get_viewport().set_input_as_handled()
```


```csharp
using Godot;

public partial class MyNode : Node
{
    private readonly Shortcut _saveShortcut = new Shortcut();

    public override void _Ready()
    {
        InputEventKey keyEvent = new InputEventKey
        {
            Keycode = Key.S,
            CtrlPressed = true,
            CommandOrControlAutoremap = true, // Swaps Ctrl for Command on Mac.
        };

        _saveShortcut.Events = [keyEvent];
    }

    public override void _Input(InputEvent @event)
    {
        if (@event is InputEventKey keyEvent &&
            _saveShortcut.MatchesEvent(@event) &&
            keyEvent.Pressed && !keyEvent.Echo)
        {
            GD.Print("Save shortcut pressed!");
            GetViewport().SetInputAsHandled();
        }
    }
}
```



## Properties




```text
+---------------------------+-----------------------------------------------+--------+
| :ref:`Array<class_Array>` | :ref:`events<class_Shortcut_property_events>` | ``[]`` |
+---------------------------+-----------------------------------------------+--------+
```




## Methods




```text
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_as_text<class_Shortcut_method_get_as_text>`\ (\ ) |const|                                                  |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`has_valid_event<class_Shortcut_method_has_valid_event>`\ (\ ) |const|                                          |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`matches_event<class_Shortcut_method_matches_event>`\ (\ event\: :ref:`InputEvent<class_InputEvent>`\ ) |const| |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_events**\ (\ value\: [Array](class_array.md)\ )
- [Array](class_array.md) **get_events**\ (\ )

The shortcut's [InputEvent](class_inputevent.md) array.

Generally the [InputEvent](class_inputevent.md) used is an [InputEventKey](class_inputeventkey.md), though it can be any [InputEvent](class_inputevent.md), including an [InputEventAction](class_inputeventaction.md).


----



## Method Descriptions





Returns the shortcut's first valid [InputEvent](class_inputevent.md) as a [String](class_string.md).


----




Returns whether `events` contains an [InputEvent](class_inputevent.md) which is valid.


----




Returns whether any [InputEvent](class_inputevent.md) in `events` equals `event`. This uses [InputEvent.is_match()](class_inputevent.md) to compare events.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [InputEvent](class_inputevent.md) · [Control](class_control.md) · [Array](class_array.md) · [String](class_string.md) · [bool](class_bool.md) · [InputEventKey](class_inputeventkey.md) · [InputEventAction](class_inputeventaction.md)
