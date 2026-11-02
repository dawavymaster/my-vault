---
title: 'MDN — AnalyserNode: frequencyBinCount property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/frequencyBinCount
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 376eabf56f9516a7ca18a13f15827a22a94a49b9016e4c2e361df0505bf8598d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — AnalyserNode: frequencyBinCount property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) · [AnalyserNode: fftSize property](Web-API-AnalyserNode-fftSize--08a96c5b6f.md) · [AnalyserNode: getByteFrequencyData() method](Web-API-AnalyserNode-getByteFrequencyData--20046bb6e4.md) · [AnalyserNode: getFloatFrequencyData() method](Web-API-AnalyserNode-getFloatFrequencyData--48e673fea6.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/frequencyBinCount) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/frequencybincount/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/frequencybincount/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AnalyserNode.frequencyBinCount`

## Reference text

The **`frequencyBinCount`** read-only property of the [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) interface contains the total number of data points available to [AudioContext](Web-API-AudioContext--93abcf6983.md) [sampleRate](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/sampleRate). This is half of the `value` of the [AnalyserNode.fftSize](Web-API-AnalyserNode-fftSize--08a96c5b6f.md). The two methods' indices have a linear relationship with the frequencies they represent, between 0 and the [Nyquist frequency](https://en.wikipedia.org/wiki/Nyquist_frequency).

## Value

An unsigned integer, equal to the number of values that [AnalyserNode.getByteFrequencyData()](Web-API-AnalyserNode-getByteFrequencyData--20046bb6e4.md) and [AnalyserNode.getFloatFrequencyData()](Web-API-AnalyserNode-getFloatFrequencyData--48e673fea6.md) copy into the provided `TypedArray`.

For technical reasons related to how the [Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) is defined, it is always half the value of [AnalyserNode.fftSize](Web-API-AnalyserNode-fftSize--08a96c5b6f.md). Therefore, it will be one of `16`, `32`, `64`, `128`, `256`, `512`, `1024`, `2048`, `4096`, `8192`, and `16384`.

## Examples

The following example shows basic usage of an [AudioContext](Web-API-AudioContext--93abcf6983.md) to create an `AnalyserNode`, then [requestAnimationFrame](Web-API-Window-requestAnimationFrame--4318688d87.md) and [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) to collect frequency data repeatedly and draw a "winamp bar graph style" output of the current audio input.
For more complete applied examples/information, check out our [Voice-change-O-matic](https://mdn.github.io/webaudio-examples/voice-change-o-matic/) demo.

```js
const audioCtx = new AudioContext();
const analyser = audioCtx.createAnalyser();
analyser.minDecibels = -90;
analyser.maxDecibels = -10;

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

  const barWidth = (WIDTH / bufferLength) * 2.5 - 1;
  let barHeight;
  let x = 0;

  for (let i = 0; i < bufferLength; i++) {
    barHeight = dataArray[i];

    canvasCtx.fillStyle = `rgb(${barHeight + 100} 50 50)`;
    canvasCtx.fillRect(x, HEIGHT - barHeight / 2, barWidth, barHeight / 2);

    x += barWidth;
  }
}

draw();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/frequencyBinCount)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/frequencyBinCount)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
