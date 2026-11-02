---
title: "Godot 4.7 - InputEventMIDI"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_inputeventmidi.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_inputeventmidi.rst) · [Unmodified local source](../../Source%20Files/classes/class_inputeventmidi.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# InputEventMIDI


**Inherits:** [InputEvent](class_inputevent.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a MIDI message from a MIDI device, such as a musical keyboard.



## Description


InputEventMIDI stores information about messages from [MIDI](https://en.wikipedia.org/wiki/MIDI) (Musical Instrument Digital Interface) devices. These may include musical keyboards, synthesizers, and drum machines.

MIDI messages can be received over a 5-pin MIDI connector or over USB. If your device supports both be sure to check the settings in the device to see which output it is using.

By default, Godot does not detect MIDI devices. You need to call [OS.open_midi_inputs()](class_os.md), first. You can check which devices are detected with [OS.get_connected_midi_inputs()](class_os.md), and close the connection with [OS.close_midi_inputs()](class_os.md).




```gdscript
func _ready():
    OS.open_midi_inputs()
    print(OS.get_connected_midi_inputs())

func _input(input_event):
    if input_event is InputEventMIDI:
        _print_midi_info(input_event)

func _print_midi_info(midi_event):
    print(midi_event)
    print("Channel ", midi_event.channel)
    print("Message ", midi_event.message)
    print("Pitch ", midi_event.pitch)
    print("Velocity ", midi_event.velocity)
    print("Instrument ", midi_event.instrument)
    print("Pressure ", midi_event.pressure)
    print("Controller number: ", midi_event.controller_number)
    print("Controller value: ", midi_event.controller_value)
```


```csharp
public override void _Ready()
{
    OS.OpenMidiInputs();
    GD.Print(OS.GetConnectedMidiInputs());
}

public override void _Input(InputEvent inputEvent)
{
    if (inputEvent is InputEventMidi midiEvent)
    {
        PrintMIDIInfo(midiEvent);
    }
}

private void PrintMIDIInfo(InputEventMidi midiEvent)
{
    GD.Print(midiEvent);
    GD.Print($"Channel {midiEvent.Channel}");
    GD.Print($"Message {midiEvent.Message}");
    GD.Print($"Pitch {midiEvent.Pitch}");
    GD.Print($"Velocity {midiEvent.Velocity}");
    GD.Print($"Instrument {midiEvent.Instrument}");
    GD.Print($"Pressure {midiEvent.Pressure}");
    GD.Print($"Controller number: {midiEvent.ControllerNumber}");
    GD.Print($"Controller value: {midiEvent.ControllerValue}");
}
```

**Note:** Godot does not support MIDI output, so there is no way to emit MIDI messages from Godot. Only MIDI input is supported.

**Note:** On the Web platform, using MIDI input requires a browser permission to be granted first. This permission request is performed when calling [OS.open_midi_inputs()](class_os.md). MIDI input will not work until the user accepts the permission request.



## Tutorials


- [MIDI Message Status Byte List](https://www.midi.org/specifications-old/item/table-2-expanded-messages-list-status-bytes)

- [Wikipedia General MIDI Instrument List](https://en.wikipedia.org/wiki/General_MIDI#Program_change_events)

- [Wikipedia Piano Key Frequencies List](https://en.wikipedia.org/wiki/Piano_key_frequencies#List)



## Properties




```text
+---------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`                             | :ref:`channel<class_InputEventMIDI_property_channel>`                     | ``0`` |
+---------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`                             | :ref:`controller_number<class_InputEventMIDI_property_controller_number>` | ``0`` |
+---------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`                             | :ref:`controller_value<class_InputEventMIDI_property_controller_value>`   | ``0`` |
+---------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`                             | :ref:`instrument<class_InputEventMIDI_property_instrument>`               | ``0`` |
+---------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`MIDIMessage<enum_@GlobalScope_MIDIMessage>` | :ref:`message<class_InputEventMIDI_property_message>`                     | ``0`` |
+---------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`                             | :ref:`pitch<class_InputEventMIDI_property_pitch>`                         | ``0`` |
+---------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`                             | :ref:`pressure<class_InputEventMIDI_property_pressure>`                   | ``0`` |
+---------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`                             | :ref:`velocity<class_InputEventMIDI_property_velocity>`                   | ``0`` |
+---------------------------------------------------+---------------------------------------------------------------------------+-------+
```



----



## Property Descriptions






- |void| **set_channel**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_channel**\ (\ )

The MIDI channel of this message, ranging from `0` to `15`. MIDI channel `9` is reserved for percussion instruments.


----





- |void| **set_controller_number**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_controller_number**\ (\ )

The unique number of the controller, if `message` is [@GlobalScope.MIDI_MESSAGE_CONTROL_CHANGE](class_@globalscope.md), otherwise this is `0`. This value can be used to identify sliders for volume, balance, and panning, as well as switches and pedals on the MIDI device. See the [General MIDI specification](https://en.wikipedia.org/wiki/General_MIDI#Controller_events) for a small list.


----





- |void| **set_controller_value**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_controller_value**\ (\ )

The value applied to the controller. If `message` is [@GlobalScope.MIDI_MESSAGE_CONTROL_CHANGE](class_@globalscope.md), this value ranges from `0` to `127`, otherwise it is `0`. See also `controller_value`.


----





- |void| **set_instrument**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_instrument**\ (\ )

The instrument (also called *program* or *preset*) used on this MIDI message. This value ranges from `0` to `127`.

To see what each value means, refer to the [General MIDI's instrument list](https://en.wikipedia.org/wiki/General_MIDI#Program_change_events). Keep in mind that the list is off by 1 because it does not begin from 0. A value of `0` corresponds to the acoustic grand piano.


----





- |void| **set_message**\ (\ value\: [MIDIMessage](class_@globalscope.md)\ )
- [MIDIMessage](class_@globalscope.md) **get_message**\ (\ )

Represents the type of MIDI message (see the [MIDIMessage](class_@globalscope.md) enum).

For more information, see the [MIDI message status byte list chart](https://www.midi.org/specifications-old/item/table-2-expanded-messages-list-status-bytes).


----





- |void| **set_pitch**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_pitch**\ (\ )

The pitch index number of this MIDI message. This value ranges from `0` to `127`.

On a piano, the **middle C** is `60`, followed by a **C-sharp** (`61`), then a **D** (`62`), and so on. Each octave is split in offsets of 12. See the "MIDI note number" column of the [piano key frequency chart](https://en.wikipedia.org/wiki/Piano_key_frequencies) a full list.


----





- |void| **set_pressure**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_pressure**\ (\ )

The strength of the key being pressed. This value ranges from `0` to `127`.

**Note:** For many devices, this value is always `0`. Other devices such as musical keyboards may simulate pressure by changing the `velocity`, instead.


----





- |void| **set_velocity**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_velocity**\ (\ )

The velocity of the MIDI message. This value ranges from `0` to `127`. For a musical keyboard, this corresponds to how quickly the key was pressed, and is rarely above `110` in practice.

**Note:** Some MIDI devices may send a [@GlobalScope.MIDI_MESSAGE_NOTE_ON](class_@globalscope.md) message with `0` velocity and expect it to be treated the same as a [@GlobalScope.MIDI_MESSAGE_NOTE_OFF](class_@globalscope.md) message. If necessary, this can be handled with a few lines of code:


```text
func _input(event):
    if event is InputEventMIDI:
        if event.message == MIDI_MESSAGE_NOTE_ON and event.velocity > 0:
            print("Note pressed!")
```

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [InputEvent](class_inputevent.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Description](class_os.md) · [int](class_int.md) · [@GlobalScope](class_@globalscope.md)
