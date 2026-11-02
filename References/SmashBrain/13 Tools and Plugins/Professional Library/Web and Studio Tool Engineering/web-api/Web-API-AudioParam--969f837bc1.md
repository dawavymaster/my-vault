---
title: MDN — AudioParam
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioParam
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f87c0b7da2558859fe7a0d5f8bee33cd36fd1398f47aa85692486651f499ba6e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 594
---

# MDN — AudioParam

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam: exponentialRampToValueAtTime() method](Web-API-AudioParam-exponentialRampToValueAtTime--28e876fe12.md) · [AudioParam: linearRampToValueAtTime() method](Web-API-AudioParam-linearRampToValueAtTime--03bbe42659.md) · [AudioParam: setTargetAtTime() method](Web-API-AudioParam-setTargetAtTime--c9ea8da74f.md) · [AudioParam: setValueAtTime() method](Web-API-AudioParam-setValueAtTime--dad0563cc2.md) · [AudioParam: setValueCurveAtTime() method](Web-API-AudioParam-setValueCurveAtTime--beae21535e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparam/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparam/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioParam`

## Reference text

The Web Audio API's `AudioParam` interface represents an audio-related parameter, usually a parameter of an [AudioNode](Web-API-AudioNode--a6e726fdda.md) (such as [GainNode.gain](https://developer.mozilla.org/en-US/docs/Web/API/GainNode/gain)).

An `AudioParam` can be set to a specific value or a change in value, and can be scheduled to happen at a specific time and following a specific pattern.

Each `AudioParam` has a list of events, initially empty, that define when and how values change. When this list is not empty, changes using the `AudioParam.value` attributes are ignored. This list of events allows us to schedule changes that have to happen at very precise times, using arbitrary timeline-based automation curves. The time used is the one defined in [AudioContext.currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md).

## AudioParam types

There are two `AudioParam` kinds: _a-rate_ and _k-rate_ parameters. Each [AudioNode](Web-API-AudioNode--a6e726fdda.md) defines which of its parameters are _a-rate_ or _k-rate_ in the spec.

### a-rate

An _a-rate_ `AudioParam` takes the current audio parameter value for each [sample frame](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) of the audio signal.

### k-rate

A _k-rate_ `AudioParam` uses the same initial audio parameter value for the whole block processed; that is, 128 sample frames. In other words, the same value applies to every frame in the audio as it's processed by the node.

## Instance properties

- [AudioParam.defaultValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/defaultValue) *[read-only]*
  - : Represents the initial value of the attribute as defined by the specific [AudioNode](Web-API-AudioNode--a6e726fdda.md) creating the `AudioParam`.
- [AudioParam.maxValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/maxValue) *[read-only]*
  - : Represents the maximum possible value for the parameter's nominal (effective) range.
- [AudioParam.minValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/minValue) *[read-only]*
  - : Represents the minimum possible value for the parameter's nominal (effective) range.
- [AudioParam.value](Web-API-AudioParam-value--b7e665ae42.md)
  - : Represents the parameter's current value as of the current time; initially set to the value of [defaultValue](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/defaultValue).

## Instance methods

- [AudioParam.setValueAtTime()](Web-API-AudioParam-setValueAtTime--dad0563cc2.md)
  - : Schedules an instant change to the value of the `AudioParam` at a precise time, as measured against [AudioContext.currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md). The new value is given by the `value` parameter.
- [AudioParam.linearRampToValueAtTime()](Web-API-AudioParam-linearRampToValueAtTime--03bbe42659.md)
  - : Schedules a gradual linear change in the value of the `AudioParam`. The change starts at the time specified for the _previous_ event, follows a linear ramp to the new value given in the `value` parameter, and reaches the new value at the time given in the `endTime` parameter.
- [AudioParam.exponentialRampToValueAtTime()](Web-API-AudioParam-exponentialRampToValueAtTime--28e876fe12.md)
  - : Schedules a gradual exponential change in the value of the `AudioParam`. The change starts at the time specified for the _previous_ event, follows an exponential ramp to the new value given in the `value` parameter, and reaches the new value at the time given in the `endTime` parameter.
- [AudioParam.setTargetAtTime()](Web-API-AudioParam-setTargetAtTime--c9ea8da74f.md)
  - : Schedules the start of a change to the value of the `AudioParam`. The change starts at the time specified in `startTime` and exponentially moves towards the value given by the `target` parameter. The exponential decay rate is defined by the `timeConstant` parameter, which is a time measured in seconds.
- [AudioParam.setValueCurveAtTime()](Web-API-AudioParam-setValueCurveAtTime--beae21535e.md)
  - : Schedules the values of the `AudioParam` to follow a set of values, defined by an array of floating-point numbers scaled to fit into the given interval, starting at a given start time and spanning a given duration of time.
- [AudioParam.cancelScheduledValues()](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/cancelScheduledValues)
  - : Cancels all scheduled future changes to the `AudioParam`.
- [AudioParam.cancelAndHoldAtTime()](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/cancelAndHoldAtTime)
  - : Cancels all scheduled future changes to the `AudioParam` but holds its value at a given time until further changes are made using other methods.

## Examples

First, a basic example showing a [GainNode](Web-API-GainNode--2168985175.md) having its `gain` value set. `gain` is an example of an _a-rate_ `AudioParam`, as the value can potentially be set differently for each sample frame of the audio.

```js
const audioCtx = new AudioContext();

const gainNode = audioCtx.createGain();
gainNode.gain.value = 0;
```

Next, an example showing a [DynamicsCompressorNode](Web-API-DynamicsCompressorNode--dd67f82b08.md) having some param values manipulated. These are examples of _k-rate_ `AudioParam` types, as the values are set for the entire audio block at once.

```js
const compressor = audioCtx.createDynamicsCompressor();
compressor.threshold.setValueAtTime(-50, audioCtx.currentTime);
compressor.knee.setValueAtTime(40, audioCtx.currentTime);
compressor.ratio.setValueAtTime(12, audioCtx.currentTime);
compressor.attack.setValueAtTime(0, audioCtx.currentTime);
compressor.release.setValueAtTime(0.25, audioCtx.currentTime);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
