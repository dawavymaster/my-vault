---
title: 'MDN — AudioContext: sinkId property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/sinkId
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87c00f65692ba1406b61078cc4d493400086e9ee050274d7dea881db025d4e34
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
upstream_status:
- experimental
---

# MDN — AudioContext: sinkId property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioContext: AudioContext() constructor](Web-API-AudioContext-AudioContext--af647a0a2b.md) · [AudioContext: setSinkId() method](Web-API-AudioContext-setSinkId--216b2f659c.md) · [GainNode](Web-API-GainNode--2168985175.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/sinkId) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/sinkid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/sinkid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioContext.sinkId`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/sinkId)*[secure context required]*

The **`sinkId`** read-only property of the
[AudioContext](Web-API-AudioContext--93abcf6983.md) interface returns the sink ID of the current output audio device.

## Value

This property returns one of the following values, depending on how the sink ID was set:

- An empty string
  - : If a sink ID has not explicitly been set, the default system audio output device will be used, and `sinkId` will return an empty string.
- A string
  - : If the sink ID is set as a string value (using [setSinkId()](Web-API-AudioContext-setSinkId--216b2f659c.md), or the `sinkId` [AudioContext()](Web-API-AudioContext-AudioContext--af647a0a2b.md) constructor option), `sinkId` will return that same string value.
- An [AudioSinkInfo](https://developer.mozilla.org/en-US/docs/Web/API/AudioSinkInfo) object
  - : If the sink ID is set as an options object (using [setSinkId()](Web-API-AudioContext-setSinkId--216b2f659c.md), or the `sinkId` [AudioContext()](Web-API-AudioContext-AudioContext--af647a0a2b.md) constructor option), `sinkId` will return an [AudioSinkInfo](https://developer.mozilla.org/en-US/docs/Web/API/AudioSinkInfo) object reflecting the same values set in the initial options object.

## Examples

In our [SetSinkId test example](https://mdn.github.io/dom-examples/audiocontext-setsinkid/) (check out the [source code](https://github.com/mdn/dom-examples/tree/main/audiocontext-setsinkid)), we create an audio graph that generates a three-second burst of white noise via an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md), which we also run through a [GainNode](Web-API-GainNode--2168985175.md) to quiet things down a bit. We also provide the user with a dropdown menu to allow them to change the audio output device.

When the Play button is clicked, we assemble the audio graph and start it playing, and we also log information about the current device to the console based on the value of `sinkId`:

- An empty string means the default device is still being used.
- If the value is an object, the audio will not be playing on any device because we set an options object containing `type: 'none'`.
- Otherwise the value will be a sink ID string, so we log that.

```js
playBtn.addEventListener("click", () => {
  const source = audioCtx.createBufferSource();
  source.buffer = myArrayBuffer;
  source.connect(gain);
  gain.connect(audioCtx.destination);
  source.start();

  if (audioCtx.sinkId === "") {
    console.log("Audio playing on default device");
  } else if (
    typeof audioCtx.sinkId === "object" &&
    audioCtx.sinkId.type === "none"
  ) {
    console.log("Audio not playing on any device");
  } else {
    console.log(`Audio playing on device ${audioCtx.sinkId}`);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/sinkId)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/sinkId)

## See also

- [Change the destination output device in Web Audio](https://developer.chrome.com/blog/audiocontext-setsinkid/)
- [AudioContext.setSinkId()](Web-API-AudioContext-setSinkId--216b2f659c.md)
- [sinkchange](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/sinkchange_event)
