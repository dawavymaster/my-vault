---
title: 'MDN — BaseAudioContext: decodeAudioData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 15bef8811596dff08d656ca4b2b726a620b6ff2d62d9ee087888e5a109f5406b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 361
---

# MDN — BaseAudioContext: decodeAudioData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/decodeaudiodata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/decodeaudiodata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BaseAudioContext.decodeAudioData`

## Reference text

The `decodeAudioData()` method of the [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md)
Interface is used to asynchronously decode audio file data contained in an
[ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) that is loaded from [fetch()](Web-API-Window-fetch--920006feb5.md),
[XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md), or [FileReader](Web-API-FileReader--1e09fbd27a.md). The decoded
[AudioBuffer](Web-API-AudioBuffer--820829ed03.md) is resampled to the [AudioContext](Web-API-AudioContext--93abcf6983.md)'s sampling
rate, then passed to a callback or promise.

This is the preferred method of creating an audio source for Web Audio API from an
audio track. This method only works on complete file data, not fragments of audio file
data.

This function implements two alternative ways to asynchronously return the audio data or error messages: it returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with the audio data, and also accepts callback arguments to handle success or failure. The primary method of interfacing with this function is via its Promise return value, and the callback parameters are provided for legacy reasons.

## Syntax

```js-nolint
// Promise-based syntax returns a Promise:
decodeAudioData(arrayBuffer)

// Callback syntax has no return value:
decodeAudioData(arrayBuffer, successCallback)
decodeAudioData(arrayBuffer, successCallback, errorCallback)
```

### Parameters

- `arrayBuffer`
  - : An ArrayBuffer containing the audio data to be decoded, usually grabbed from
    [fetch()](Web-API-Window-fetch--920006feb5.md), [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) or [FileReader](Web-API-FileReader--1e09fbd27a.md).
- `successCallback` *[optional]*
  - : A callback function to be invoked when the decoding successfully finishes. The
    single argument to this callback is an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) representing the
    _decodedData_ (the decoded PCM audio data). Usually you'll want to put the
    decoded data into an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md), from which it can be played
    and manipulated how you want.
- `errorCallback` *[optional]*
  - : An optional error callback, to be invoked if an error occurs when the audio data is
    being decoded.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) object that fulfills with the _decodedData_. If you are using the
XHR syntax you will ignore this return value and use a callback function instead.

## Examples

In this section we will first cover the promise-based syntax and then the callback syntax.

### Promise-based syntax

In this example `loadAudio()` uses [fetch()](Web-API-Window-fetch--920006feb5.md) to retrieve an audio file and decodes it into an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md). It then caches the `audioBuffer` in the global `buffer` variable for later playback.

> [!NOTE]
> You can [run the full example live](https://mdn.github.io/webaudio-examples/decode-audio-data/promise/), or [view the source](https://github.com/mdn/webaudio-examples/tree/main/decode-audio-data/promise).

```js
let audioCtx;
let buffer;
let source;

async function loadAudio() {
  try {
    // Load an audio file
    const response = await fetch("viper.mp3");
    // Decode it
    buffer = await audioCtx.decodeAudioData(await response.arrayBuffer());
  } catch (err) {
    console.error(`Unable to fetch the audio file. Error: ${err.message}`);
  }
}

play.addEventListener("click", async () => {
  if (!audioCtx) {
    audioCtx = new AudioContext();
    await loadAudio();
  }
  // …
});
```

### Callback syntax

In this example `loadAudio()` uses [fetch()](Web-API-Window-fetch--920006feb5.md) to retrieve an audio
file and decodes it into an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) using the callback-based version of `decodeAudioData()`. In the callback, it plays the decoded buffer.

> [!NOTE]
> You can [run the full example live](https://mdn.github.io/webaudio-examples/decode-audio-data/callback/), or [view the source](https://github.com/mdn/webaudio-examples/tree/main/decode-audio-data/callback).

```js
let audioCtx;
let source;

function playBuffer(buffer) {
  source = audioCtx.createBufferSource();
  source.buffer = buffer;
  source.connect(audioCtx.destination);
  source.loop = true;
  source.start();
}

async function loadAudio() {
  try {
    // Load an audio file
    const response = await fetch("viper.mp3");
    // Decode it
    audioCtx.decodeAudioData(await response.arrayBuffer(), playBuffer);
  } catch (err) {
    console.error(`Unable to fetch the audio file. Error: ${err.message}`);
  }
}

play.addEventListener("click", async () => {
  if (!audioCtx) {
    audioCtx = new AudioContext();
    await loadAudio();
  } else {
    playBuffer();
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
