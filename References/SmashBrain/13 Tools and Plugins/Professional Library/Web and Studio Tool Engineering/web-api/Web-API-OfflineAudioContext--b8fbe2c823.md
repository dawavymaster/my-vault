---
title: MDN — OfflineAudioContext
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 083c1a8b0845c1385d4f9248cb0568181a568567459263d5e4ca4e7a35a5d83f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 359
---

# MDN — OfflineAudioContext

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offlineaudiocontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offlineaudiocontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.OfflineAudioContext`

## Reference text

The `OfflineAudioContext` interface is an [AudioContext](Web-API-AudioContext--93abcf6983.md) interface representing an audio-processing graph built from linked together [AudioNode](Web-API-AudioNode--a6e726fdda.md)s. In contrast with a standard [AudioContext](Web-API-AudioContext--93abcf6983.md), an `OfflineAudioContext` doesn't render the audio to the device hardware; instead, it generates it, as fast as it can, and outputs the result to an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext)

## Constructor

- [OfflineAudioContext()](Web-API-OfflineAudioContext-OfflineAudioContext--ce85bf2e8c.md)
  - : Creates a new `OfflineAudioContext` instance.

## Instance properties

_Also inherits properties from its parent interface, [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md)._

- [OfflineAudioContext.length](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/length) *[read-only]*
  - : An integer representing the size of the buffer in sample-frames.

## Instance methods

_Also inherits methods from its parent interface, [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md)._

- [OfflineAudioContext.suspend()](Web-API-OfflineAudioContext-suspend--7abb143b1c.md)
  - : Schedules a suspension of the time progression in the audio context at the specified time and returns a promise.
- [OfflineAudioContext.startRendering()](Web-API-OfflineAudioContext-startRendering--cbf1849197.md)
  - : Starts rendering the audio, taking into account the current connections and the current scheduled changes. This page covers both the event-based version and the promise-based version.

### Deprecated methods

- [OfflineAudioContext.resume()](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/resume)
  - : Resumes the progression of time in an audio context that has previously been suspended.

> [!NOTE]
> The `resume()` method is still available — it is now defined on the [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) interface (see [AudioContext.resume](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/resume)) and thus can be accessed by both the [AudioContext](Web-API-AudioContext--93abcf6983.md) and `OfflineAudioContext` interfaces.

## Events

Listen to these events using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface:

- [`complete`](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/complete_event)
  - : Fired when the rendering of an offline audio context is complete.

## Examples

### Playing audio with an offline audio context

In this example, we declare both an [AudioContext](Web-API-AudioContext--93abcf6983.md) and an `OfflineAudioContext` object. We use the `AudioContext` to load an audio track [fetch()](Web-API-Window-fetch--920006feb5.md), then the `OfflineAudioContext` to render the audio into an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) and play the track through. After the offline audio graph is set up, we render it to an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) using `OfflineAudioContext.startRendering()`.

When the `startRendering()` promise resolves, rendering has completed and the output `AudioBuffer` is returned out of the promise.

At this point we create another audio context, create an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) inside it, and set its buffer to be equal to the promise `AudioBuffer`. This is then played as part of a simple standard audio graph.

> [!NOTE]
> You can [run the full example live](https://mdn.github.io/webaudio-examples/offline-audio-context-promise/), or [view the source](https://github.com/mdn/webaudio-examples/tree/main/offline-audio-context-promise).

```js
// Define both online and offline audio contexts
let audioCtx; // Must be initialized after a user interaction
const offlineCtx = new OfflineAudioContext(2, 44100 * 40, 44100);

// Define constants for dom nodes
const play = document.querySelector("#play");

function getData() {
  // Fetch an audio track, decode it and stick it in a buffer.
  // Then we put the buffer into the source and can play it.
  fetch("viper.ogg")
    .then((response) => response.arrayBuffer())
    .then((downloadedBuffer) => audioCtx.decodeAudioData(downloadedBuffer))
    .then((decodedBuffer) => {
      console.log("File downloaded successfully.");
      const source = new AudioBufferSourceNode(offlineCtx, {
        buffer: decodedBuffer,
      });
      source.connect(offlineCtx.destination);
      return source.start();
    })
    .then(() => offlineCtx.startRendering())
    .then((renderedBuffer) => {
      console.log("Rendering completed successfully.");
      play.disabled = false;
      const song = new AudioBufferSourceNode(audioCtx, {
        buffer: renderedBuffer,
      });
      song.connect(audioCtx.destination);

      // Start the song
      song.start();
    })
    .catch((err) => {
      console.error(`Error encountered: ${err}`);
    });
}

// Activate the play button
play.onclick = () => {
  play.disabled = true;
  // We can initialize the context as the user clicked.
  audioCtx = new AudioContext();

  // Fetch the data and start the song
  getData();
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
