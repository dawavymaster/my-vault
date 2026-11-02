---
title: MDN — AudioBufferSourceNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bb3baadddedca4927d3df83ce53a252b2c479f85837a96828881ef896b3465a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 714
---

# MDN — AudioBufferSourceNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioBufferSourceNode: AudioBufferSourceNode() constructor](Web-API-AudioBufferSourceNode-AudioBufferSourceNode--d2108d1c90.md) · [AudioBufferSourceNode: loop property](Web-API-AudioBufferSourceNode-loop--8330408d00.md) · [AudioBufferSourceNode: loopEnd property](Web-API-AudioBufferSourceNode-loopEnd--4884bffb2b.md) · [AudioBufferSourceNode: loopStart property](Web-API-AudioBufferSourceNode-loopStart--8d3bcfa625.md) · [AudioBufferSourceNode: playbackRate property](Web-API-AudioBufferSourceNode-playbackRate--87dbfcc57c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioBufferSourceNode`

## Reference text

The **`AudioBufferSourceNode`** interface is an [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) which represents an audio source consisting of in-memory audio data, stored in an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md).

This interface is especially useful for playing back audio which has particularly stringent timing accuracy requirements, such as for sounds that must match a specific rhythm and can be kept in memory rather than being played from disk or the network. To play sounds which require accurate timing but must be streamed from the network or played from disk, use an [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) to implement its playback.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode)

An `AudioBufferSourceNode` has no inputs and exactly one output, which has the same number of channels as the `AudioBuffer` indicated by its [buffer](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/buffer) property. If there's no buffer set—that is, if `buffer` is `null`—the output contains a single channel of silence (every sample is 0).

An `AudioBufferSourceNode` can only be played once; after each call to [start()](Web-API-AudioBufferSourceNode-start--18294d85c6.md), you have to create a new node if you want to play the same sound again. Fortunately, these nodes are very inexpensive to create, and the actual `AudioBuffer`s can be reused for multiple plays of the sound. Indeed, you can use these nodes in a "fire and forget" manner: create the node, call `start()` to begin playing the sound, and don't even bother to hold a reference to it. It will automatically be garbage-collected at an appropriate time, which won't be until sometime after the sound has finished playing.

Multiple calls to [stop()](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md) are allowed. The most recent call replaces the previous one, if the `AudioBufferSourceNode` has not already reached the end of the buffer.

[Source image: The AudioBufferSourceNode takes the content of an AudioBuffer and m](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/webaudioaudiobuffersourcenode.png)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td><code>0</code></td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td>defined by the associated [AudioBuffer](Web-API-AudioBuffer--820829ed03.md)</td>
    </tr>
  </tbody>
</table>

## Constructor

- [AudioBufferSourceNode()](Web-API-AudioBufferSourceNode-AudioBufferSourceNode--d2108d1c90.md)
  - : Creates and returns a new `AudioBufferSourceNode` object. As an alternative, you can use the [BaseAudioContext.createBufferSource()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createBufferSource) factory method; see [Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Instance properties

_Inherits properties from its parent, [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)_.

- [AudioBufferSourceNode.buffer](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/buffer)
  - : An [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) that defines the audio asset to be played, or when set to the value `null`, defines a single channel of silence (in which every sample is 0.0).
- [AudioBufferSourceNode.detune](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/detune) *[read-only]*
  - : A [k-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing detuning of playback in [cents](https://en.wikipedia.org/wiki/Cent_%28music%29). This value is compounded with `playbackRate` to determine the speed at which the sound is played. Its default value is `0` (meaning no detuning), and its nominal range is -∞ to ∞.
- [AudioBufferSourceNode.loop](Web-API-AudioBufferSourceNode-loop--8330408d00.md)
  - : A Boolean attribute indicating if the audio asset must be replayed when the end of the [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) is reached. Its default value is `false`.
- [AudioBufferSourceNode.loopStart](Web-API-AudioBufferSourceNode-loopStart--8d3bcfa625.md) *[optional]*
  - : A floating-point value indicating the time, in seconds, at which playback of the [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) must begin when `loop` is `true`. Its default value is `0` (meaning that at the beginning of each loop, playback begins at the start of the audio buffer).
- [AudioBufferSourceNode.loopEnd](Web-API-AudioBufferSourceNode-loopEnd--4884bffb2b.md) *[optional]*
  - : A floating-point number indicating the time, in seconds, at which playback of the [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) stops and loops back to the time indicated by `loopStart`, if `loop` is `true`. The default value is `0`.
- [AudioBufferSourceNode.playbackRate](Web-API-AudioBufferSourceNode-playbackRate--87dbfcc57c.md) *[read-only]*
  - : A [k-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) that defines the speed factor at which the audio asset will be played, where a value of 1.0 is the sound's natural sampling rate. Since no pitch correction is applied on the output, this can be used to change the pitch of the sample. This value is compounded with `detune` to determine the final playback rate.

## Instance methods

_Inherits methods from its parent, [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md), and overrides the following method:_.

- [start()](Web-API-AudioBufferSourceNode-start--18294d85c6.md)
  - : Schedules playback of the audio data contained in the buffer, or begins playback immediately. Additionally allows the start offset and play duration to be set.

## Examples

In this example, we create a two-second buffer, fill it with white noise, and then play it using an `AudioBufferSourceNode`. The comments should clearly explain what is going on.

> [!NOTE]
> You can also [run the code live](https://mdn.github.io/webaudio-examples/audio-buffer/), or [view the source](https://github.com/mdn/webaudio-examples/blob/main/audio-buffer/index.html).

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
  // This gives us the actual ArrayBuffer that contains the data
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

> [!NOTE]
> For a `decodeAudioData()` example, see the [AudioContext.decodeAudioData()](Web-API-BaseAudioContext-decodeAudioData--793373dbaa.md) page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
