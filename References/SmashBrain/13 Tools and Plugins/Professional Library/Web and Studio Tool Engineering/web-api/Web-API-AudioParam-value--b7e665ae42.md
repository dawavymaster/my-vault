---
title: 'MDN — AudioParam: value property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/value
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd0b16715031e04487ab2d29bf81b0f102b1914903c1d58c804dc592e0daba47
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 471
---

# MDN — AudioParam: value property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParam: linearRampToValueAtTime() method](Web-API-AudioParam-linearRampToValueAtTime--03bbe42659.md) · [AudioParam: setTargetAtTime() method](Web-API-AudioParam-setTargetAtTime--c9ea8da74f.md) · [AudioParam: setValueAtTime() method](Web-API-AudioParam-setValueAtTime--dad0563cc2.md) · [AudioParam: setValueCurveAtTime() method](Web-API-AudioParam-setValueCurveAtTime--beae21535e.md) · [BaseAudioContext: currentTime property](Web-API-BaseAudioContext-currentTime--326c9e421a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/value) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparam/value/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparam/value/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioParam.value`

## Reference text

The **`value`** property of the [AudioParam](Web-API-AudioParam--969f837bc1.md) interface gets or sets the value of this `AudioParam` at the current time.
Initially, the value is set to [AudioParam.defaultValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/defaultValue).

Setting `value` has the same effect as calling [AudioParam.setValueAtTime](Web-API-AudioParam-setValueAtTime--dad0563cc2.md) with the time returned by the `AudioContext`'s [currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md) property.

## Value

A floating-point [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) indicating the parameter's value as of the current time.
This value will be between the values specified by the [minValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/minValue) and [maxValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/maxValue) properties.

## Description

### Value precision and variation

The data type used internally to store `value` is a single-precision (32-bit) floating point number, while JavaScript uses 64-bit double-precision floating point numbers.
As a result, the value you read from the `value` property may not always exactly equal what you set it to.

Consider this example:

```js
const source = new AudioBufferSourceNode(/* … */);
const rate = 5.3;
source.playbackRate.value = rate;
console.log(source.playbackRate.value === rate);
```

The log output will be `false`, because the playback rate parameter, `rate`, was converted to the 32-bit floating-point number closest to 5.3, which yields 5.300000190734863.
One solution is to use the [Math.fround()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Math-fround--b6e69828e6.md) method, which returns the single-precision value equivalent to the 64-bit JavaScript value specified—when setting `value`, like this:

```js
const source = new AudioBufferSourceNode(/* … */);
const rate = Math.fround(5.3);
source.playbackRate.value = rate;
console.log(source.playbackRate.value === rate);
```

In this case, the log output will be `true`.

### Value of a property which is changing over time

The `value` of an `AudioParam` can either be fixed or can vary over time.
This is reflected by the `value` getter, which returns the value of the parameter as of the audio rendering engine's most recent **render quantum**, or moment at which audio buffers are processed and updated.
In addition to processing audio buffers, each render quantum updates the `value` of each `AudioParam` as needed given the current time and any established time-based parameter value changes.

Upon first creating the parameter, its value is set to its default value, given by [AudioParam.defaultValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/defaultValue).
This is the parameter's value at a time of 0.0 seconds, and will remain the parameter's value until the first render quantum in which the value is altered.

During each render quantum, the browser does the following things related to managing the value of a parameter:

- If the `value` setter has been used, the parameter's value is changed to the value given.
- If the current time equals or exceeds the time specified by a previous call to [setValueAtTime()](Web-API-AudioParam-setValueAtTime--dad0563cc2.md), the `value` is changed to the value passed into `setValueAtTime()`.
- If any graduated or ramped value changing methods have been called and the current time is within the time range over which the graduated change should occur, the value is updated based on the appropriate algorithm.
  These ramped or graduated value-changing methods include [linearRampToValueAtTime()](Web-API-AudioParam-linearRampToValueAtTime--03bbe42659.md), [setTargetAtTime()](Web-API-AudioParam-setTargetAtTime--c9ea8da74f.md), and [setValueCurveAtTime()](Web-API-AudioParam-setValueCurveAtTime--beae21535e.md).

Thus, the `value` of a parameter is maintained to accurately reflect the state of the parameter over time.

## Examples

This example instantly changes the volume of a [GainNode](Web-API-GainNode--2168985175.md) to 40%.

```js
const audioCtx = new AudioContext();
const gainNode = audioCtx.createGain();
gainNode.gain.value = 0.4;
// which is identical to:
gainNode.gain.setValueAtTime(0.4, audioCtx.currentTime);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/value)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/value)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
