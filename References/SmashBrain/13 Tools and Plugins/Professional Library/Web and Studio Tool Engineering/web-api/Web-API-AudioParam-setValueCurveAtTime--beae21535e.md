---
title: 'MDN — AudioParam: setValueCurveAtTime() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/setValueCurveAtTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39b655635d936e4a1310b7fbf224c78805a02518666c0239dff706cb3156b748
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 365
---

# MDN — AudioParam: setValueCurveAtTime() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [BaseAudioContext: currentTime property](Web-API-BaseAudioContext-currentTime--326c9e421a.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) · [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/setValueCurveAtTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparam/setvaluecurveattime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparam/setvaluecurveattime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioParam.setValueCurveAtTime`

## Reference text

The
**`setValueCurveAtTime()`** method of the
[AudioParam](Web-API-AudioParam--969f837bc1.md) interface schedules the parameter's value to change
following a curve defined by a list of values.

The curve is a linear
interpolation between the sequence of values defined in an array of floating-point
values, which are scaled to fit into the given interval starting at
`startTime` and a specific duration.

## Syntax

```js-nolint
setValueCurveAtTime(values, startTime, duration)
```

### Parameters

- `values`
  - : An array of floating-point numbers representing the value curve the
    [AudioParam](Web-API-AudioParam--969f837bc1.md) will change through along the specified
    `duration`. Every value in the array must be a finite number; if any value
    is `NaN`, `Infinity`, or `-Infinity`, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) exception is thrown.
- `startTime`
  - : A double representing the time (in seconds) after the [AudioContext](Web-API-AudioContext--93abcf6983.md)
    was first created that the change in value will happen. If this value is lower than
    [AudioContext.currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md), it is clamped to `currentTime`.
- `duration`
  - : A double representing the total time (in seconds) over which the parameter's
    `value` will change following the specified curve. The specified values are
    spaced equally along this duration.

### Return value

A reference to this `AudioParam` object. Some older browser implementations
of this interface return `undefined`.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified array of `values` has fewer than 2 items in it.
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the specified `startTime` is either negative or a non-finite value, or
    `duration` is not a finite, strictly positive number.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if one or more of the values in the `values` array is non-finite. Non-finite
    values are `NaN`, `Infinity`, and `-Infinity`.

## Usage notes

When the parameter's value finishes following the curve, its value is guaranteed to
match the last value in the set of values specified in the `values`
parameter.

> [!NOTE]
> Some early implementations of the Web Audio API did not ensure
> this to be the case, causing unexpected results.

## Examples

In this example, we have a media source with a single button (see the [webaudio-examples repo](https://github.com/mdn/webaudio-examples/blob/main/audio-param/index.html) for the source code, or [view the example live](https://mdn.github.io/webaudio-examples/audio-param/).) When this button is pressed, `setValueCurveAtTime()` is used to
change the gain value between the values contained in the waveArray array:

```js
// create audio context
const audioCtx = new AudioContext();

// set basic variables for example
const myAudio = document.querySelector("audio");

const valueCurve = document.querySelector(".value-curve");

// Create a MediaElementAudioSourceNode
// Feed the HTMLMediaElement into it
const source = audioCtx.createMediaElementSource(myAudio);

// Create a gain node and set its gain value to 0.5
const gainNode = audioCtx.createGain();
gainNode.gain.value = 0.5;
const currGain = gainNode.gain.value;

// connect the AudioBufferSourceNode to the gainNode
// and the gainNode to the destination
source.connect(gainNode);
gainNode.connect(audioCtx.destination);

// set button to do something onclick

const waveArray = new Float32Array(9);
waveArray[0] = 0.5;
waveArray[1] = 1;
waveArray[2] = 0.5;
waveArray[3] = 0;
waveArray[4] = 0.5;
waveArray[5] = 1;
waveArray[6] = 0.5;
waveArray[7] = 0;
waveArray[8] = 0.5;

valueCurve.onclick = () => {
  gainNode.gain.setValueCurveAtTime(waveArray, audioCtx.currentTime, 2);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/setValueCurveAtTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/setValueCurveAtTime)

Versions before Chrome 46 use nearest neighbor instead of linear interpolation.

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
