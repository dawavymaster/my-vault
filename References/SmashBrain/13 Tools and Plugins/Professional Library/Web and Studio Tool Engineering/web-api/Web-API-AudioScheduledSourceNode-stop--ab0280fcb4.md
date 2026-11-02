---
title: 'MDN — AudioScheduledSourceNode: stop() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/stop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e7a7cb6a387b9f1e44e620633ad217f510dc1898cc53fa609e9cc8ed3746993e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — AudioScheduledSourceNode: stop() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) · [AudioScheduledSourceNode: start() method](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md) · [BaseAudioContext: currentTime property](Web-API-BaseAudioContext-currentTime--326c9e421a.md) · [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/stop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioscheduledsourcenode/stop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioscheduledsourcenode/stop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioScheduledSourceNode.stop`

## Reference text

The `stop()` method on [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) schedules a
sound to cease playback at the specified time. If no time is specified, then the sound
stops playing immediately.

Each time you call `stop()` on the same node, the specified time replaces
any previously-scheduled stop time that hasn't occurred yet. If the node has already
stopped, this method has no effect.

> [!NOTE]
> If a scheduled stop time occurs before the node's scheduled
> start time, the node never starts to play.

## Syntax

```js-nolint
stop()
stop(when)
```

### Parameters

- `when` *[optional]*
  - : The time, in seconds, at which the sound should stop playing. This value is
    specified in the same time coordinate system as the [AudioContext](Web-API-AudioContext--93abcf6983.md) is
    using for its [currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md) attribute.
    Omitting this parameter or specifying a value of 0 causes
    the sound to stop playback immediately.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the node has not been started by calling [start()](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md).
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the value specified for `when` is negative.

## Examples

This example demonstrates starting an oscillator node, scheduled to begin playing at
once and to stop playing in one second. The stop time is determined by taking the audio
context's current time from [AudioContext.currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md) and adding 1 second.

```js
context = new AudioContext();
osc = context.createOscillator();
osc.connect(context.destination);

/* Let's play a sine wave for one second. */

osc.start();
osc.stop(context.currentTime + 1);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/stop)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/stop)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [start()](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md)
- [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)
- [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md)
- [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md)
- [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md)
