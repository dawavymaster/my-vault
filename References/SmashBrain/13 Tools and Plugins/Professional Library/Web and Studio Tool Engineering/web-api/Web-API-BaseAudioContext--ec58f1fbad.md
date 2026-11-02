---
title: MDN — BaseAudioContext
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: caf1db8843887e919ac9763daa1171bec942dfbf00f9331192d031ac24744f27
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 579
---

# MDN — BaseAudioContext

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioContext: close() method](Web-API-AudioContext-close--2b2cafe6b1.md) · [AudioContext: suspend() method](Web-API-AudioContext-suspend--42f2c84772.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BaseAudioContext`

## Reference text

The `BaseAudioContext` interface of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) acts as a base definition for online and offline audio-processing graphs, as represented by [AudioContext](Web-API-AudioContext--93abcf6983.md) and [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md) respectively. You wouldn't use `BaseAudioContext` directly — you'd use its features via one of these two inheriting interfaces.

A `BaseAudioContext` can be a target of events, therefore it implements the [EventTarget](Web-API-EventTarget--2559768534.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext)

## Instance properties

- [BaseAudioContext.audioWorklet](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/audioWorklet) *[read-only]* *[secure context required]*
  - : Returns the [AudioWorklet](Web-API-AudioWorklet--a1806abce5.md) object, which can be used to create and manage [AudioNode](Web-API-AudioNode--a6e726fdda.md)s in which JavaScript code implementing the [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) interface are run in the background to process audio data.
- [BaseAudioContext.currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md) *[read-only]*
  - : Returns a double representing an ever-increasing hardware time in seconds used for scheduling. It starts at `0`.
- [BaseAudioContext.destination](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/destination) *[read-only]*
  - : Returns an [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md) representing the final destination of all audio in the context. It can be thought of as the audio-rendering device.
- [BaseAudioContext.listener](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/listener) *[read-only]*
  - : Returns the [AudioListener](Web-API-AudioListener--48ca8d9eb3.md) object, used for 3D spatialization.
- [BaseAudioContext.sampleRate](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/sampleRate) *[read-only]*
  - : Returns a float representing the sample rate (in samples per second) used by all nodes in this context. The sample-rate of an [AudioContext](Web-API-AudioContext--93abcf6983.md) cannot be changed.
- [BaseAudioContext.state](Web-API-BaseAudioContext-state--08440cef50.md) *[read-only]*
  - : Returns the current state of the `AudioContext`.

## Instance methods

_Also implements methods from the interface_ [EventTarget](Web-API-EventTarget--2559768534.md).

- [BaseAudioContext.createAnalyser()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createAnalyser)
  - : Creates an [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md), which can be used to expose audio time and frequency data and for example to create data visualizations.
- [BaseAudioContext.createBiquadFilter()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createBiquadFilter)
  - : Creates a [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md), which represents a second order filter configurable as several different common filter types: high-pass, low-pass, band-pass, etc.
- [BaseAudioContext.createBuffer()](Web-API-BaseAudioContext-createBuffer--4c5f9acb24.md)
  - : Creates a new, empty [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) object, which can then be populated by data and played via an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md).
- [BaseAudioContext.createBufferSource()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createBufferSource)
  - : Creates an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md), which can be used to play and manipulate audio data contained within an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) object. [AudioBuffer](Web-API-AudioBuffer--820829ed03.md)s are created using [AudioContext.createBuffer()](Web-API-BaseAudioContext-createBuffer--4c5f9acb24.md) or returned by [AudioContext.decodeAudioData()](Web-API-BaseAudioContext-decodeAudioData--793373dbaa.md) when it successfully decodes an audio track.
- [BaseAudioContext.createConstantSource()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createConstantSource)
  - : Creates a [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md) object, which is an audio source that continuously outputs a monaural (one-channel) sound signal whose samples all have the same value.
- [BaseAudioContext.createChannelMerger()](Web-API-BaseAudioContext-createChannelMerger--4890df2816.md)
  - : Creates a [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md), which is used to combine channels from multiple audio streams into a single audio stream.
- [BaseAudioContext.createChannelSplitter()](Web-API-BaseAudioContext-createChannelSplitter--36683b2ba4.md)
  - : Creates a [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md), which is used to access the individual channels of an audio stream and process them separately.
- [BaseAudioContext.createConvolver()](Web-API-BaseAudioContext-createConvolver--877b65bb78.md)
  - : Creates a [ConvolverNode](Web-API-ConvolverNode--75c87d3947.md), which can be used to apply convolution effects to your audio graph, for example a reverberation effect.
- [BaseAudioContext.createDelay()](Web-API-BaseAudioContext-createDelay--28ab6f2ea0.md)
  - : Creates a [DelayNode](Web-API-DelayNode--47cd795a4f.md), which is used to delay the incoming audio signal by a certain amount. This node is also useful to create feedback loops in a Web Audio API graph.
- [BaseAudioContext.createDynamicsCompressor()](Web-API-BaseAudioContext-createDynamicsCompressor--88aa32a031.md)
  - : Creates a [DynamicsCompressorNode](Web-API-DynamicsCompressorNode--dd67f82b08.md), which can be used to apply acoustic compression to an audio signal.
- [BaseAudioContext.createGain()](Web-API-BaseAudioContext-createGain--658b66f61b.md)
  - : Creates a [GainNode](Web-API-GainNode--2168985175.md), which can be used to control the overall volume of the audio graph.
- [BaseAudioContext.createIIRFilter()](Web-API-BaseAudioContext-createIIRFilter--24adfee9bf.md)
  - : Creates an [IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md), which represents a second order filter configurable as several different common filter types.
- [BaseAudioContext.createOscillator()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createOscillator)
  - : Creates an [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md), a source representing a periodic waveform. It basically generates a tone.
- [BaseAudioContext.createPanner()](Web-API-BaseAudioContext-createPanner--0ff0f832e1.md)
  - : Creates a [PannerNode](Web-API-PannerNode--d900ac92c3.md), which is used to spatialize an incoming audio stream in 3D space.
- [BaseAudioContext.createPeriodicWave()](Web-API-BaseAudioContext-createPeriodicWave--75338caa9b.md)
  - : Creates a [PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md), used to define a periodic waveform that can be used to determine the output of an [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md).
- [BaseAudioContext.createScriptProcessor()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createScriptProcessor) *[deprecated]*
  - : Creates a [ScriptProcessorNode](https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode), which can be used for direct audio processing via JavaScript.
- [BaseAudioContext.createStereoPanner()](Web-API-BaseAudioContext-createStereoPanner--18ef40b457.md)
  - : Creates a [StereoPannerNode](Web-API-StereoPannerNode--3f47034623.md), which can be used to apply stereo panning to an audio source.
- [BaseAudioContext.createWaveShaper()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createWaveShaper)
  - : Creates a [WaveShaperNode](Web-API-WaveShaperNode--84212a7e23.md), which is used to implement non-linear distortion effects.
- [BaseAudioContext.decodeAudioData()](Web-API-BaseAudioContext-decodeAudioData--793373dbaa.md)
  - : Asynchronously decodes audio file data contained in an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md). In this case, the `ArrayBuffer` is usually loaded from an [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)'s `response` attribute after setting the `responseType` to `arraybuffer`. This method only works on complete files, not fragments of audio files.

## Events

- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/statechange_event)
  - : Fired when the `AudioContext`'s state changes due to the calling of one of the state change methods ([AudioContext.suspend](Web-API-AudioContext-suspend--42f2c84772.md), [AudioContext.resume](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/resume), or [AudioContext.close](Web-API-AudioContext-close--2b2cafe6b1.md)).

## Examples

```js
const audioContext = new AudioContext();

const oscillatorNode = audioContext.createOscillator();
const gainNode = audioContext.createGain();
const finish = audioContext.destination;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [AudioContext](Web-API-AudioContext--93abcf6983.md)
- [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md)
