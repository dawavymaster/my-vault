---
title: MDN — AnalyserNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9cd615b72f1352fbd3d0f7fd6b99f7e3918c80d8176d3de60ba2fe8a11c6c95
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 490
---

# MDN — AnalyserNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnalyserNode: AnalyserNode() constructor](Web-API-AnalyserNode-AnalyserNode--c3dc94d20d.md) · [AnalyserNode: fftSize property](Web-API-AnalyserNode-fftSize--08a96c5b6f.md) · [AnalyserNode: frequencyBinCount property](Web-API-AnalyserNode-frequencyBinCount--2ef61dc905.md) · [AnalyserNode: getByteFrequencyData() method](Web-API-AnalyserNode-getByteFrequencyData--20046bb6e4.md) · [AnalyserNode: getByteTimeDomainData() method](Web-API-AnalyserNode-getByteTimeDomainData--2a5acc258b.md) · [AnalyserNode: getFloatFrequencyData() method](Web-API-AnalyserNode-getFloatFrequencyData--48e673fea6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AnalyserNode`

## Reference text

The **`AnalyserNode`** interface represents a node able to provide real-time frequency and time-domain analysis information. It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that passes the audio stream unchanged from the input to the output, but allows you to take the generated data, process it, and create audio visualizations.

An `AnalyserNode` has exactly one input and one output. The node works even if the output is not connected.

[Source image: Without modifying the audio stream, the node allows you to get the frequency and time-domain data associated with it, using an FFT.](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/fttaudiodata_en.svg)

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td><code>1</code> (but may be left unconnected)</td>
    </tr>
    <tr>
      <th scope="row">Channel count mode</th>
      <td><code>"max"</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td><code>2</code></td>
    </tr>
    <tr>
      <th scope="row">Channel interpretation</th>
      <td><code>"speakers"</code></td>
    </tr>
  </tbody>
</table>

## Constructor

- [AnalyserNode()](Web-API-AnalyserNode-AnalyserNode--c3dc94d20d.md)
  - : Creates a new instance of an `AnalyserNode` object.

## Instance properties

_Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [AnalyserNode.fftSize](Web-API-AnalyserNode-fftSize--08a96c5b6f.md)
  - : An unsigned long value representing the size of the FFT ([Fast Fourier Transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform)) to be used to determine the frequency domain.
- [AnalyserNode.frequencyBinCount](Web-API-AnalyserNode-frequencyBinCount--2ef61dc905.md) *[read-only]*
  - : An unsigned long value half that of the FFT size. This generally equates to the number of data values you will have to play with for the visualization.
- [AnalyserNode.minDecibels](Web-API-AnalyserNode-minDecibels--bf4e24522d.md)
  - : A double value representing the minimum power value in the scaling range for the FFT analysis data, for conversion to unsigned byte values — basically, this specifies the minimum value for the range of results when using `getByteFrequencyData()`.
- [AnalyserNode.maxDecibels](Web-API-AnalyserNode-maxDecibels--51a0e447a6.md)
  - : A double value representing the maximum power value in the scaling range for the FFT analysis data, for conversion to unsigned byte values — basically, this specifies the maximum value for the range of results when using `getByteFrequencyData()`.
- [AnalyserNode.smoothingTimeConstant](Web-API-AnalyserNode-smoothingTimeConstant--4c21af1f70.md)
  - : A double value representing the averaging constant with the last analysis frame — basically, it makes the transition between values over time smoother.

## Instance methods

_Inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [AnalyserNode.getFloatFrequencyData()](Web-API-AnalyserNode-getFloatFrequencyData--48e673fea6.md)
  - : Copies the current frequency data into a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) array passed into it.
- [AnalyserNode.getByteFrequencyData()](Web-API-AnalyserNode-getByteFrequencyData--20046bb6e4.md)
  - : Copies the current frequency data into a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) (unsigned byte array) passed into it.
- [AnalyserNode.getFloatTimeDomainData()](Web-API-AnalyserNode-getFloatTimeDomainData--1d0c249d82.md)
  - : Copies the current waveform, or time-domain, data into a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) array passed into it.
- [AnalyserNode.getByteTimeDomainData()](Web-API-AnalyserNode-getByteTimeDomainData--2a5acc258b.md)
  - : Copies the current waveform, or time-domain, data into a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) (unsigned byte array) passed into it.

## Examples

> [!NOTE]
> See the guide [Visualizations with Web Audio API](Web-API-Web_Audio_API-Visualizations_with_Web_Audio_API--ca125d8879.md) for more information on creating audio visualizations.

### Basic usage

The following example shows basic usage of an [AudioContext](Web-API-AudioContext--93abcf6983.md) to create an `AnalyserNode`, then [requestAnimationFrame](Web-API-Window-requestAnimationFrame--4318688d87.md) and [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) to collect time domain data repeatedly and draw an "oscilloscope style" output of the current audio input.
For more complete applied examples/information, check out our [Voice-change-O-matic](https://mdn.github.io/webaudio-examples/voice-change-o-matic/) demo (see [app.js lines 108-193](https://github.com/mdn/webaudio-examples/blob/main/voice-change-o-matic/scripts/app.js#L108-L193) for relevant code).

```js
const audioCtx = new AudioContext();

// …

const analyser = audioCtx.createAnalyser();
analyser.fftSize = 2048;

const bufferLength = analyser.frequencyBinCount;
const dataArray = new Uint8Array(bufferLength);
analyser.getByteTimeDomainData(dataArray);

// Connect the source to be analyzed
source.connect(analyser);

// Get a canvas defined with ID "oscilloscope"
const canvas = document.getElementById("oscilloscope");
const canvasCtx = canvas.getContext("2d");

// draw an oscilloscope of the current audio source

function draw() {
  requestAnimationFrame(draw);

  analyser.getByteTimeDomainData(dataArray);

  canvasCtx.fillStyle = "rgb(200 200 200)";
  canvasCtx.fillRect(0, 0, canvas.width, canvas.height);

  canvasCtx.lineWidth = 2;
  canvasCtx.strokeStyle = "rgb(0 0 0)";

  canvasCtx.beginPath();

  const sliceWidth = (canvas.width * 1.0) / bufferLength;
  let x = 0;

  for (let i = 0; i < bufferLength; i++) {
    const v = dataArray[i] / 128.0;
    const y = (v * canvas.height) / 2;

    if (i === 0) {
      canvasCtx.moveTo(x, y);
    } else {
      canvasCtx.lineTo(x, y);
    }

    x += sliceWidth;
  }

  canvasCtx.lineTo(canvas.width, canvas.height / 2);
  canvasCtx.stroke();
}

draw();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
