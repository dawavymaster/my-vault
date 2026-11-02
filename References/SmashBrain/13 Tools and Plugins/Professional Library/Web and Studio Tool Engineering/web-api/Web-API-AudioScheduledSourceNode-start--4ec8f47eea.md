---
title: 'MDN — AudioScheduledSourceNode: start() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/start
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 15f559c072cb15baeb486240800d1d5f3b3b18ce7c8124e2fab7df7bd6a1ce8c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — AudioScheduledSourceNode: start() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) · [AudioScheduledSourceNode: stop() method](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md) · [BaseAudioContext: currentTime property](Web-API-BaseAudioContext-currentTime--326c9e421a.md) · [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/start) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioscheduledsourcenode/start/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioscheduledsourcenode/start/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioScheduledSourceNode.start`

## Reference text

The `start()` method on [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) schedules a sound to begin playback at the specified time.
If no time is specified, then the sound begins playing immediately.

## Syntax

```js-nolint
start()
start(when)
```

### Parameters

- `when` *[optional]*
  - : The time, in seconds, at which the sound should begin to play. This value is
    specified in the same time coordinate system as the [AudioContext](Web-API-AudioContext--93abcf6983.md) is
    using for its [currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md) attribute. A
    value of 0 (or omitting the `when` parameter entirely) causes the sound to
    start playback immediately.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the node has already been started. This error occurs even if the node is no longer
    running because of a prior call to [stop()](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md).
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the value specified for `when` is negative.

## Examples

This example demonstrates how to create an [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) which is
scheduled to start playing in 2 seconds and stop playing 1 second after that. The times
are calculated by adding the desired number of seconds to the context's current time
stamp returned by [AudioContext.currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md).

```js
context = new AudioContext();
osc = context.createOscillator();
osc.connect(context.destination);

/* Schedule the start and stop times for the oscillator */

osc.start(context.currentTime + 2);
osc.stop(context.currentTime + 3);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/start)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/start)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [stop()](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md)
- [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)
- [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md)
- [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md)
- [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md)
