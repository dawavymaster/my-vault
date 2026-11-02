---
title: MDN — AudioBuffer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4fde234a2c9f845c405969d36d0dbf850a3f1e7beb128eda5ed2be7d12ed7817
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — AudioBuffer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer: AudioBuffer() constructor](Web-API-AudioBuffer-AudioBuffer--8797dd3a99.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [BaseAudioContext: createBuffer() method](Web-API-BaseAudioContext-createBuffer--4c5f9acb24.md) · [BaseAudioContext: decodeAudioData() method](Web-API-BaseAudioContext-decodeAudioData--793373dbaa.md) · [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioBuffer`

## Reference text

The **`AudioBuffer`** interface represents a short audio asset residing in memory, created from an audio file using the [AudioContext.decodeAudioData()](Web-API-BaseAudioContext-decodeAudioData--793373dbaa.md) method, or from raw data using [AudioContext.createBuffer()](Web-API-BaseAudioContext-createBuffer--4c5f9acb24.md). Once put into an AudioBuffer, the audio can then be played by being passed into an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md).

Objects of these types are designed to hold small audio snippets, typically less than 45 s. For longer sounds, objects implementing the [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) are more suitable. The buffer contains the audio signal waveform encoded as a series of amplitudes in the following format: non-interleaved IEEE754 32-bit linear PCM with a nominal range between `-1` and `+1`, that is, a 32-bit floating point buffer, with each sample between -1.0 and 1.0. If the `AudioBuffer` has multiple channels, they are stored in separate buffers.

## Constructor

- [AudioBuffer()](Web-API-AudioBuffer-AudioBuffer--8797dd3a99.md)
  - : Creates and returns a new `AudioBuffer` object instance.

## Instance properties

- [AudioBuffer.sampleRate](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/sampleRate) *[read-only]*
  - : Returns a float representing the sample rate, in samples per second, of the PCM data stored in the buffer.
- [AudioBuffer.length](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/length) *[read-only]*
  - : Returns an integer representing the length, in sample-frames, of the PCM data stored in the buffer.
- [AudioBuffer.duration](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/duration) *[read-only]*
  - : Returns a double representing the duration, in seconds, of the PCM data stored in the buffer.
- [AudioBuffer.numberOfChannels](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/numberOfChannels) *[read-only]*
  - : Returns an integer representing the number of discrete audio channels described by the PCM data stored in the buffer.

## Instance methods

- [AudioBuffer.getChannelData()](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/getChannelData)
  - : Returns a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) containing the PCM data associated with the channel, defined by the `channel` parameter (with `0` representing the first channel).
- [AudioBuffer.copyFromChannel()](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/copyFromChannel)
  - : Copies the samples from the specified channel of the `AudioBuffer` to the `destination` array.
- [AudioBuffer.copyToChannel()](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/copyToChannel)
  - : Copies the samples to the specified channel of the `AudioBuffer`, from the `source` array.

## Example

The following simple example shows how to create an `AudioBuffer` and fill it with random white noise. You can find the full source code at our [webaudio-examples](https://github.com/mdn/webaudio-examples) repository; a [running live](https://mdn.github.io/webaudio-examples/audio-buffer/) version is also available.

```js
const audioCtx = new AudioContext();

// Create an empty three-second stereo buffer at the sample rate of the AudioContext
const myArrayBuffer = audioCtx.createBuffer(
  2,
  audioCtx.sampleRate * 3,
  audioCtx.sampleRate,
);

// Fill the buffer with white noise;
// just random values between -1.0 and 1.0
for (let channel = 0; channel < myArrayBuffer.numberOfChannels; channel++) {
  // This gives us the actual array that contains the data
  const nowBuffering = myArrayBuffer.getChannelData(channel);
  for (let i = 0; i < myArrayBuffer.length; i++) {
    // Math.random() is in [0; 1.0]
    // audio needs to be in [-1.0; 1.0]
    nowBuffering[i] = Math.random() * 2 - 1;
  }
}

// Get an AudioBufferSourceNode.
// This is the AudioNode to use when we want to play an AudioBuffer
const source = audioCtx.createBufferSource();

// set the buffer in the AudioBufferSourceNode
source.buffer = myArrayBuffer;

// connect the AudioBufferSourceNode to the
// destination so we can hear the sound
source.connect(audioCtx.destination);

// start the source playing
source.start();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
