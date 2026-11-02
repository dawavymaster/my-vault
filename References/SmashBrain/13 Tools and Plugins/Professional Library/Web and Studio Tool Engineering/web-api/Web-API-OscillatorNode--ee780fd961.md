---
title: MDN — OscillatorNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e5f6169b6a3d4249c2003646811800d55665946802735b93ea7c3ce62d6cb090
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 503
---

# MDN — OscillatorNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) · [AudioScheduledSourceNode: start() method](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oscillatornode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oscillatornode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.OscillatorNode`

## Reference text

The **`OscillatorNode`** interface represents a periodic waveform, such as a sine wave. It is an [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) audio-processing module that causes a specified frequency of a given wave to be created—in effect, a constant tone.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode)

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
      <th scope="row">Channel count mode</th>
      <td><code>max</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td><code>2</code> (not used in the default count mode)</td>
    </tr>
    <tr>
      <th scope="row">Channel interpretation</th>
      <td><code>speakers</code></td>
    </tr>
  </tbody>
</table>

## Constructor

- [OscillatorNode()](Web-API-OscillatorNode-OscillatorNode--46cb5eacf0.md)
  - : Creates a new instance of an `OscillatorNode` object, optionally providing an object specifying default values for the node's [properties](#instance_properties). As an alternative, you can use the [BaseAudioContext.createOscillator()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createOscillator) factory method; see [Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Instance properties

_Also inherits properties from its parent, [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)._

- [OscillatorNode.frequency](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/frequency) *[read-only]*
  - : An [a-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing the frequency of oscillation in hertz (the value of the `AudioParam` can be changed). The default value is 440 Hz (a standard middle-A note).
- [OscillatorNode.detune](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/detune) *[read-only]*
  - : An [a-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md) representing detuning of oscillation in cents (the value of the `AudioParam` can be changed). The default value is 0.
- [OscillatorNode.type](Web-API-OscillatorNode-type--9ed596ed0d.md)
  - : A string which specifies the shape of waveform to play; this can be one of a number of standard values, or `custom` to use a [PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md) to describe a custom waveform. Different waves will produce different tones. Standard values are `"sine"`, `"square"`, `"sawtooth"`, `"triangle"` and `"custom"`. The default is `"sine"`.

## Instance methods

_Also inherits methods from its parent, [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)._

- [OscillatorNode.setPeriodicWave()](Web-API-OscillatorNode-setPeriodicWave--f7759ebd2c.md)
  - : Sets a [PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md) which describes a periodic waveform to be used instead of one of the standard waveforms; calling this sets the `type` to `custom`.
- [AudioScheduledSourceNode.start()](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md)
  - : Specifies the exact time to start playing the tone.
- [AudioScheduledSourceNode.stop()](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md)
  - : Specifies the time to stop playing the tone.

## Events

_Also inherits events from its parent, [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)._

## Examples

### Using an OscillatorNode

The following example shows basic usage of an [AudioContext](Web-API-AudioContext--93abcf6983.md) to create an oscillator node and to start playing a tone on it. For an applied example, check out our [Violent Theremin demo](https://mdn.github.io/webaudio-examples/violent-theremin/) ([see app.js](https://github.com/mdn/webaudio-examples/blob/main/violent-theremin/scripts/app.js) for relevant code).

```js
// create web audio api context
const audioCtx = new AudioContext();

// create Oscillator node
const oscillator = audioCtx.createOscillator();

oscillator.type = "square";
oscillator.frequency.setValueAtTime(440, audioCtx.currentTime); // value in hertz
oscillator.connect(audioCtx.destination);
oscillator.start();
```

### Different oscillator node types

The four built-in oscillator [types](Web-API-OscillatorNode-type--9ed596ed0d.md) are `sine`, `square`, `triangle` and `sawtooth`. They are the shape of the waveform generated by an oscillator. Fun fact: These are the defaults for most synths because they are waveforms which are easy to generate electronically. This example visualizes the waveforms for the different types at different frequencies.

```html
<div class="controls">
  <label for="type-select">
    Oscillator type
    <select id="type-select">
      <option>sine</option>
      <option>square</option>
      <option>triangle</option>
      <option>sawtooth</option>
    </select>
  </label>

  <label for="freq-range">
    Frequency
    <input
      type="range"
      min="100"
      max="800"
      step="10"
      value="250"
      id="freq-range" />
  </label>
  <button data-playing="init" id="play-button">Play</button>
</div>

<canvas id="wave-graph"></canvas>
```

```css hidden
.controls {
  display: flex;
  gap: 1rem;
  margin: 1rem 0;
  align-items: center;
}

#wave-graph {
  width: 500px;
  height: 300px;
  border: 4px solid var(--pink);
}
```

The code is in two parts: in the first part, we set up the sound stuff.

```js
const typeSelect = document.getElementById("type-select");
const frequencyControl = document.getElementById("freq-range");
const playButton = document.getElementById("play-button");

const audioCtx = new AudioContext();
const osc = new OscillatorNode(audioCtx, {
  type: typeSelect.value,
  frequency: frequencyControl.valueAsNumber,
});
// Rather than creating a new oscillator for every start and stop
// which you would do in an audio application, we are just going
// to mute/un-mute for demo purposes - this means we need a gain node
const gain = new GainNode(audioCtx);
const analyser = new AnalyserNode(audioCtx, {
  fftSize: 1024,
  smoothingTimeConstant: 0.8,
});
osc.connect(gain).connect(analyser).connect(audioCtx.destination);

typeSelect.addEventListener("change", () => {
  osc.type = typeSelect.value;
});

frequencyControl.addEventListener("input", () => {
  osc.frequency.value = frequencyControl.valueAsNumber;
});

playButton.addEventListener("click", () => {
  if (audioCtx.state === "suspended") {
    audioCtx.resume();
  }

  if (playButton.dataset.playing === "init") {
    osc.start(audioCtx.currentTime);
    playButton.dataset.playing = "true";
    playButton.innerText = "Pause";
  } else if (playButton.dataset.playing === "false") {
    gain.gain.linearRampToValueAtTime(1, audioCtx.currentTime + 0.2);
    playButton.dataset.playing = "true";
    playButton.innerText = "Pause";
  } else if (playButton.dataset.playing === "true") {
    gain.gain.linearRampToValueAtTime(0.0001, audioCtx.currentTime + 0.2);
    playButton.dataset.playing = "false";
    playButton.innerText = "Play";
  }
});
```

As for the second part, we draw the waveform on a canvas using the [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) we created above.

```js
const dpr = window.devicePixelRatio;
const w = 500 * dpr;
const h = 300 * dpr;
const canvasEl = document.getElementById("wave-graph");
canvasEl.width = w;
canvasEl.height = h;
const canvasCtx = canvasEl.getContext("2d");

const bufferLength = analyser.frequencyBinCount;
const dataArray = new Uint8Array(bufferLength);
analyser.getByteTimeDomainData(dataArray);

// draw an oscilloscope of the current oscillator
function draw() {
  analyser.getByteTimeDomainData(dataArray);

  canvasCtx.fillStyle = "white";
  canvasCtx.fillRect(0, 0, w, h);

  canvasCtx.lineWidth = 4.0;
  canvasCtx.strokeStyle = "black";
  canvasCtx.beginPath();

  const sliceWidth = (w * 1.0) / bufferLength;
  let x = 0;

  for (let i = 0; i < bufferLength; i++) {
    const v = dataArray[i] / 128.0;
    const y = (v * h) / 2;
    if (i === 0) {
      canvasCtx.moveTo(x, y);
    } else {
      canvasCtx.lineTo(x, y);
    }
    x += sliceWidth;
  }

  canvasCtx.lineTo(w, h / 2);
  canvasCtx.stroke();

  requestAnimationFrame(draw);
}

draw();
```

> [!WARNING]
> This example makes a noise!

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
