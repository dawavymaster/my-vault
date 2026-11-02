---
title: "Godot 4.7 - AudioStreamGenerator"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamgenerator.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamgenerator.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamgenerator.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamGenerator


**Inherits:** [AudioStream](class_audiostream.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

An audio stream with utilities for procedural sound generation.



## Description


**AudioStreamGenerator** is a type of audio stream that does not play back sounds on its own; instead, it expects a script to generate audio data for it. See also [AudioStreamGeneratorPlayback](class_audiostreamgeneratorplayback.md).

Here's a sample on how to use it to generate a sine wave:




```gdscript
var playback # Will hold the AudioStreamGeneratorPlayback.
@onready var sample_hz = $AudioStreamPlayer.stream.mix_rate
var pulse_hz = 440.0 # The frequency of the sound wave.
var phase = 0.0

func _ready():
    $AudioStreamPlayer.play()
    playback = $AudioStreamPlayer.get_stream_playback()
    fill_buffer()

func fill_buffer():
    var increment = pulse_hz / sample_hz
    var frames_available = playback.get_frames_available()

    for i in range(frames_available):
        playback.push_frame(Vector2.ONE * sin(phase * TAU))
        phase = fmod(phase + increment, 1.0)
```


```csharp
[Export] public AudioStreamPlayer Player { get; set; }

private AudioStreamGeneratorPlayback _playback; // Will hold the AudioStreamGeneratorPlayback.
private float _sampleHz;
private float _pulseHz = 440.0f; // The frequency of the sound wave.
private double phase = 0.0;

public override void _Ready()
{
    if (Player.Stream is AudioStreamGenerator generator) // Type as a generator to access MixRate.
    {
        _sampleHz = generator.MixRate;
        Player.Play();
        _playback = (AudioStreamGeneratorPlayback)Player.GetStreamPlayback();
        FillBuffer();
    }
}

public void FillBuffer()
{
    float increment = _pulseHz / _sampleHz;
    int framesAvailable = _playback.GetFramesAvailable();

    for (int i = 0; i < framesAvailable; i++)
    {
        _playback.PushFrame(Vector2.One * (float)Mathf.Sin(phase * Mathf.Tau));
        phase = Mathf.PosMod(phase + increment, 1.0);
    }
}
```

In the example above, the "AudioStreamPlayer" node must use an **AudioStreamGenerator** as its stream. The `fill_buffer` function provides audio data for approximating a sine wave.

See also [AudioEffectSpectrumAnalyzer](class_audioeffectspectrumanalyzer.md) for performing real-time audio spectrum analysis.

**Note:** Due to performance constraints, this class is best used from C# or from a compiled language via GDExtension. If you still want to use this class from GDScript, consider using a lower `mix_rate` such as 11,025 Hz or 22,050 Hz.



## Tutorials


- [Audio streams](../tutorials/audio/audio_streams.md)

- [Audio Generator Demo](https://godotengine.org/asset-library/asset/2759)



## Properties




```text
+-------------------------------------------------------------------------------------------+-------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>`                                                                 | :ref:`buffer_length<class_AudioStreamGenerator_property_buffer_length>` | ``0.5``     |
+-------------------------------------------------------------------------------------------+-------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>`                                                                 | :ref:`mix_rate<class_AudioStreamGenerator_property_mix_rate>`           | ``44100.0`` |
+-------------------------------------------------------------------------------------------+-------------------------------------------------------------------------+-------------+
| :ref:`AudioStreamGeneratorMixRate<enum_AudioStreamGenerator_AudioStreamGeneratorMixRate>` | :ref:`mix_rate_mode<class_AudioStreamGenerator_property_mix_rate_mode>` | ``2``       |
+-------------------------------------------------------------------------------------------+-------------------------------------------------------------------------+-------------+
```



----



## Enumerations




enum **AudioStreamGeneratorMixRate**: `🔗`




Current [AudioServer](class_audioserver.md) output mixing rate.




Current [AudioServer](class_audioserver.md) input mixing rate.




Custom mixing rate, specified by `mix_rate`.




Maximum value for the mixing rate mode enum.


----



## Property Descriptions






- |void| **set_buffer_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_buffer_length**\ (\ )

The length of the buffer to generate (in seconds). Lower values result in less latency, but require the script to generate audio data faster, resulting in increased CPU usage and more risk for audio cracking if the CPU can't keep up.


----





- |void| **set_mix_rate**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_mix_rate**\ (\ )

The sample rate to use (in Hz). Higher values are more demanding for the CPU to generate, but result in better quality.

In games, common sample rates in use are `11025`, `16000`, `22050`, `32000`, `44100`, and `48000`.

According to the [Nyquist-Shannon sampling theorem](https://en.wikipedia.org/wiki/Nyquist%E2%80%93Shannon_sampling_theorem), there is no quality difference to human hearing when going past 40,000 Hz (since most humans can only hear up to ~20,000 Hz, often less). If you are generating lower-pitched sounds such as voices, lower sample rates such as `32000` or `22050` may be usable with no loss in quality.

**Note:** **AudioStreamGenerator** is not automatically resampling input data, to produce expected result `mix_rate_mode` should match the sampling rate of input data.

**Note:** If you are using [AudioEffectCapture](class_audioeffectcapture.md) as the source of your data, set `mix_rate_mode` to `MIX_RATE_INPUT` or `MIX_RATE_OUTPUT` to automatically match current [AudioServer](class_audioserver.md) mixing rate.


----





- |void| **set_mix_rate_mode**\ (\ value\: `AudioStreamGeneratorMixRate`\ )
- `AudioStreamGeneratorMixRate` **get_mix_rate_mode**\ (\ )

Mixing rate mode. If set to `MIX_RATE_CUSTOM`, `mix_rate` is used, otherwise current [AudioServer](class_audioserver.md) mixing rate is used.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioStream](class_audiostream.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioStreamGeneratorPlayback](class_audiostreamgeneratorplayback.md) · [AudioEffectSpectrumAnalyzer](class_audioeffectspectrumanalyzer.md) · [float](class_float.md) · [AudioServer](class_audioserver.md) · [AudioEffectCapture](class_audioeffectcapture.md) · [Audio streams](../tutorials/audio/audio_streams.md)
