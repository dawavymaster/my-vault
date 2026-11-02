---
title: 'MDN — AudioBufferSourceNode: loopEnd property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/loopEnd
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c068aa37bc295b46ab64e60d6c3dac417e3a149eb54553817715c85af70250ee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — AudioBufferSourceNode: loopEnd property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioBufferSourceNode: loop property](Web-API-AudioBufferSourceNode-loop--8330408d00.md) · [AudioBufferSourceNode: loopStart property](Web-API-AudioBufferSourceNode-loopStart--8d3bcfa625.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/loopEnd) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/loopend/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/loopend/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioBufferSourceNode.loopEnd`

## Reference text

The `loopEnd` property of the [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md)
interface specifies is a floating point number specifying, in seconds, at what offset
into playing the [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) playback should loop back to the time
indicated by the [loopStart](Web-API-AudioBufferSourceNode-loopStart--8d3bcfa625.md) property.
This is only used if the [loop](Web-API-AudioBufferSourceNode-loop--8330408d00.md) property is
`true`.

## Value

A floating-point number indicating the offset, in seconds, into the audio buffer at
which each loop will loop return to the beginning of the loop (that is, the current play
time gets reset to [AudioBufferSourceNode.loopStart](Web-API-AudioBufferSourceNode-loopStart--8d3bcfa625.md)). This property is
only used if the [loop](Web-API-AudioBufferSourceNode-loop--8330408d00.md) property is
`true`.

The default value is 0.

## Examples

### Setting `loopEnd`

In this example, when the user presses "Play", we load an audio track, decode it, and put it into an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md).

The example then sets the `loop` property to `true`, so the track loops, and plays the track.

The user can set the `loopStart` and `loopEnd` properties using [range controls](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md).

> [!NOTE]
> You can [run the full example live](https://mdn.github.io/webaudio-examples/audio-buffer-source-node/loop/) (or [view the source](https://github.com/mdn/webaudio-examples/tree/main/audio-buffer-source-node/loop).)

```js
let audioCtx;
let buffer;
let source;

const play = document.getElementById("play");
const stop = document.getElementById("stop");

const loopstartControl = document.getElementById("loopstart-control");
const loopstartValue = document.getElementById("loopstart-value");

const loopendControl = document.getElementById("loopend-control");
const loopendValue = document.getElementById("loopend-value");

async function loadAudio() {
  try {
    // Load an audio file
    const response = await fetch("rnb-lofi-melody-loop.wav");
    // Decode it
    buffer = await audioCtx.decodeAudioData(await response.arrayBuffer());
    const max = Math.floor(buffer.duration);
    loopstartControl.setAttribute("max", max);
    loopendControl.setAttribute("max", max);
  } catch (err) {
    console.error(`Unable to fetch the audio file. Error: ${err.message}`);
  }
}

play.addEventListener("click", async () => {
  if (!audioCtx) {
    audioCtx = new AudioContext();
    await loadAudio();
  }
  source = audioCtx.createBufferSource();
  source.buffer = buffer;
  source.connect(audioCtx.destination);
  source.loop = true;
  source.loopStart = loopstartControl.value;
  source.loopEnd = loopendControl.value;
  source.start();
  play.disabled = true;
  stop.disabled = false;
  loopstartControl.disabled = false;
  loopendControl.disabled = false;
});

stop.addEventListener("click", () => {
  source.stop();
  play.disabled = false;
  stop.disabled = true;
  loopstartControl.disabled = true;
  loopendControl.disabled = true;
});

loopstartControl.addEventListener("input", () => {
  source.loopStart = loopstartControl.value;
  loopstartValue.textContent = loopstartControl.value;
});

loopendControl.addEventListener("input", () => {
  source.loopEnd = loopendControl.value;
  loopendValue.textContent = loopendControl.value;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/loopEnd)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/loopEnd)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
