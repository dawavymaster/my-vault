---
title: 'MDN — DelayNode: DelayNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DelayNode/DelayNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a11622cd156672b35db41dad24e12b74b2307f5eaec269dbb87b95d1ab0dc66d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — DelayNode: DelayNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [DelayNode](Web-API-DelayNode--47cd795a4f.md) · [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) · [Basic concepts behind Web Audio API](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DelayNode/DelayNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/delaynode/delaynode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/delaynode/delaynode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.DelayNode.DelayNode`

## Reference text

The **`DelayNode()`**
constructor of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
creates a new [DelayNode](Web-API-DelayNode--47cd795a4f.md) object with a delay-line; an AudioNode
audio-processing module that causes a delay between the arrival of an input data, and
its propagation to the output.

## Syntax

```js-nolint
new DelayNode(context)
new DelayNode(context, options)
```

### Parameters

- `context`
  - : A reference to an [AudioContext](Web-API-AudioContext--93abcf6983.md) or [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md).
- `options` *[optional]*
  - : An object specifying the delay node options. Can contain the following members:
    - `delayTime`
      - : The initial delay time for the node, in seconds. The
        default is `0`.
    - `maxDelayTime`
      - : The maximum delay time for the node, in seconds.
        Defaults to `1`.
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

A new [DelayNode](Web-API-DelayNode--47cd795a4f.md) object instance.

## Examples

```js
const audioCtx = new AudioContext();
const delayNode = new DelayNode(audioCtx, {
  delayTime: 0.5,
  maxDelayTime: 2,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DelayNode/DelayNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DelayNode/DelayNode)
