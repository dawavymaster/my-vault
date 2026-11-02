---
title: 'MDN — GainNode: GainNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GainNode/GainNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4dffbfebd2fd487d16b723a3e91b30f5412c732d8f2279dfd3aa943e285a85fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — GainNode: GainNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [AudioNode: channelInterpretation property](Web-API-AudioNode-channelInterpretation--beee5da308.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [GainNode](Web-API-GainNode--2168985175.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GainNode/GainNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gainnode/gainnode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gainnode/gainnode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.GainNode.GainNode`

## Reference text

The **`GainNode()`** constructor of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) creates a new
[GainNode](Web-API-GainNode--2168985175.md) object which is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that represents a
change in volume.

## Syntax

```js-nolint
new GainNode(context, options)
```

### Parameters

- `context`
  - : A reference to a [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md), e.g., an [AudioContext](Web-API-AudioContext--93abcf6983.md).
- `options` *[optional]*
  - : Options are as follows:
    - `gain`
      - : The amount of gain to apply. This parameter is a- `rate`
        and it's nominal range is (-∞,+∞). The default is `1`.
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
        [AudioNode.channelInterpretation](Web-API-AudioNode-channelInterpretation--beee5da308.md) for more information including default
        values.)

### Return value

A new [GainNode](Web-API-GainNode--2168985175.md) object instance.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GainNode/GainNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GainNode/GainNode)
