---
title: 'MDN — AudioBufferSourceNode: loop property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/loop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b51091aa6298ab6e04d6dd3f7672a84e75246ff37532581a8ba0d6fbb37b629
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — AudioBufferSourceNode: loop property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioBufferSourceNode: loopEnd property](Web-API-AudioBufferSourceNode-loopEnd--4884bffb2b.md) · [AudioBufferSourceNode: loopStart property](Web-API-AudioBufferSourceNode-loopStart--8d3bcfa625.md) · [AudioBufferSourceNode: start() method](Web-API-AudioBufferSourceNode-start--18294d85c6.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/loop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/loop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/loop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioBufferSourceNode.loop`

## Reference text

The `loop` property of the [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md)
interface is a Boolean indicating if the audio asset must be replayed when the end of
the [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) is reached.

The `loop` property's default value is `false`.

## Value

A Boolean which is `true` if looping is enabled; otherwise, the value is
`false`.

When looping is enabled, the sound begins playing at the time specified as the start
point when [start()](Web-API-AudioBufferSourceNode-start--18294d85c6.md) is called. When the
time specified by the [loopEnd](Web-API-AudioBufferSourceNode-loopEnd--4884bffb2b.md) property
is reached, playback continues at the time specified by
[loopStart](Web-API-AudioBufferSourceNode-loopStart--8d3bcfa625.md)

## Examples

### Setting `loop`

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/loop)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/loop)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md)
