---
title: 'MDN — BiquadFilterNode: Q property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/Q
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7ac6a52a2aba27c15aefd2a24f32a3b6860200021166b5ffbaa61f1db0401166
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — BiquadFilterNode: Q property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) · [BiquadFilterNode: type property](Web-API-BiquadFilterNode-type--17502fe6d0.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/Q) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/biquadfilternode/q/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/biquadfilternode/q/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.BiquadFilterNode.Q`

## Reference text

The `Q` property of the [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) interface is an [a-rate](Web-API-AudioParam--969f837bc1.md) [AudioParam](Web-API-AudioParam--969f837bc1.md), a double representing a [Q factor](https://en.wikipedia.org/wiki/Q_factor), or _quality factor_.

## Value

An [AudioParam](Web-API-AudioParam--969f837bc1.md). Its [defaultValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/defaultValue) is `1`, and its [minValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/minValue) and [maxValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/maxValue) are ±(2<sup>128</sup> - 2<sup>104</sup>), or approximately ±3.403e38. This is the range of single-precision floating-point numbers.

Its actual value range depends on the filter's [type](Web-API-BiquadFilterNode-type--17502fe6d0.md):

- For `lowpass` and `highpass`, the `Q` value is interpreted to be in dB. For these filters the value range is [-Q, Q]
  where Q is the largest value for which 10<sup>Q/20</sup> does not overflow the bound above. This is approximately 770.63678.
- For `bandpass`, `notch`, `allpass`, and `peaking`, the `Q` value is related to the bandwidth of the filter and should be positive, but there's no stricter maximum than the above.
- It is not used for `lowshelf` and `highshelf` filters.

> [!NOTE]
> Though the `AudioParam` returned is read-only, the value it represents is not.

## Examples

The following example shows basic usage of an AudioContext to create a Biquad filter node.
For more complete applied examples/information, check out our [Voice-change-O-matic](https://github.com/mdn/webaudio-examples/tree/main/voice-change-o-matic) demo (see [app.js lines 108–193](https://github.com/mdn/webaudio-examples/blob/main/voice-change-o-matic/scripts/app.js#L108-L193) for relevant code).

```js
const audioCtx = new AudioContext();

// Set up the different audio nodes we will use for the app
const analyser = audioCtx.createAnalyser();
const distortion = audioCtx.createWaveShaper();
const gainNode = audioCtx.createGain();
const biquadFilter = audioCtx.createBiquadFilter();
const convolver = audioCtx.createConvolver();

// Connect the nodes together

source = audioCtx.createMediaStreamSource(stream);
source.connect(analyser);
analyser.connect(distortion);
distortion.connect(biquadFilter);
biquadFilter.connect(convolver);
convolver.connect(gainNode);
gainNode.connect(audioCtx.destination);

// Manipulate the Biquad filter

biquadFilter.type = "lowshelf";
biquadFilter.frequency.value = 1000;
biquadFilter.gain.value = 25;

biquadFilter.type = "peaking";
biquadFilter.frequency.value = 1000;
biquadFilter.Q.value = 100;
biquadFilter.gain.value = 25;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/Q)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BiquadFilterNode/Q)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
