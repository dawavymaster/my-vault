---
title: 'MDN — AudioBufferSourceNode: AudioBufferSourceNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/AudioBufferSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 19a366be87dfa277989205faf14e7219197632a9866867c412ed977d849297e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 490
---

# MDN — AudioBufferSourceNode: AudioBufferSourceNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [Basic concepts behind Web Audio API](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/AudioBufferSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/audiobuffersourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffersourcenode/audiobuffersourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.AudioBufferSourceNode.AudioBufferSourceNode`

## Reference text

The **`AudioBufferSourceNode()`**
constructor creates a new [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) object instance.

## Syntax

```js-nolint
new AudioBufferSourceNode(context, options)
```

### Parameters

- `context`
  - : A reference to an [AudioContext](Web-API-AudioContext--93abcf6983.md).
- `options` *[optional]*
  - : Options are as follows:
    - `buffer`
      - : An instance of [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) to be played.
    - `detune`
      - : A value in cents to modulate the speed of audio stream rendering. Its nominal range is (-∞ to +∞). The default is `0`.
    - `loop`
      - : A boolean indicating whether the audio should play in a loop.
        The default is `false`. If the loop is dynamically modified during
        playback, the new value will take effect on the next processing block of audio.
    - `loopEnd`
      - : An optional value, in seconds, where looping should end if
        the loop attribute is `true`. The default is `0`. Its value
        is exclusive to the content of the loop. The sample frames, comprising the loop,
        run from the values `loopStart` to
        `loopEnd`-(1/`sampleRate`). It's sensible to set this to a
        value between 0 and the duration of the buffer. If `loopEnd` is less
        than 0, looping will end at 0. If `loopEnd` is greater than the
        duration of the buffer, looping will end at the end of the buffer. This attribute
        is converted to an exact sample frame offset within the buffer, by multiplying by
        the buffer's sample rate and rounding to the nearest integer value. Thus, its
        behavior is independent of the value of the `playbackRate` parameter.
    - `loopStart`
      - : An optional value in seconds, where looping should begin
        if the loop attribute is `true`. The default is `0`. It's
        sensible to set this to a value between 0 and the duration of the buffer. If
        `loopStart` is less than 0, looping will begin at 0. If
        `loopStart` is greater than the duration of the buffer, looping will
        begin at the end of the buffer. This attribute is converted to an exact sample
        frame offset within the buffer, by multiplying by the buffer's sample rate and
        rounding to the nearest integer value. Thus, its behavior is independent of the
        value of the `playbackRate` parameter.
    - `playbackRate`
      - : The speed at which to render the audio stream. Its
        default value is `1`. This parameter is k-rate. This is a compound
        parameter with detune. Its nominal range is (-∞ to +∞).
    - `channelCount`
      - : Represents an integer used to determine how many channels are used when [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) connections to any inputs to the node. (See
        [AudioNode.channelCount](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCount) for more information.) Its usage and precise
        definition depend on the value of `channelCountMode`.
    - `channelCountMode`
      - : Represents an enumerated value describing the way channels must be matched between
        the node's inputs and outputs. (See [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md) for more
        information including default values.)
    - `channelInterpretation`
      - : Represents an enumerated value describing the meaning of the channels. This
        interpretation will define how audio [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) will happen.
        The possible values are `"speakers"` or `"discrete"`. (See
        [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md) for more information including default
        values.)

### Return value

A new [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) object instance.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/AudioBufferSourceNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/AudioBufferSourceNode)
