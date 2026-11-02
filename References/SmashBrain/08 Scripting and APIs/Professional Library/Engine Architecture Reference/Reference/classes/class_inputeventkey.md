---
title: "Godot 4.7 - InputEventKey"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_inputeventkey.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_inputeventkey.rst) · [Unmodified local source](../../Source%20Files/classes/class_inputeventkey.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# InputEventKey


**Inherits:** [InputEventWithModifiers](class_inputeventwithmodifiers.md) **<** [InputEventFromWindow](https://docs.godotengine.org/en/4.7/classes/class_inputeventfromwindow.html) **<** [InputEvent](class_inputevent.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a key on a keyboard being pressed or released.



## Description


An input event for keys on a keyboard. Supports key presses, key releases and `echo` events. It can also be received in [Node._unhandled_key_input()](class_node.md).

**Note:** Events received from the keyboard usually have all properties set. Event mappings should have only one of the `keycode`, `physical_keycode` or `unicode` set.

When events are compared, properties are checked in the following priority - `keycode`, `physical_keycode` and `unicode`. Events with the first matching value will be considered equal.



## Tutorials


- [Using InputEvent](../tutorials/inputs/inputevent.md)



## Properties




```text
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`echo<class_InputEventKey_property_echo>`                         | ``false`` |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`Key<enum_@GlobalScope_Key>`                 | :ref:`key_label<class_InputEventKey_property_key_label>`               | ``0``     |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`Key<enum_@GlobalScope_Key>`                 | :ref:`keycode<class_InputEventKey_property_keycode>`                   | ``0``     |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`KeyLocation<enum_@GlobalScope_KeyLocation>` | :ref:`location<class_InputEventKey_property_location>`                 | ``0``     |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`Key<enum_@GlobalScope_Key>`                 | :ref:`physical_keycode<class_InputEventKey_property_physical_keycode>` | ``0``     |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`pressed<class_InputEventKey_property_pressed>`                   | ``false`` |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                             | :ref:`unicode<class_InputEventKey_property_unicode>`                   | ``0``     |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
```




## Methods




```text
+-----------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`       | :ref:`as_text_key_label<class_InputEventKey_method_as_text_key_label>`\ (\ ) |const|                                     |
+-----------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`       | :ref:`as_text_keycode<class_InputEventKey_method_as_text_keycode>`\ (\ ) |const|                                         |
+-----------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`       | :ref:`as_text_location<class_InputEventKey_method_as_text_location>`\ (\ ) |const|                                       |
+-----------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`       | :ref:`as_text_physical_keycode<class_InputEventKey_method_as_text_physical_keycode>`\ (\ ) |const|                       |
+-----------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Key<enum_@GlobalScope_Key>` | :ref:`get_key_label_with_modifiers<class_InputEventKey_method_get_key_label_with_modifiers>`\ (\ ) |const|               |
+-----------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Key<enum_@GlobalScope_Key>` | :ref:`get_keycode_with_modifiers<class_InputEventKey_method_get_keycode_with_modifiers>`\ (\ ) |const|                   |
+-----------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Key<enum_@GlobalScope_Key>` | :ref:`get_physical_keycode_with_modifiers<class_InputEventKey_method_get_physical_keycode_with_modifiers>`\ (\ ) |const| |
+-----------------------------------+--------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_echo**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_echo**\ (\ )

If `true`, the key was already pressed before this event. An echo event is a repeated key event sent when the user is holding down the key.

**Note:** The rate at which echo events are sent is typically around 20 events per second (after holding down the key for roughly half a second). However, the key repeat delay/speed can be changed by the user or disabled entirely in the operating system settings. To ensure your project works correctly on all configurations, do not assume the user has a specific key repeat configuration in your project's behavior.


----





- |void| **set_key_label**\ (\ value\: [Key](class_@globalscope.md)\ )
- [Key](class_@globalscope.md) **get_key_label**\ (\ )

Represents the localized label printed on the key in the current keyboard layout, which corresponds to one of the [Key](class_@globalscope.md) constants or any valid Unicode character. Key labels are meant for key prompts.

For keyboard layouts with a single label on the key, it is equivalent to `keycode`.

To get a human-readable representation of the **InputEventKey**, use `OS.get_keycode_string(event.key_label)` where `event` is the **InputEventKey**.


```text
+-----+ +-----+
| Q   | | Q   | - "Q" - keycode
|   Й | |  ض | - "Й" and "ض" - key_label
+-----+ +-----+
```


----





- |void| **set_keycode**\ (\ value\: [Key](class_@globalscope.md)\ )
- [Key](class_@globalscope.md) **get_keycode**\ (\ )

Latin label printed on the key in the current keyboard layout, which corresponds to one of the [Key](class_@globalscope.md) constants. Key codes are meant for shortcuts expressed with a standard Latin keyboard, such as `Ctrl + S` for a "Save" shortcut.

To get a human-readable representation of the **InputEventKey**, use `OS.get_keycode_string(event.keycode)` where `event` is the **InputEventKey**.


```text
+-----+ +-----+
| Q   | | Q   | - "Q" - keycode
|   Й | |  ض | - "Й" and "ض" - key_label
+-----+ +-----+
```


----





- |void| **set_location**\ (\ value\: [KeyLocation](class_@globalscope.md)\ )
- [KeyLocation](class_@globalscope.md) **get_location**\ (\ )

Represents the location of a key which has both left and right versions, such as `Shift` or `Alt`.


----





- |void| **set_physical_keycode**\ (\ value\: [Key](class_@globalscope.md)\ )
- [Key](class_@globalscope.md) **get_physical_keycode**\ (\ )

Represents the physical location of a key on the 101/102-key US QWERTY keyboard, which corresponds to one of the [Key](class_@globalscope.md) constants. Physical key codes meant for game input, such as WASD movement, where only the location of the keys is important.

To get a human-readable representation of the **InputEventKey**, use [OS.get_keycode_string()](class_os.md) in combination with [DisplayServer.keyboard_get_keycode_from_physical()](class_displayserver.md) or [DisplayServer.keyboard_get_label_from_physical()](class_displayserver.md):




```gdscript
func _input(event):
    if event is InputEventKey:
        var keycode = DisplayServer.keyboard_get_keycode_from_physical(event.physical_keycode)
        var label = DisplayServer.keyboard_get_label_from_physical(event.physical_keycode)
        print(OS.get_keycode_string(keycode))
        print(OS.get_keycode_string(label))
```


```csharp
public override void _Input(InputEvent @event)
{
    if (@event is InputEventKey inputEventKey)
    {
        var keycode = DisplayServer.KeyboardGetKeycodeFromPhysical(inputEventKey.PhysicalKeycode);
        var label = DisplayServer.KeyboardGetLabelFromPhysical(inputEventKey.PhysicalKeycode);
        GD.Print(OS.GetKeycodeString(keycode));
        GD.Print(OS.GetKeycodeString(label));
    }
}
```


----





- |void| **set_pressed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_pressed**\ (\ )

If `true`, the key's state is pressed. If `false`, the key's state is released.


----





- |void| **set_unicode**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_unicode**\ (\ )

The key Unicode character code (when relevant), shifted by modifier keys. Unicode character codes for composite characters and complex scripts may not be available unless IME input mode is active. See [Window.set_ime_active()](class_window.md) for more information. Unicode character codes are meant for text input.

**Note:** This property is set by the engine only for a pressed event. If the event is sent by an IME or a virtual keyboard, no corresponding key released event is sent.


----



## Method Descriptions





Returns a [String](class_string.md) representation of the event's `key_label` and modifiers.


----




Returns a [String](class_string.md) representation of the event's `keycode` and modifiers.


----




Returns a [String](class_string.md) representation of the event's `location`. This will be a blank string if the event is not specific to a location.


----




Returns a [String](class_string.md) representation of the event's `physical_keycode` and modifiers.


----




Returns the localized key label combined with modifier keys such as `Shift` or `Alt`. See also [InputEventWithModifiers](class_inputeventwithmodifiers.md).

To get a human-readable representation of the **InputEventKey** with modifiers, use `OS.get_keycode_string(event.get_key_label_with_modifiers())` where `event` is the **InputEventKey**.


----




Returns the Latin keycode combined with modifier keys such as `Shift` or `Alt`. See also [InputEventWithModifiers](class_inputeventwithmodifiers.md).

To get a human-readable representation of the **InputEventKey** with modifiers, use `OS.get_keycode_string(event.get_keycode_with_modifiers())` where `event` is the **InputEventKey**.


----




Returns the physical keycode combined with modifier keys such as `Shift` or `Alt`. See also [InputEventWithModifiers](class_inputeventwithmodifiers.md).

To get a human-readable representation of the **InputEventKey** with modifiers, use `OS.get_keycode_string(event.get_physical_keycode_with_modifiers())` where `event` is the **InputEventKey**.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [InputEventWithModifiers](class_inputeventwithmodifiers.md) · [InputEvent](class_inputevent.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Node](class_node.md) · [bool](class_bool.md) · [@GlobalScope](class_@globalscope.md) · [int](class_int.md) · [String](class_string.md) · [Description](class_os.md) · [DisplayServer](class_displayserver.md) · [Window](class_window.md) · [Using InputEvent](../tutorials/inputs/inputevent.md)
