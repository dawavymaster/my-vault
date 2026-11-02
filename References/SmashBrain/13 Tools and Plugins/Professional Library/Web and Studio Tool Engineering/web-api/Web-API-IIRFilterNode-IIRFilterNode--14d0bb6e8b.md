---
title: 'MDN — IIRFilterNode: IIRFilterNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IIRFilterNode/IIRFilterNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c6a0c2ebfe994eb7e19660b9f2ba1b3bac61a7769ae36e158252e4ce0e3a25b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — IIRFilterNode: IIRFilterNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) · [Basic concepts behind Web Audio API](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IIRFilterNode/IIRFilterNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/iirfilternode/iirfilternode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/iirfilternode/iirfilternode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.IIRFilterNode.IIRFilterNode`

## Reference text

The **`IIRFilterNode()`** constructor
of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) creates a new
[IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md) object which an [AudioNode](Web-API-AudioNode--a6e726fdda.md) processor
which implements a general infinite impulse response filter.

## Syntax

```js-nolint
new IIRFilterNode(context, options)
```

### Parameters

- `context`
  - : A reference to an [AudioContext](Web-API-AudioContext--93abcf6983.md).
- `options`
  - : Options are as follows:
    - `feedforward`
      - : A sequence of feedforward coefficients.
    - `feedback`
      - : A sequence of feedback coefficients.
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

Unlike other nodes in the Web Audio API, the options passed into the IIR
filter upon creation are not optional. The filter needs these values to work and with
the vast range of filters available, there is no default.

### Return value

A new [IIRFilterNode](Web-API-IIRFilterNode--72c3015313.md) object instance.

## Examples

```js
let feedForward = [0.00020298, 0.0004059599, 0.00020298];
let feedBackward = [1.0126964558, -1.9991880801, 0.9873035442];

const audioCtx = new AudioContext();

const iirFilter = new IIRFilterNode(audioCtx, {
  feedforward: feedForward,
  feedback: feedBackward,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IIRFilterNode/IIRFilterNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IIRFilterNode/IIRFilterNode)
