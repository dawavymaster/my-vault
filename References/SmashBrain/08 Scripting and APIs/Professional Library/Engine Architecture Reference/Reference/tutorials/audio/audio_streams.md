---
title: "Godot 4.7 - Audio streams"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/audio/audio_streams.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: true
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

> **Upstream marks this article outdated.** Verify current behavior before using its advice.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/audio/audio_streams.rst) · [Unmodified local source](../../../Source%20Files/tutorials/audio/audio_streams.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Audio streams



## Introduction


As you might have already read in [doc_audio_buses](audio_buses.md), sound is sent to
each bus via an AudioStreamPlayer node. There are different kinds
of AudioStreamPlayers. Each one loads an AudioStream and plays it back.


## AudioStream


An audio stream is an abstract object that emits sound. The sound can come from
many places, but is most commonly loaded from the filesystem. Audio files can be
loaded as AudioStreams and placed inside an AudioStreamPlayer. You can find
information on supported formats and differences in [doc_importing_audio_samples](../assets_pipeline/importing_audio_samples.md).

There are other types of AudioStreams, such as [AudioStreamRandomizer](../../classes/class_audiostreamrandomizer.md).
This one picks a different audio stream from a list of streams each time it's played
back, and applies random pitch and volume shifting. This can be helpful for adding
variation to sounds that are played back often.


## AudioStreamPlayer



[Source image: audio_stream_player.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/audio/img/audio_stream_player.webp)


This is the standard, non-positional stream player. It can play to any bus.
In 5.1 sound setups, it can send audio to stereo mix or front speakers.

Playback Type is an experimental setting, and could change in future versions
of Godot. It exists so Web exports use Web Audio-API based samples instead of
streaming all sounds to the browser, unlike most platforms. This prevents the
audio from being garbled in single-threaded Web exports. By default, only the
Web platform will use samples. Changing this setting is not recommended, unless
you have an explicit reason to. You can change the default playback type
for the web and other platforms in the project settings under **Audio > General**
(advanced settings must be turned on to see the setting).


## AudioStreamPlayer2D



[Source image: audio_stream_2d.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/audio/img/audio_stream_2d.webp)


This is a variant of AudioStreamPlayer, but emits sound in a 2D positional
environment. When close to the left of the screen, the panning will go left.
When close to the right side, it will go right.


**Note:** 


    Area2Ds can be used to divert sound from any AudioStreamPlayer2Ds they
    contain to specific buses. This makes it possible to create buses with
    different reverb or sound qualities to handle action happening in a
    particular parts of your game world.


[Source image: audio_stream_2d_area.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/audio/img/audio_stream_2d_area.webp)



## AudioStreamPlayer3D



[Source image: audio_stream_3d.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/audio/img/audio_stream_3d.webp)


This is a variant of AudioStreamPlayer, but emits sound in a 3D positional
environment. Depending on the location of the player relative to the screen,
it can position sound in stereo, 5.1 or 7.1 depending on the chosen audio setup.

Similar to AudioStreamPlayer2D, an Area3D can divert the sound to an audio bus.


[Source image: audio_stream_3d_area.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/audio/img/audio_stream_3d_area.webp)


Unlike for 2D, the 3D version of AudioStreamPlayer has a few more advanced options:



### Reverb buses



**Warning:** 


    This feature is not supported on the web platform if the AudioStreamPlayer's
    playback mode is set to **Sample**, which is the default. It will only work if the
    playback mode is set to **Stream**, at the cost of increased latency if threads
    are not enabled.

    See [Audio playback in the Exporting for the Web documentation](../export/exporting_for_web.md)
    for details.

Godot allows for 3D audio streams that enter a specific Area3D node to send dry
and wet audio to separate buses. This is useful when you have several reverb
configurations for different types of rooms. This is done by enabling this type
of reverb in the **Reverb Bus** section of the Area3D's properties:


[Source image: audio_stream_reverb_bus.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/audio/img/audio_stream_reverb_bus.webp)


At the same time, a special bus layout is created where each Area3D receives the
reverb info from each Area3D. A Reverb effect needs to be created and configured
in each reverb bus to complete the setup for the desired effect:


[Source image: audio_stream_reverb_bus2.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/audio/img/audio_stream_reverb_bus2.webp)


The Area3D's **Reverb Bus** section also has a parameter named **Uniformity**.
Some types of rooms bounce sounds more than others (like a warehouse), so
reverberation can be heard almost uniformly across the room even though the
source may be far away. Playing around with this parameter can simulate
that effect.


### Doppler



**Warning:** 


    This feature is not supported on the web platform if the AudioStreamPlayer's
    playback mode is set to **Sample**, which is the default. It will only work if the
    playback mode is set to **Stream**, at the cost of increased latency if threads
    are not enabled.

    See [Audio playback in the Exporting for the Web documentation](../export/exporting_for_web.md)
    for details.

When the relative velocity between an emitter and listener changes, this is
perceived as an increase or decrease in the pitch of the emitted sound.
Godot can track velocity changes in the AudioStreamPlayer3D and Camera nodes.
Both nodes have this property, which must be enabled manually:


[Source image: audio_stream_doppler.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/audio/img/audio_stream_doppler.webp)


Enable it by setting it depending on how objects will be moved:
use **Idle** for objects moved using `_process`, or **Physics**
for objects moved using `_physics_process`. The tracking will
happen automatically.

Related: [Audio hub](../../../Topic%20Hubs/Audio.md) · [Library index](../../../INDEX.md) · [Audio buses](audio_buses.md) · [Importing audio samples](../assets_pipeline/importing_audio_samples.md) · [AudioStreamRandomizer](../../classes/class_audiostreamrandomizer.md) · [Exporting for the Web](../export/exporting_for_web.md)
