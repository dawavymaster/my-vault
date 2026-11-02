---
title: MDN — Web Audio API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3faf1be2479407cb65f5542298bf79af58fd6fc6d6a952f95de07208b4bb32ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2578
---

# MDN — Web Audio API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Dynamic scripting with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting--fd7e44438f.md) · [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioContext: createMediaStreamTrackSource() method](Web-API-AudioContext-createMediaStreamTrackSource--6bc06b43f2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_audio_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_audio_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.AudioContext`

## Reference text

[MDN DefaultAPISidebar — Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API)

The Web Audio API provides a powerful and versatile system for controlling audio on the Web, allowing developers to choose audio sources, add effects to audio, create audio visualizations, apply spatial effects (such as panning) and much more.

## Web audio concepts and usage

The Web Audio API involves handling audio operations inside an **audio context**, and has been designed to allow **modular routing**. Basic audio operations are performed with **audio nodes**, which are linked together to form an **audio routing graph**. Several sources — with different types of channel layout — are supported even within a single context. This modular design provides the flexibility to create complex audio functions with dynamic effects.

Audio nodes are linked into chains and simple webs by their inputs and outputs. They typically start with one or more sources. Sources provide arrays of samples — measurements of the audio signal's amplitude at successive moments in time — often tens of thousands per second. These could be either computed mathematically (such as [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md)), or they can be recordings from sound/video files (like [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) and [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md)) and audio streams ([MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md)). In fact, sound files are just recordings of sound intensities themselves, which come in from microphones or electric instruments, and get mixed down into a single, complicated wave.

Outputs of these nodes could be linked to inputs of others, which mix or modify these streams of sound samples into different streams. A common modification is multiplying the samples by a value to make them louder or quieter (as is the case with [GainNode](Web-API-GainNode--2168985175.md)). Once the sound has been sufficiently processed for the intended effect, it can be linked to the input of a destination ([BaseAudioContext.destination](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/destination)), which sends the sound to the speakers or headphones. This last connection is only necessary if the user is supposed to hear the audio.

A simple, typical workflow for web audio would look something like this:

1. Create audio context
2. Inside the context, create sources — such as `<audio>`, oscillator, stream
3. Create effects nodes, such as reverb, biquad filter, panner, compressor
4. Choose final destination of audio, for example your system speakers
5. Connect the sources up to the effects, and the effects to the destination.

[Source image: A simple box diagram with an outer box labeled Audio context, and three inner boxes labeled Sources, Effects and Destination. The three inner boxes have arrows between them pointing from left to right, indicating the flow of audio information.](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/audio-context_.png)

Timing is controlled with high precision and low latency, allowing developers to write code that responds accurately to events and is able to target specific samples, even at a high sample rate. So applications such as drum machines and sequencers are well within reach.

The Web Audio API also allows us to control how audio is _spatialized_. Using a system based on a _source-listener model_, it allows control of the _panning model_ and deals with _distance-induced attenuation_ induced by a moving source (or moving listener).

> [!NOTE]
> You can read about the theory of the Web Audio API in a lot more detail in our article [Basic concepts behind Web Audio API](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md).

## Web Audio API target audience

The Web Audio API can seem intimidating to those that aren't familiar with audio or music terms, and as it incorporates a great deal of functionality it can prove difficult to get started if you are a developer.

It can be used to incorporate audio into your website or application, by [providing atmosphere like futurelibrary.no](https://www.futurelibrary.no/), or [auditory feedback on forms](https://css-tricks.com/form-validation-web-audio/). However, it can also be used to create _advanced_ interactive instruments. With that in mind, it is suitable for both developers and musicians alike.

We have a [simple introductory tutorial](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) for those that are familiar with programming but need a good introduction to some of the terms and structure of the API.

There's also a [Basic Concepts Behind Web Audio API](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) article, to help you understand the way digital audio works, specifically in the realm of the API. This also includes a good introduction to some of the concepts the API is built upon.

Learning coding is like playing cards — you learn the rules, then you play, then you go back and learn the rules again, then you play again. So if some of the theory doesn't quite fit after the first tutorial and article, there's an [advanced tutorial](Web-API-Web_Audio_API-Advanced_techniques--07a13d35e2.md) which extends the first one to help you practice what you've learned, and apply some more advanced techniques to build up a step sequencer.

We also have other tutorials and comprehensive reference material available that covers all features of the API. See the sidebar on this page for more.

If you are more familiar with the musical side of things, are familiar with music theory concepts, want to start building instruments, then you can go ahead and start building things with the advanced tutorial and others as a guide (the above-linked tutorial covers scheduling notes, creating bespoke oscillators and envelopes, as well as an LFO among other things.)

If you aren't familiar with the programming basics, you might want to consult some beginner's JavaScript tutorials first and then come back here — see our [Beginner's JavaScript learning module](../learn_web_development/Learn_web_development-Core-Scripting--fd7e44438f.md) for a great place to begin.

## Web Audio API interfaces

The Web Audio API has a number of interfaces and associated events, which we have split up into nine categories of functionality.

### General audio graph definition

General containers and definitions that shape audio graphs in Web Audio API usage.

- [AudioContext](Web-API-AudioContext--93abcf6983.md)
  - : The **`AudioContext`** interface represents an audio-processing graph built from audio modules linked together, each represented by an [AudioNode](Web-API-AudioNode--a6e726fdda.md). An audio context controls the creation of the nodes it contains and the execution of the audio processing, or decoding. You need to create an `AudioContext` before you do anything else, as everything happens inside a context.
- [AudioNode](Web-API-AudioNode--a6e726fdda.md)
  - : The **`AudioNode`** interface represents an audio-processing module like an _audio source_ (e.g., an HTML [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element), _audio destination_, _intermediate processing module_ (e.g., a filter like [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md), or _volume control_ like [GainNode](Web-API-GainNode--2168985175.md)).
- [AudioParam](Web-API-AudioParam--969f837bc1.md)
  - : The **`AudioParam`** interface represents an audio-related parameter, like one of an [AudioNode](Web-API-AudioNode--a6e726fdda.md). It can be set to a specific value or a change in value, and can be scheduled to happen at a specific time and following a specific pattern.
- [AudioParamMap](Web-API-AudioParamMap--522107fd84.md)
  - : Provides a map-like interface to a group of [AudioParam](Web-API-AudioParam--969f837bc1.md) interfaces, which means it provides the methods `forEach()`, `get()`, `has()`, `keys()`, and `values()`, as well as a `size` property.
- [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md)
  - : The **`BaseAudioContext`** interface acts as a base definition for online and offline audio-processing graphs, as represented by [AudioContext](Web-API-AudioContext--93abcf6983.md) and [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md) respectively. You wouldn't use `BaseAudioContext` directly — you'd use its features via one of these two inheriting interfaces.
- The [ended](Web-API-AudioScheduledSourceNode-ended_event--9062f5a326.md) event
  - : The `ended` event is fired when playback has stopped because the end of the media was reached.

### Defining audio sources

Interfaces that define audio sources for use in the Web Audio API.

- [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)
  - : The **`AudioScheduledSourceNode`** is a parent interface for several types of audio source node interfaces. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md).
- [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md)
  - : The **`OscillatorNode`** interface represents a periodic waveform, which can be sine, square, sawtooth, triangle, or custom. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) audio-processing module that causes a given _frequency_ of wave to be created.
- [AudioBuffer](Web-API-AudioBuffer--820829ed03.md)
  - : The **`AudioBuffer`** interface represents a short audio asset residing in memory, created from an audio file using the [BaseAudioContext.decodeAudioData](Web-API-BaseAudioContext-decodeAudioData--793373dbaa.md) method, or created with raw data using [BaseAudioContext.createBuffer](Web-API-BaseAudioContext-createBuffer--4c5f9acb24.md). Once decoded into this form, the audio can then be put into an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md).
- [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md)
  - : The **`AudioBufferSourceNode`** interface represents an audio source consisting of in-memory audio data, stored in an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md). It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that acts as an audio source.
- [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md)
  - : The **`MediaElementAudioSourceNode`** interface represents an audio source consisting of an HTML [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that acts as an audio source.
- [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md)
  - : The **`MediaStreamAudioSourceNode`** interface represents an audio source consisting of a [MediaStream](Web-API-MediaStream--61019d13ad.md) (such as a webcam, microphone, or a stream being sent from a remote computer). If multiple audio tracks are present on the stream, the track whose [id](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/id) comes first lexicographically (alphabetically) is used. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that acts as an audio source.
- [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md)
  - : A node of type [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md) represents an audio source whose data comes from a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md). When creating the node using the [createMediaStreamTrackSource()](Web-API-AudioContext-createMediaStreamTrackSource--6bc06b43f2.md) method to create the node, you specify which track to use. This provides more control than `MediaStreamAudioSourceNode`.

### Defining audio effects filters

Interfaces for defining effects that you want to apply to your audio sources.

- [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md)
  - : The **`BiquadFilterNode`** interface represents a simple low-order filter. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that can represent different kinds of filters, tone control devices, or graphic equalizers. A `BiquadFilterNode` always has exactly one input and one output.
- [ConvolverNode](Web-API-ConvolverNode--75c87d3947.md)
  - : The **`ConvolverNode`** interface is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that performs a Linear Convolution on a given [AudioBuffer](Web-API-AudioBuffer--820829ed03.md), and is often used to achieve a reverb effect.
- [DelayNode](Web-API-DelayNode--47cd795a4f.md)
  - : The **`DelayNode`** interface represents a [delay-line](https://en.wikipedia.org/wiki/Digital_delay_line); an [AudioNode](Web-API-AudioNode--a6e726fdda.md) audio-processing module that causes a delay between the arrival of an input data and its propagation to the output.
- [DynamicsCompressorNode](Web-API-DynamicsCompressorNode--dd67f82b08.md)
  - : The **`DynamicsCompressorNode`** interface provides a compression effect, which lowers the volume of the loudest parts of the signal in order to help prevent clipping and distortion that can occur when multiple sounds are played and multiplexed together at once.
- [GainNode](Web-API-GainNode--2168985175.md)
  - : The **`GainNode`** interface represents a change in volume. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) audio-processing module that causes a given _gain_ to be applied to the input data before its propagation to the output.
- [WaveShaperNode](Web-API-WaveShaperNode--84212a7e23.md)
  - : The **`WaveShaperNode`** interface represents a non-linear distorter. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that use a curve to apply a waveshaping distortion to the signal. Beside obvious distortion effects, it is often used to add a warm feeling to the signal.
- [PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md)
  - : Describes a periodic waveform that can be used to shape the output of an [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md).
- [IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md)
  - : Implements a general [infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) (IIR) filter; this type of filter can be used to implement tone-control devices and graphic equalizers as well.

### Defining audio destinations

Once you are done processing your audio, these interfaces define where to output it.

- [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md)
  - : The **`AudioDestinationNode`** interface represents the end destination of an audio source in a given context — usually the speakers of your device.
- [MediaStreamAudioDestinationNode](Web-API-MediaStreamAudioDestinationNode--d58a9fd320.md)
  - : The **`MediaStreamAudioDestinationNode`** interface represents an audio destination consisting of a [WebRTC](Web-API-WebRTC_API--69874c4967.md) [MediaStream](Web-API-MediaStream--61019d13ad.md) with a single `AudioMediaStreamTrack`, which can be used in a similar way to a [MediaStream](Web-API-MediaStream--61019d13ad.md) obtained from [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md). It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that acts as an audio destination.

### Data analysis and visualization

Interfaces for extracting audio graph statistics, for the purposes of data analysis and visualization.

- [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md)
  - : Represents a node able to provide real-time frequency and time-domain analysis information.
- [AudioPlaybackStats](Web-API-AudioPlaybackStats--f4140427d6.md)
  - : Provides access to duration, underrun, and latency statistics for the associated [AudioContext](Web-API-AudioContext--93abcf6983.md). These statistics allow you to measure audio delay and glitches.

### Splitting and merging audio channels

To split and merge audio channels, you'll use these interfaces.

- [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md)
  - : The **`ChannelSplitterNode`** interface separates the different channels of an audio source out into a set of _mono_ outputs.
- [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md)
  - : The **`ChannelMergerNode`** interface reunites different mono inputs into a single output. Each input will be used to fill a channel of the output.

### Audio spatialization

These interfaces allow you to add audio spatialization panning effects to your audio sources.

- [AudioListener](Web-API-AudioListener--48ca8d9eb3.md)
  - : The **`AudioListener`** interface represents the position and orientation of the unique person listening to the audio scene used in audio spatialization.
- [PannerNode](Web-API-PannerNode--d900ac92c3.md)
  - : The **`PannerNode`** interface represents the position and behavior of an audio source signal in 3D space, allowing you to create complex panning effects.
- [StereoPannerNode](Web-API-StereoPannerNode--3f47034623.md)
  - : The **`StereoPannerNode`** interface represents a simple stereo panner node that can be used to pan an audio stream left or right.

### Audio processing in JavaScript

Using audio worklets, you can define custom audio nodes written in JavaScript or [WebAssembly](../webassembly/WebAssembly--3cc64514d3.md). Audio worklets implement the [Worklet](Web-API-Worklet--769d95ef3b.md) interface, a lightweight version of the [Worker](Web-API-Worker--631c914a06.md) interface.

- [AudioWorklet](Web-API-AudioWorklet--a1806abce5.md)
  - : The `AudioWorklet` interface is available through the [AudioContext](Web-API-AudioContext--93abcf6983.md) object's [audioWorklet](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/audioWorklet), and lets you add modules to the audio worklet to be executed off the main thread.
- [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md)
  - : The `AudioWorkletNode` interface represents an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that is embedded into an audio graph and can pass messages to the corresponding `AudioWorkletProcessor`.
- [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md)
  - : The `AudioWorkletProcessor` interface represents audio processing code running in an `AudioWorkletGlobalScope` that generates, processes, or analyzes audio directly, and can pass messages to the corresponding `AudioWorkletNode`.
- [AudioWorkletGlobalScope](Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md)
  - : The `AudioWorkletGlobalScope` interface is a `WorkletGlobalScope`-derived object representing a worker context in which an audio processing script is run; it is designed to enable the generation, processing, and analysis of audio data directly using JavaScript in a worklet thread rather than on the main thread.

#### Obsolete: script processor nodes

Before audio worklets were defined, the Web Audio API used the `ScriptProcessorNode` for JavaScript-based audio processing. Because the code runs in the main thread, they have bad performance. The `ScriptProcessorNode` is kept for historic reasons but is marked as deprecated.

- [ScriptProcessorNode](https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode) *[deprecated]*
  - : The **`ScriptProcessorNode`** interface allows the generation, processing, or analyzing of audio using JavaScript. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) audio-processing module that is linked to two buffers, one containing the current input, one containing the output. An event, implementing the [AudioProcessingEvent](https://developer.mozilla.org/en-US/docs/Web/API/AudioProcessingEvent) interface, is sent to the object each time the input buffer contains new data, and the event handler terminates when it has filled the output buffer with data.
- [audioprocess](https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode/audioprocess_event) (event) *[deprecated]*
  - : The `audioprocess` event is fired when an input buffer of a Web Audio API [ScriptProcessorNode](https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode) is ready to be processed.
- [AudioProcessingEvent](https://developer.mozilla.org/en-US/docs/Web/API/AudioProcessingEvent) *[deprecated]*
  - : The `AudioProcessingEvent` represents events that occur when a [ScriptProcessorNode](https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode) input buffer is ready to be processed.

### Offline/background audio processing

It is possible to process/render an audio graph very quickly in the background — rendering it to an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) rather than to the device's speakers — with the following.

- [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md)
  - : The **`OfflineAudioContext`** interface is an [AudioContext](Web-API-AudioContext--93abcf6983.md) interface representing an audio-processing graph built from linked together [AudioNode](Web-API-AudioNode--a6e726fdda.md)s. In contrast with a standard `AudioContext`, an `OfflineAudioContext` doesn't really render the audio but rather generates it, _as fast as it can_, in a buffer.
- [complete](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/complete_event) (event)
  - : The `complete` event is fired when the rendering of an [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md) is terminated.
- [OfflineAudioCompletionEvent](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioCompletionEvent)
  - : The `OfflineAudioCompletionEvent` represents events that occur when the processing of an [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md) is terminated. The [complete](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/complete_event) event uses this interface.

## Guides and tutorials

[MDN SubpagesWithSummaries](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API)

## Examples

You can find a number of examples at our [webaudio-examples repo](https://github.com/mdn/webaudio-examples/) on GitHub.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API)

## See also

### Tutorials/guides

- [Basic concepts behind Web Audio API](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Advanced techniques: creating sound, sequencing, timing, scheduling](Web-API-Web_Audio_API-Advanced_techniques--07a13d35e2.md)
- [Autoplay guide for media and Web Audio APIs](../web-media/Web-Media-Guides-Autoplay--d16546448c.md)
- [Using IIR filters](Web-API-Web_Audio_API-Using_IIR_filters--3dd4a0b659.md)
- [Visualizations with Web Audio API](Web-API-Web_Audio_API-Visualizations_with_Web_Audio_API--ca125d8879.md)
- [Web audio spatialization basics](Web-API-Web_Audio_API-Web_audio_spatialization_basics--cd4fc8c4e1.md)
- [Controlling multiple parameters with ConstantSourceNode](Web-API-Web_Audio_API-Controlling_multiple_parameters_with_Consta--c53e691ca9.md)
- [Mixing Positional Audio and WebGL (2012)](https://web.dev/articles/webaudio-positional-audio)
- [Developing Game Audio with the Web Audio API (2012)](https://web.dev/articles/webaudio-games)

### Libraries

- [Tone.js](https://tonejs.github.io/): a framework for creating interactive music in the browser.
- [howler.js](https://github.com/goldfire/howler.js/): a JS audio library that defaults to [Web Audio API](https://webaudio.github.io/web-audio-api/) and falls back to [HTML Audio](https://html.spec.whatwg.org/multipage/media.html#the-audio-element), as well as providing other useful features.
- [Mooog](https://github.com/mattlima/mooog): jQuery-style chaining of AudioNodes, mixer-style sends/returns, and more.
- [XSound](https://xsound.jp/): Web Audio API Library for Synthesizer, Effects, Visualization, Recording, etc.
- [OpenLang](https://github.com/chrisjohndigital/OpenLang): HTML video language lab web application using the Web Audio API to record and combine video and audio from different sources into a single file ([source on GitHub](https://github.com/chrisjohndigital/OpenLang))
- [Pts.js](https://ptsjs.org/): Simplifies web audio visualization ([guide](https://ptsjs.org/guide/sound-0800))

### Related topics

- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
- [Guide to media types and formats on the web](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)
