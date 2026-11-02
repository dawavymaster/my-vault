---
title: 'MDN — BaseAudioContext: currentTime property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/currentTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f35720f91a2f8e2da409e0cb05485be50c5c72fd56c224d42ded7035d9357f53
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 361
---

# MDN — BaseAudioContext: currentTime property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) · [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/currentTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/currenttime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/currenttime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.BaseAudioContext.currentTime`

## Reference text

The `currentTime` read-only property of the [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md)
interface returns a double representing the elapsed time in the context's audio timeline in seconds that
can be used for scheduling audio playback, visualizing timelines, etc. It starts at 0.

While the context is running, this value advances in increments of one audio rendering block, or _render quantum_, and represents the start of the next block to be processed. For a block of 128 sample frames, this is approximately 2.9 ms at a [sampleRate](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/sampleRate) of 44.1 kHz, or 2.7 ms at 48 kHz. Repeated reads can return the same value until the next block is processed.

This audio timeline is separate from the system clock used by [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md). It stops advancing while the context is suspended. For an [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md), it advances as audio is rendered, independently of elapsed real time.

## Value

A floating-point number representing the current time in seconds.

## Examples

```js
const audioCtx = new AudioContext();
// Older webkit/blink browsers require a prefix

// …

console.log(audioCtx.currentTime);
```

## Reduced time precision

To offer protection against timing attacks and [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md), the precision of `audioCtx.currentTime` may be reduced depending on browser settings.

The value of `audioCtx.currentTime` is based on the number of audio sample frames processed. In Chrome and Safari, the browser does not apply additional timer rounding to this value.

In Firefox, the `privacy.reduceTimerPrecision` preference is enabled by default and uses a rounding interval of 1 ms, or 0.02 ms in cross-origin-isolated contexts. However, Firefox first compares the duration of a 128-frame audio block with the interval configured by `privacy.resistFingerprinting.reduceTimerPrecision.microseconds` (1 ms by default), regardless of cross-origin isolation. If the block duration is greater, Firefox skips timer rounding. At common sample rates such as 44.1 kHz and 48 kHz, the default value therefore follows the audio block timing rather than being rounded.

If `privacy.resistFingerprinting` is enabled, the rounding interval is 16.667 ms or the interval configured by `privacy.resistFingerprinting.reduceTimerPrecision.microseconds`, whichever is larger. In this case, the audio block duration check also uses this larger interval.

For example, these are possible values in Firefox:

```js
// Audio block timing at 48 kHz with default settings
audioCtx.currentTime;
// Might be:
// 0.0026666666666666666
// 0.005333333333333333
// 0.008
// …

// Reduced time precision with `privacy.resistFingerprinting` enabled
audioCtx.currentTime;
// Might be:
// 0.050001
// 0.066668
// 0.083335
// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/currentTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/currentTime)

## See also

- [Using Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
