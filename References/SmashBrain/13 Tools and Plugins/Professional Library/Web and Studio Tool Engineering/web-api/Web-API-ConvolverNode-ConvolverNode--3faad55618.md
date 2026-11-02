---
title: 'MDN — ConvolverNode: ConvolverNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ConvolverNode/ConvolverNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 62f6d257d96eb798ee96030a31b81bbf64f98dd132aee628b06f13f2bb3efb91
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — ConvolverNode: ConvolverNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [ConvolverNode](Web-API-ConvolverNode--75c87d3947.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ConvolverNode/ConvolverNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/convolvernode/convolvernode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/convolvernode/convolvernode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ConvolverNode.ConvolverNode`

## Reference text

The **`ConvolverNode()`** constructor of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) creates a new
[ConvolverNode](Web-API-ConvolverNode--75c87d3947.md) object instance.

## Syntax

```js-nolint
new ConvolverNode(context, options)
```

### Parameters

- `context`
  - : A reference to an [AudioContext](Web-API-AudioContext--93abcf6983.md).
- `options` *[optional]*
  - : Options are as follows:
    - `buffer`
      - : A mono, stereo, or
        4-channel [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) containing the
        (possibly multichannel) impulse response used by the `ConvolverNode`
        to create the reverb effect.
    - `disableNormalization`
      - : A boolean value controlling
        whether the impulse response from the buffer will be scaled by an equal-power
        normalization, or not. The default is `false`.
    - `channelCount`
      - : Represents an integer used to determine how many channels are used
        when [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) connections to any inputs to the node.
        (See [AudioNode.channelCount](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCount) for more information.)
        Its usage and precise definition depend on the value of `channelCountMode`.
    - `channelCountMode`
      - : Represents an enumerated value describing the way channels must be matched between the node's inputs and outputs.
        (See [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md) for more information including default values.)
    - `channelInterpretation`
      - : Represents an enumerated value describing the meaning of the channels.
        This interpretation will define how audio [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) will happen.
        The possible values are `"speakers"` or `"discrete"`.
        (See [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md) for more information including default values.)

### Return value

A new [ConvolverNode](Web-API-ConvolverNode--75c87d3947.md) object instance.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the referenced [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) does not have the
    correct number of channels, or it has a different sample rate to the
    associated [AudioContext](Web-API-AudioContext--93abcf6983.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ConvolverNode/ConvolverNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ConvolverNode/ConvolverNode)
