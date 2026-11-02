---
title: 'MDN — BaseAudioContext: createDelay() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createDelay
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c02fbe8fa5d2db7b4663b24da3a8b644f70656305c81bb6c45c6da0d461f17c5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — BaseAudioContext: createDelay() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [DelayNode](Web-API-DelayNode--47cd795a4f.md) · [DelayNode: DelayNode() constructor](Web-API-DelayNode-DelayNode--37a6e5ca2f.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createDelay) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createdelay/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createdelay/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BaseAudioContext.createDelay`

## Reference text

The `createDelay()` method of the
[BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) Interface is used to create a [DelayNode](Web-API-DelayNode--47cd795a4f.md),
which is used to delay the incoming audio signal by a certain amount of time.

> [!NOTE]
> The [DelayNode()](Web-API-DelayNode-DelayNode--37a6e5ca2f.md)
> constructor is the recommended way to create a [DelayNode](Web-API-DelayNode--47cd795a4f.md); see
> [Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Syntax

```js-nolint
createDelay(maxDelayTime)
```

### Parameters

- `maxDelayTime` *[optional]*
  - : The maximum amount of time, in seconds, that the audio signal can be delayed by.
    Must be less than 180 seconds, and defaults to 1 second if not specified.

### Return value

A [DelayNode](Web-API-DelayNode--47cd795a4f.md). The default [DelayNode.delayTime](https://developer.mozilla.org/en-US/docs/Web/API/DelayNode/delayTime) is 0
seconds.

## Examples

We have created an example that allows you to play three different samples on a
constant loop — see [create-delay](https://chrisdavidmills.github.io/create-delay/) (you can also
[view the source code](https://github.com/chrisdavidmills/create-delay)). If
you just press the play buttons, the loops will start immediately; if you slide the
sliders up to the right, then press the play buttons, a delay will be introduced, so the
looping sounds don't start playing for a short amount of time.

```js
const audioCtx = new AudioContext();

const synthDelay = audioCtx.createDelay(5.0);

// …

let synthSource;

playSynth.onclick = () => {
  synthSource = audioCtx.createBufferSource();
  synthSource.buffer = buffers[2];
  synthSource.loop = true;
  synthSource.start();
  synthSource.connect(synthDelay);
  synthDelay.connect(destination);
  this.setAttribute("disabled", "disabled");
};

stopSynth.onclick = () => {
  synthSource.disconnect(synthDelay);
  synthDelay.disconnect(destination);
  synthSource.stop();
  playSynth.removeAttribute("disabled");
};

// …

let delay1;
rangeSynth.oninput = () => {
  delay1 = rangeSynth.value;
  synthDelay.delayTime.setValueAtTime(delay1, audioCtx.currentTime);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createDelay)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createDelay)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
