---
title: 'MDN — PannerNode: rolloffFactor property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/rolloffFactor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 86695d82e408fc273a46c75495a9ca0af127a4010e8dcd69cf3c4639f5dc6ac0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — PannerNode: rolloffFactor property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PannerNode](Web-API-PannerNode--d900ac92c3.md) · [PannerNode: distanceModel property](Web-API-PannerNode-distanceModel--07d8014475.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) · [Web audio spatialization basics](Web-API-Web_Audio_API-Web_audio_spatialization_basics--cd4fc8c4e1.md) · [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/rolloffFactor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/rollofffactor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/rollofffactor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PannerNode.rolloffFactor`

## Reference text

The `rolloffFactor` property of the [PannerNode](Web-API-PannerNode--d900ac92c3.md) interface is a double value describing how quickly the volume is reduced as the source moves away from the listener. This value is used by all distance models. The `rolloffFactor` property's default value is `1`.

## Value

A number whose range depends on the [distanceModel](Web-API-PannerNode-distanceModel--07d8014475.md) of the panner as follows (negative values are not allowed):

- `"linear"`
  - : The range is 0 to 1.
- `"inverse"`
  - : The range is 0 to `Infinity`.
- `"exponential"`
  - : The range is 0 to `Infinity`.

### Exceptions

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the property has been given a value that is outside the accepted range.

## Examples

This example demonstrates how different `rolloffFactor` values affect how the volume of the test tone decreases with increasing distance from the listener:

```js
const context = new AudioContext();
// all our test tones will last this many seconds
const NOTE_LENGTH = 4;
// this is how far we'll move the sound
const Z_DISTANCE = 20;

// this function creates a graph for the test tone with a given rolloffFactor
// and schedules it to move away from the listener along the Z (depth-wise) axis
// at the given start time, resulting in a decrease in volume (decay)
const scheduleTestTone = (rolloffFactor, startTime) => {
  const osc = new OscillatorNode(context);

  const panner = new PannerNode(context);
  panner.rolloffFactor = rolloffFactor;

  // set the initial Z position, then schedule the ramp
  panner.positionZ.setValueAtTime(0, startTime);
  panner.positionZ.linearRampToValueAtTime(Z_DISTANCE, startTime + NOTE_LENGTH);

  osc.connect(panner).connect(context.destination);

  osc.start(startTime);
  osc.stop(startTime + NOTE_LENGTH);
};

// this tone should decay fairly quickly
scheduleTestTone(1, context.currentTime);
// this tone should decay slower than the previous one
scheduleTestTone(0.5, context.currentTime + NOTE_LENGTH);
// this tone should decay only slightly
scheduleTestTone(0.1, context.currentTime + NOTE_LENGTH * 2);
```

After running this code, the resulting waveforms should look something like this:

[Source image: A waveform visualization of three oscillator tones produced in Web Audio. Each oscillator moves away from the listener at the same speed, but with different rolloffFactors affecting the resulting volume decay.](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/rolloffFactor/screen_shot_2018-10-11_at_23.22.37.png)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/rolloffFactor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/rolloffFactor)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Web Audio spatialization basics](Web-API-Web_Audio_API-Web_audio_spatialization_basics--cd4fc8c4e1.md)
