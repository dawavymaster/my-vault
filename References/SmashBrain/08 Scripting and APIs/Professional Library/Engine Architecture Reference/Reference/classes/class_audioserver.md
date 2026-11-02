---
title: "Godot 4.7 - AudioServer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioserver.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioserver.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioserver.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioServer


**Inherits:** [Object](class_object.md)

Server interface for low-level audio access.



## Description


**AudioServer** is a low-level server interface for audio access. It is in charge of creating sample data (playable audio) as well as its playback via a voice interface.



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio Device Changer Demo](https://godotengine.org/asset-library/asset/2758)

- [Audio Microphone Record Demo](https://godotengine.org/asset-library/asset/2760)

- [Audio Spectrum Visualizer Demo](https://godotengine.org/asset-library/asset/2762)



## Properties




```text
+-----------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`int<class_int>`       | :ref:`bus_count<class_AudioServer_property_bus_count>`                       | ``1``         |
+-----------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`String<class_String>` | :ref:`input_device<class_AudioServer_property_input_device>`                 | ``"Default"`` |
+-----------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`String<class_String>` | :ref:`output_device<class_AudioServer_property_output_device>`               | ``"Default"`` |
+-----------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`   | :ref:`playback_speed_scale<class_AudioServer_property_playback_speed_scale>` | ``1.0``       |
+-----------------------------+------------------------------------------------------------------------------+---------------+
```




## Methods




```text
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`add_bus<class_AudioServer_method_add_bus>`\ (\ at_position\: :ref:`int<class_int>` = -1\ )                                                                                                 |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`add_bus_effect<class_AudioServer_method_add_bus_effect>`\ (\ bus_idx\: :ref:`int<class_int>`, effect\: :ref:`AudioEffect<class_AudioEffect>`, at_position\: :ref:`int<class_int>` = -1\ )  |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioBusLayout<class_AudioBusLayout>`           | :ref:`generate_bus_layout<class_AudioServer_method_generate_bus_layout>`\ (\ ) |const|                                                                                                           |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`get_bus_channels<class_AudioServer_method_get_bus_channels>`\ (\ bus_idx\: :ref:`int<class_int>`\ ) |const|                                                                                |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioEffect<class_AudioEffect>`                 | :ref:`get_bus_effect<class_AudioServer_method_get_bus_effect>`\ (\ bus_idx\: :ref:`int<class_int>`, effect_idx\: :ref:`int<class_int>`\ )                                                        |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`get_bus_effect_count<class_AudioServer_method_get_bus_effect_count>`\ (\ bus_idx\: :ref:`int<class_int>`\ )                                                                                |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioEffectInstance<class_AudioEffectInstance>` | :ref:`get_bus_effect_instance<class_AudioServer_method_get_bus_effect_instance>`\ (\ bus_idx\: :ref:`int<class_int>`, effect_idx\: :ref:`int<class_int>`, channel\: :ref:`int<class_int>` = 0\ ) |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`get_bus_index<class_AudioServer_method_get_bus_index>`\ (\ bus_name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                       |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                           | :ref:`get_bus_name<class_AudioServer_method_get_bus_name>`\ (\ bus_idx\: :ref:`int<class_int>`\ ) |const|                                                                                        |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_bus_peak_volume_left_db<class_AudioServer_method_get_bus_peak_volume_left_db>`\ (\ bus_idx\: :ref:`int<class_int>`, channel\: :ref:`int<class_int>`\ ) |const|                         |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_bus_peak_volume_right_db<class_AudioServer_method_get_bus_peak_volume_right_db>`\ (\ bus_idx\: :ref:`int<class_int>`, channel\: :ref:`int<class_int>`\ ) |const|                       |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`                   | :ref:`get_bus_send<class_AudioServer_method_get_bus_send>`\ (\ bus_idx\: :ref:`int<class_int>`\ ) |const|                                                                                        |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_bus_volume_db<class_AudioServer_method_get_bus_volume_db>`\ (\ bus_idx\: :ref:`int<class_int>`\ ) |const|                                                                              |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_bus_volume_linear<class_AudioServer_method_get_bus_volume_linear>`\ (\ bus_idx\: :ref:`int<class_int>`\ ) |const|                                                                      |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                           | :ref:`get_driver_name<class_AudioServer_method_get_driver_name>`\ (\ ) |const|                                                                                                                   |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`get_input_buffer_length_frames<class_AudioServer_method_get_input_buffer_length_frames>`\ (\ )                                                                                             |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`     | :ref:`get_input_device_list<class_AudioServer_method_get_input_device_list>`\ (\ )                                                                                                               |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>`   | :ref:`get_input_frames<class_AudioServer_method_get_input_frames>`\ (\ frames\: :ref:`int<class_int>`\ )                                                                                         |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`get_input_frames_available<class_AudioServer_method_get_input_frames_available>`\ (\ )                                                                                                     |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_input_mix_rate<class_AudioServer_method_get_input_mix_rate>`\ (\ ) |const|                                                                                                             |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_mix_rate<class_AudioServer_method_get_mix_rate>`\ (\ ) |const|                                                                                                                         |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`     | :ref:`get_output_device_list<class_AudioServer_method_get_output_device_list>`\ (\ )                                                                                                             |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_output_latency<class_AudioServer_method_get_output_latency>`\ (\ ) |const|                                                                                                             |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`SpeakerMode<enum_AudioServer_SpeakerMode>`      | :ref:`get_speaker_mode<class_AudioServer_method_get_speaker_mode>`\ (\ ) |const|                                                                                                                 |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_time_since_last_mix<class_AudioServer_method_get_time_since_last_mix>`\ (\ ) |const|                                                                                                   |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_time_to_next_mix<class_AudioServer_method_get_time_to_next_mix>`\ (\ ) |const|                                                                                                         |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_bus_bypassing_effects<class_AudioServer_method_is_bus_bypassing_effects>`\ (\ bus_idx\: :ref:`int<class_int>`\ ) |const|                                                                |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_bus_effect_enabled<class_AudioServer_method_is_bus_effect_enabled>`\ (\ bus_idx\: :ref:`int<class_int>`, effect_idx\: :ref:`int<class_int>`\ ) |const|                                  |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_bus_mute<class_AudioServer_method_is_bus_mute>`\ (\ bus_idx\: :ref:`int<class_int>`\ ) |const|                                                                                          |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_bus_solo<class_AudioServer_method_is_bus_solo>`\ (\ bus_idx\: :ref:`int<class_int>`\ ) |const|                                                                                          |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_stream_registered_as_sample<class_AudioServer_method_is_stream_registered_as_sample>`\ (\ stream\: :ref:`AudioStream<class_AudioStream>`\ )                                             |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`lock<class_AudioServer_method_lock>`\ (\ )                                                                                                                                                 |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`move_bus<class_AudioServer_method_move_bus>`\ (\ index\: :ref:`int<class_int>`, to_index\: :ref:`int<class_int>`\ )                                                                        |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`register_stream_as_sample<class_AudioServer_method_register_stream_as_sample>`\ (\ stream\: :ref:`AudioStream<class_AudioStream>`\ )                                                       |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`remove_bus<class_AudioServer_method_remove_bus>`\ (\ index\: :ref:`int<class_int>`\ )                                                                                                      |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`remove_bus_effect<class_AudioServer_method_remove_bus_effect>`\ (\ bus_idx\: :ref:`int<class_int>`, effect_idx\: :ref:`int<class_int>`\ )                                                  |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_bus_bypass_effects<class_AudioServer_method_set_bus_bypass_effects>`\ (\ bus_idx\: :ref:`int<class_int>`, enable\: :ref:`bool<class_bool>`\ )                                          |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_bus_effect_enabled<class_AudioServer_method_set_bus_effect_enabled>`\ (\ bus_idx\: :ref:`int<class_int>`, effect_idx\: :ref:`int<class_int>`, enabled\: :ref:`bool<class_bool>`\ )     |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_bus_layout<class_AudioServer_method_set_bus_layout>`\ (\ bus_layout\: :ref:`AudioBusLayout<class_AudioBusLayout>`\ )                                                                   |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_bus_mute<class_AudioServer_method_set_bus_mute>`\ (\ bus_idx\: :ref:`int<class_int>`, enable\: :ref:`bool<class_bool>`\ )                                                              |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_bus_name<class_AudioServer_method_set_bus_name>`\ (\ bus_idx\: :ref:`int<class_int>`, name\: :ref:`String<class_String>`\ )                                                            |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_bus_send<class_AudioServer_method_set_bus_send>`\ (\ bus_idx\: :ref:`int<class_int>`, send\: :ref:`StringName<class_StringName>`\ )                                                    |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_bus_solo<class_AudioServer_method_set_bus_solo>`\ (\ bus_idx\: :ref:`int<class_int>`, enable\: :ref:`bool<class_bool>`\ )                                                              |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_bus_volume_db<class_AudioServer_method_set_bus_volume_db>`\ (\ bus_idx\: :ref:`int<class_int>`, volume_db\: :ref:`float<class_float>`\ )                                               |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_bus_volume_linear<class_AudioServer_method_set_bus_volume_linear>`\ (\ bus_idx\: :ref:`int<class_int>`, volume_linear\: :ref:`float<class_float>`\ )                                   |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_enable_tagging_used_audio_streams<class_AudioServer_method_set_enable_tagging_used_audio_streams>`\ (\ enable\: :ref:`bool<class_bool>`\ )                                             |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                 | :ref:`set_input_device_active<class_AudioServer_method_set_input_device_active>`\ (\ active\: :ref:`bool<class_bool>`\ )                                                                         |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`swap_bus_effects<class_AudioServer_method_swap_bus_effects>`\ (\ bus_idx\: :ref:`int<class_int>`, effect_idx\: :ref:`int<class_int>`, by_effect_idx\: :ref:`int<class_int>`\ )             |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`unlock<class_AudioServer_method_unlock>`\ (\ )                                                                                                                                             |
+-------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**bus_layout_changed**\ (\ ) `🔗`

Emitted when an audio bus is added, deleted, or moved.


----



**bus_renamed**\ (\ bus_index\: [int](class_int.md), old_name\: [StringName](class_stringname.md), new_name\: [StringName](class_stringname.md)\ ) `🔗`

Emitted when the audio bus at `bus_index` is renamed from `old_name` to `new_name`.


----



## Enumerations




enum **SpeakerMode**: `🔗`




Two or fewer speakers were detected.




A 3.1 channel surround setup was detected.




A 5.1 channel surround setup was detected.




A 7.1 channel surround setup was detected.


----



enum **PlaybackType**: `🔗`




**Experimental:** This constant may be changed or removed in future versions.

The playback will be considered of the type declared at [ProjectSettings.audio/general/default_playback_type](class_projectsettings.md).




**Experimental:** This constant may be changed or removed in future versions.

Force the playback to be considered as a stream.




**Experimental:** This constant may be changed or removed in future versions.

Force the playback to be considered as a sample. This can provide lower latency and more stable playback (with less risk of audio crackling), at the cost of having less flexibility.

**Note:** Only currently supported on the web platform.

**Note:** [AudioEffect](class_audioeffect.md)\ s are not supported when playback is considered as a sample.




**Experimental:** This constant may be changed or removed in future versions.

Represents the size of the `PlaybackType` enum.


----



## Property Descriptions






- |void| **set_bus_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bus_count**\ (\ )

Number of available audio buses.


----





- |void| **set_input_device**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_input_device**\ (\ )

Name of the current device for audio input (see `get_input_device_list()`). On systems with multiple audio inputs (such as analog, USB and HDMI audio), this can be used to select the audio input device. The value `"Default"` will record audio on the system-wide default audio input. If an invalid device name is set, the value will be reverted back to `"Default"`.

**Note:** [ProjectSettings.audio/driver/enable_input](class_projectsettings.md) must be `true` for audio input to work. See also that setting's description for caveats related to permissions and operating system privacy settings.


----





- |void| **set_output_device**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_output_device**\ (\ )

Name of the current device for audio output (see `get_output_device_list()`). On systems with multiple audio outputs (such as analog, USB and HDMI audio), this can be used to select the audio output device. The value `"Default"` will play audio on the system-wide default audio output. If an invalid device name is set, the value will be reverted back to `"Default"`.


----





- |void| **set_playback_speed_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_playback_speed_scale**\ (\ )

Scales the rate at which audio is played (i.e. setting it to `0.5` will make the audio be played at half its speed). See also [Engine.time_scale](class_engine.md) to affect the general simulation speed, which is independent from `playback_speed_scale`.


----



## Method Descriptions




|void| **add_bus**\ (\ at_position\: [int](class_int.md) = -1\ ) `🔗`

Adds a bus at `at_position`.


----



|void| **add_bus_effect**\ (\ bus_idx\: [int](class_int.md), effect\: [AudioEffect](class_audioeffect.md), at_position\: [int](class_int.md) = -1\ ) `🔗`

Adds an [AudioEffect](class_audioeffect.md) effect to the bus `bus_idx` at `at_position`.


----




Generates an [AudioBusLayout](https://docs.godotengine.org/en/4.7/classes/class_audiobuslayout.html) using the available buses and effects.


----




Returns the number of channels of the bus at index `bus_idx`.


----




Returns the [AudioEffect](class_audioeffect.md) at position `effect_idx` in bus `bus_idx`.


----




Returns the number of effects on the bus at `bus_idx`.


----




Returns the [AudioEffectInstance](https://docs.godotengine.org/en/4.7/classes/class_audioeffectinstance.html) assigned to the given bus and effect indices (and optionally channel).


----




Returns the index of the bus with the name `bus_name`. Returns `-1` if no bus with the specified name exist.


----




Returns the name of the bus with the index `bus_idx`.


----




Returns the peak volume of the left speaker at bus index `bus_idx` and channel index `channel`.


----




Returns the peak volume of the right speaker at bus index `bus_idx` and channel index `channel`.


----




Returns the name of the bus that the bus at index `bus_idx` sends to.


----




Returns the volume of the bus at index `bus_idx` in dB.


----




Returns the volume of the bus at index `bus_idx` as a linear value.

**Note:** The returned value is equivalent to the result of [@GlobalScope.db_to_linear()](class_@globalscope.md) on the result of `get_bus_volume_db()`.


----




Returns the name of the current audio driver. The default usually depends on the operating system, but may be overridden via the `--audio-driver` [command line argument](../tutorials/editor/command_line_tutorial.md). `--headless` also automatically sets the audio driver to `Dummy`. See also [ProjectSettings.audio/driver/driver](class_projectsettings.md).


----




**Experimental:** This method may be changed or removed in future versions.

Returns the absolute size of the microphone input buffer. This is set to a multiple of the audio latency and can be used to estimate the minimum rate at which the frames need to be fetched.


----




Returns the names of all audio input devices detected on the system.

**Note:** [ProjectSettings.audio/driver/enable_input](class_projectsettings.md) must be `true` for audio input to work. See also that setting's description for caveats related to permissions and operating system privacy settings.


----




**Experimental:** This method may be changed or removed in future versions.

Returns a [PackedVector2Array](class_packedvector2array.md) containing exactly `frames` audio samples from the internal microphone buffer if available, otherwise returns an empty [PackedVector2Array](class_packedvector2array.md).

The buffer is filled at the rate of `get_input_mix_rate()` frames per second when `set_input_device_active()` has successfully been set to `true`.

The samples are signed floating-point PCM values between `-1` and `1`.


----




**Experimental:** This method may be changed or removed in future versions.

Returns the number of frames available to read using `get_input_frames()`.


----




Returns the sample rate at the input of the **AudioServer**.


----




Returns the sample rate at the output of the **AudioServer**.


----




Returns the names of all audio output devices detected on the system.


----




Returns the audio driver's effective output latency. This is based on [ProjectSettings.audio/driver/output_latency](class_projectsettings.md), but the exact returned value will differ depending on the operating system and audio driver.

**Note:** This can be expensive; it is not recommended to call `get_output_latency()` every frame.


----




Returns the speaker configuration.


----




Returns the relative time since the last mix occurred, in seconds.


----




Returns the relative time until the next mix occurs, in seconds.


----




If `true`, the bus at index `bus_idx` is bypassing effects.


----




If `true`, the effect at index `effect_idx` on the bus at index `bus_idx` is enabled.


----




If `true`, the bus at index `bus_idx` is muted.


----




If `true`, the bus at index `bus_idx` is in solo mode.


----




**Experimental:** This method may be changed or removed in future versions.

If `true`, the stream is registered as a sample. The engine will not have to register it before playing the sample.

If `false`, the stream will have to be registered before playing it. To prevent lag spikes, register the stream as sample with `register_stream_as_sample()`.


----



|void| **lock**\ (\ ) `🔗`

Locks the audio driver's main loop.

**Note:** Remember to unlock it afterwards.


----



|void| **move_bus**\ (\ index\: [int](class_int.md), to_index\: [int](class_int.md)\ ) `🔗`

Moves the bus from index `index` to index `to_index`.


----



|void| **register_stream_as_sample**\ (\ stream\: [AudioStream](class_audiostream.md)\ ) `🔗`

**Experimental:** This method may be changed or removed in future versions.

Forces the registration of a stream as a sample.

**Note:** Lag spikes may occur when calling this method, especially on single-threaded builds. It is suggested to call this method while loading assets, where the lag spike could be masked, instead of registering the sample right before it needs to be played.


----



|void| **remove_bus**\ (\ index\: [int](class_int.md)\ ) `🔗`

Removes the bus at index `index`.


----



|void| **remove_bus_effect**\ (\ bus_idx\: [int](class_int.md), effect_idx\: [int](class_int.md)\ ) `🔗`

Removes the effect at index `effect_idx` from the bus at index `bus_idx`.


----



|void| **set_bus_bypass_effects**\ (\ bus_idx\: [int](class_int.md), enable\: [bool](class_bool.md)\ ) `🔗`

If `true`, the bus at index `bus_idx` is bypassing effects.


----



|void| **set_bus_effect_enabled**\ (\ bus_idx\: [int](class_int.md), effect_idx\: [int](class_int.md), enabled\: [bool](class_bool.md)\ ) `🔗`

If `true`, the effect at index `effect_idx` on the bus at index `bus_idx` is enabled.


----



|void| **set_bus_layout**\ (\ bus_layout\: [AudioBusLayout](https://docs.godotengine.org/en/4.7/classes/class_audiobuslayout.html)\ ) `🔗`

Overwrites the currently used [AudioBusLayout](https://docs.godotengine.org/en/4.7/classes/class_audiobuslayout.html).


----



|void| **set_bus_mute**\ (\ bus_idx\: [int](class_int.md), enable\: [bool](class_bool.md)\ ) `🔗`

If `true`, the bus at index `bus_idx` is muted.


----



|void| **set_bus_name**\ (\ bus_idx\: [int](class_int.md), name\: [String](class_string.md)\ ) `🔗`

Sets the name of the bus at index `bus_idx` to `name`.


----



|void| **set_bus_send**\ (\ bus_idx\: [int](class_int.md), send\: [StringName](class_stringname.md)\ ) `🔗`

Connects the output of the bus at `bus_idx` to the bus named `send`.


----



|void| **set_bus_solo**\ (\ bus_idx\: [int](class_int.md), enable\: [bool](class_bool.md)\ ) `🔗`

If `true`, the bus at index `bus_idx` is in solo mode.


----



|void| **set_bus_volume_db**\ (\ bus_idx\: [int](class_int.md), volume_db\: [float](class_float.md)\ ) `🔗`

Sets the volume in decibels of the bus at index `bus_idx` to `volume_db`.


----



|void| **set_bus_volume_linear**\ (\ bus_idx\: [int](class_int.md), volume_linear\: [float](class_float.md)\ ) `🔗`

Sets the volume as a linear value of the bus at index `bus_idx` to `volume_linear`.

**Note:** Using this method is equivalent to calling `set_bus_volume_db()` with the result of [@GlobalScope.linear_to_db()](class_@globalscope.md) on a value.


----



|void| **set_enable_tagging_used_audio_streams**\ (\ enable\: [bool](class_bool.md)\ ) `🔗`

If set to `true`, all instances of [AudioStreamPlayback](class_audiostreamplayback.md) will call [AudioStreamPlayback._tag_used_streams()](class_audiostreamplayback.md) every mix step.

**Note:** This is enabled by default in the editor, as it is used by editor plugins for the audio stream previews.


----




**Experimental:** This method may be changed or removed in future versions.

If `active` is `true`, starts the microphone input stream specified by `input_device` or returns an error if it failed.

If `active` is `false`, stops the input stream if it is running.


----



|void| **swap_bus_effects**\ (\ bus_idx\: [int](class_int.md), effect_idx\: [int](class_int.md), by_effect_idx\: [int](class_int.md)\ ) `🔗`

Swaps the position of two effects in bus `bus_idx`.


----



|void| **unlock**\ (\ ) `🔗`

Unlocks the audio driver's main loop. (After locking it, you should always unlock it.)

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [int](class_int.md) · [String](class_string.md) · [float](class_float.md) · [AudioEffect](class_audioeffect.md) · [StringName](class_stringname.md) · [PackedStringArray](class_packedstringarray.md) · [PackedVector2Array](class_packedvector2array.md) · [bool](class_bool.md) · [AudioStream](class_audiostream.md) · [@GlobalScope](class_@globalscope.md) · [ProjectSettings](class_projectsettings.md) · [Engine](class_engine.md) · [AudioStreamPlayback](class_audiostreamplayback.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Command line tutorial](../tutorials/editor/command_line_tutorial.md)
