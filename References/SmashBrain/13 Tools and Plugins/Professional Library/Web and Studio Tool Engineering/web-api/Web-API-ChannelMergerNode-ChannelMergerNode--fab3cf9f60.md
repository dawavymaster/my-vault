---
title: 'MDN — ChannelMergerNode: ChannelMergerNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode/ChannelMergerNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 699c32505250b4edae8114b65151d41f5ed0906884cbd05c56a410608df9eb02
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — ChannelMergerNode: ChannelMergerNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Basic concepts behind Web Audio API](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode/ChannelMergerNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channelmergernode/channelmergernode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channelmergernode/channelmergernode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ChannelMergerNode.ChannelMergerNode`

## Reference text

The **`ChannelMergerNode()`** constructor creates a new [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md) object instance.

## Syntax

```js-nolint
new ChannelMergerNode(context)
new ChannelMergerNode(context, options)
```

### Parameters

- `context`
  - : A [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) representing the audio context you want the node to be associated with.
- `options` *[optional]*
  - : An object defining the properties you want the `ChannelMergerNode` to have:
    - `numberOfInputs` *[optional]*
      - : A number defining the number of inputs the [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md) should have. If not specified, the default value used is 6.
    - `channelCount` *[optional]*
      - : An integer used to determine how many channels are used when [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) connections to any inputs to the node.
        (See [AudioNode.channelCount](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCount) for more information.)
        Its usage and precise definition depend on the value of `channelCountMode`.
    - `channelCountMode` *[optional]*
      - : A string describing the way channels must be matched between
        the node's inputs and outputs. (See [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md) for more
        information including default values.)
    - `channelInterpretation` *[optional]*
      - : A string describing the meaning of the channels.
        This interpretation will define how audio
        [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) will happen.
        The possible values are `"speakers"` or `"discrete"`.
        (See [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md) for more information including default values.)

### Return value

A new [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md) object instance.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an option such as `channelCount` or `channelCountMode` has been given an invalid value.

## Examples

```js
const ac = new AudioContext();

const options = {
  numberOfInputs: 2,
};

const myMerger = new ChannelMergerNode(ac, options);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode/ChannelMergerNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChannelMergerNode/ChannelMergerNode)
