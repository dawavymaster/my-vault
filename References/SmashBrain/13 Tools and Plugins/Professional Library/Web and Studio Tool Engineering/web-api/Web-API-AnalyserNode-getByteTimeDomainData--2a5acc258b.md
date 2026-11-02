---
title: 'MDN — AnalyserNode: getByteTimeDomainData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getByteTimeDomainData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d392c6e272895b7838ccf405d6ebc6cee17104c38ce9b87f613248a146c1845
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — AnalyserNode: getByteTimeDomainData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) · [AnalyserNode: fftSize property](Web-API-AnalyserNode-fftSize--08a96c5b6f.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) · [Window: requestAnimationFrame() method](Web-API-Window-requestAnimationFrame--4318688d87.md) · [`<canvas>` HTML graphics canvas element](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getByteTimeDomainData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/getbytetimedomaindata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/getbytetimedomaindata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AnalyserNode.getByteTimeDomainData`

## Reference text

The **`getByteTimeDomainData()`** method of the [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) Interface copies the current waveform, or time-domain, data into a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) (unsigned byte array) passed into it.

If the array has fewer elements than the [AnalyserNode.fftSize](Web-API-AnalyserNode-fftSize--08a96c5b6f.md), excess elements are dropped. If it has more elements than needed, excess elements are ignored.

## Syntax

```js-nolint
getByteTimeDomainData(array)
```

### Parameters

- `array`
  - : The [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) that the time domain data will be copied to.
    If the array has fewer elements than the [AnalyserNode.fftSize](Web-API-AnalyserNode-fftSize--08a96c5b6f.md), excess elements are dropped. If it has more elements than needed, excess elements are ignored.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The following example shows basic usage of an [AudioContext](Web-API-AudioContext--93abcf6983.md) to create an `AnalyserNode`, then [requestAnimationFrame](Web-API-Window-requestAnimationFrame--4318688d87.md) and [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) to collect time domain data repeatedly and draw an "oscilloscope style" output of the current audio input.
For more complete applied examples/information, check out our [Voice-change-O-matic](https://github.com/mdn/webaudio-examples/tree/main/voice-change-o-matic) demo (see [app.js lines 108–193](https://github.com/mdn/webaudio-examples/blob/main/voice-change-o-matic/scripts/app.js#L108-L193) for relevant code).

```js
const audioCtx = new AudioContext();
const analyser = audioCtx.createAnalyser();

// …

analyser.fftSize = 2048;
const bufferLength = analyser.fftSize;
const dataArray = new Uint8Array(bufferLength);
analyser.getByteTimeDomainData(dataArray);

// draw an oscilloscope of the current audio source
function draw() {
  drawVisual = requestAnimationFrame(draw);
  analyser.getByteTimeDomainData(dataArray);

  canvasCtx.fillStyle = "rgb(200 200 200)";
  canvasCtx.fillRect(0, 0, WIDTH, HEIGHT);

  canvasCtx.lineWidth = 2;
  canvasCtx.strokeStyle = "rgb(0 0 0)";

  const sliceWidth = (WIDTH * 1.0) / bufferLength;
  let x = 0;

  canvasCtx.beginPath();
  for (let i = 0; i < bufferLength; i++) {
    const v = dataArray[i] / 128.0;
    const y = (v * HEIGHT) / 2;

    if (i === 0) {
      canvasCtx.moveTo(x, y);
    } else {
      canvasCtx.lineTo(x, y);
    }

    x += sliceWidth;
  }

  canvasCtx.lineTo(WIDTH, HEIGHT / 2);
  canvasCtx.stroke();
}

draw();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getByteTimeDomainData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getByteTimeDomainData)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
