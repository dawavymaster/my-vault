---
title: 'MDN — AnalyserNode: getByteFrequencyData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getByteFrequencyData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bf6071a9a734c57024cf3b2e951f24608b1dd131ebd4a753d91ddfdaf34b42c9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — AnalyserNode: getByteFrequencyData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) · [AnalyserNode: frequencyBinCount property](Web-API-AnalyserNode-frequencyBinCount--2ef61dc905.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) · [Window: requestAnimationFrame() method](Web-API-Window-requestAnimationFrame--4318688d87.md) · [`<canvas>` HTML graphics canvas element](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getByteFrequencyData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/getbytefrequencydata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/getbytefrequencydata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AnalyserNode.getByteFrequencyData`

## Reference text

The **`getByteFrequencyData()`** method of the [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) interface copies the current frequency data into a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) (unsigned byte array) passed into it.

The frequency data is composed of integers on a scale from 0 to 255.

Each item in the array represents the decibel value for a specific frequency. The frequencies are spread linearly from 0 to 1/2 of the sample rate. For example, for `48000` sample rate, the last item of the array will represent the decibel value for `24000` Hz.

If the array has fewer elements than the [AnalyserNode.frequencyBinCount](Web-API-AnalyserNode-frequencyBinCount--2ef61dc905.md), excess elements are dropped. If it has more elements than needed, excess elements are ignored.

## Syntax

```js-nolint
getByteFrequencyData(array)
```

### Parameters

- `array`
  - : The [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) that the frequency domain data will be copied to.
    If the array has fewer elements than the [AnalyserNode.frequencyBinCount](Web-API-AnalyserNode-frequencyBinCount--2ef61dc905.md), excess elements are dropped. If it has more elements than needed, excess elements are ignored.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The following example shows basic usage of an [AudioContext](Web-API-AudioContext--93abcf6983.md) to create an `AnalyserNode`, then [requestAnimationFrame](Web-API-Window-requestAnimationFrame--4318688d87.md) and [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) to collect frequency data repeatedly and draw a "winamp bar graph style" output of the current audio input. For more complete applied examples/information, check out our [Voice-change-O-matic](https://github.com/mdn/webaudio-examples/tree/main/voice-change-o-matic) demo (see [app.js lines 108–193](https://github.com/mdn/webaudio-examples/blob/main/voice-change-o-matic/scripts/app.js#L108-L193) for relevant code).

```js
const audioCtx = new AudioContext();
const analyser = audioCtx.createAnalyser();

// …

analyser.fftSize = 256;
const bufferLength = analyser.frequencyBinCount;
console.log(bufferLength);
const dataArray = new Uint8Array(bufferLength);

canvasCtx.clearRect(0, 0, WIDTH, HEIGHT);

function draw() {
  drawVisual = requestAnimationFrame(draw);

  analyser.getByteFrequencyData(dataArray);

  canvasCtx.fillStyle = "rgb(0 0 0)";
  canvasCtx.fillRect(0, 0, WIDTH, HEIGHT);

  const barWidth = (WIDTH / bufferLength) * 2.5;
  let barHeight;
  let x = 0;

  for (let i = 0; i < bufferLength; i++) {
    barHeight = dataArray[i];

    canvasCtx.fillStyle = `rgb(${barHeight + 100} 50 50)`;
    canvasCtx.fillRect(x, HEIGHT - barHeight / 2, barWidth, barHeight / 2);

    x += barWidth + 1;
  }
}

draw();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getByteFrequencyData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getByteFrequencyData)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
