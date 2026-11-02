---
title: 'MDN — AudioBufferSourceNode: start() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/start
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d2939f69831b2311b567ab0f08f8c7e2c95e238382f9b260d68f0e8d17c5d934
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 425
---

# MDN — AudioBufferSourceNode: start() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioBufferSourceNode: loopEnd property](Web-API-AudioBufferSourceNode-loopEnd--4884bffb2b.md) · [AudioBufferSourceNode: playbackRate property](Web-API-AudioBufferSourceNode-playbackRate--87dbfcc57c.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioScheduledSourceNode: stop() method](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md) · [BaseAudioContext: currentTime property](Web-API-BaseAudioContext-currentTime--326c9e421a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/start) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/start/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/start/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioBufferSourceNode.start`

## Reference text

The `start()` method of the [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md)
Interface is used to schedule playback of the audio data contained in the buffer, or
to begin playback immediately.

## Syntax

```js-nolint
start(when)
start(when, offset)
start(when, offset, duration)
```

### Parameters

- `when` *[optional]*
  - : The time, in seconds, at which the sound should begin to play, in the same time
    coordinate system used by the [AudioContext](Web-API-AudioContext--93abcf6983.md). If `when` is
    less than [AudioContext.currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md), or if it's 0, the sound begins to
    play at once. **The default value is 0.**
- `offset` *[optional]*
  - : An offset, specified as the number of seconds in the same time coordinate system as
    the `AudioContext`, to the time within the audio buffer that playback
    should begin. For example, to start playback halfway through a 10-second audio clip,
    `offset` should be 5. The default value, 0, will begin playback at the
    beginning of the audio buffer, and offsets past the end of the audio which will be
    played (based on the audio buffer's [duration](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/duration)
    and/or the [loopEnd](Web-API-AudioBufferSourceNode-loopEnd--4884bffb2b.md) property) are
    silently clamped to the maximum value allowed. The computation of the offset into the
    sound is performed using the sound buffer's natural sample rate, rather than the
    current playback rate, so even if the sound is playing at twice its normal speed, the
    midway point through a 10-second audio buffer is still 5.
- `duration` *[optional]*
  - : The duration of the audio data to be played, specified as seconds of total buffer content.
    If this parameter isn't specified, the sound plays until it reaches its natural conclusion or
    is stopped using the [stop()](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md) method. The
    value is independent of the [AudioBufferSourceNode.playbackRate](Web-API-AudioBufferSourceNode-playbackRate--87dbfcc57c.md), so e.g., a
    `duration` of 2 seconds with a `playbackRate` of `2` will play 2 seconds of the source,
    producing a 1 second audio output.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if a negative value was specified for one or more of the three time parameters. Please
    don't attempt to tamper with the laws of temporal physics.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `start()` has already been called. You can only call this function once
    during the lifetime of an `AudioBufferSourceNode`.

## Examples

The most simple example just starts the audio buffer playing from the beginning — you
don't need to specify any parameters in this case:

```js
source.start();
```

The following more complex example will, 1 second from now, start playing 10 seconds
worth of sound starting 3 seconds into the audio buffer.

```js
source.start(audioCtx.currentTime + 1, 3, 10);
```

> [!NOTE]
> For a more complete example showing `start()` in use, check out our [AudioContext.decodeAudioData()](Web-API-BaseAudioContext-decodeAudioData--793373dbaa.md) example. You can also [try the example live](https://mdn.github.io/webaudio-examples/decode-audio-data/promise/), and have a look at [the example source](https://github.com/mdn/webaudio-examples/tree/main/decode-audio-data).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/start)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/start)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
