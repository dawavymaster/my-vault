---
title: 'MDN — PannerNode: PannerNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/PannerNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 05425ead00b0a9b2e64a2567fbb0e778dadbd2c595c8d4b81086854d9615c121
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 397
---

# MDN — PannerNode: PannerNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PannerNode](Web-API-PannerNode--d900ac92c3.md) · [PannerNode: distanceModel property](Web-API-PannerNode-distanceModel--07d8014475.md) · [PannerNode: orientationX property](Web-API-PannerNode-orientationX--90917b5f72.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/PannerNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/pannernode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pannernode/pannernode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PannerNode.PannerNode`

## Reference text

The **`PannerNode()`** constructor of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) creates a new [PannerNode](Web-API-PannerNode--d900ac92c3.md) object instance.

## Syntax

```js-nolint
new PannerNode(context)
new PannerNode(context, options)
```

### Parameters

- `context`
  - : A [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) representing the audio context you want the node to be associated with.
- `options` *[optional]*
  - : A [`PannerOptions`](https://webaudio.github.io/web-audio-api/#idl-def-PannerOptions) dictionary object defining the properties you want the `PannerNode` to have:
    - `panningModel`
      - : The [PannerNode.panningModel](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/panningModel) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `equalpower`.)
    - `distanceModel`
      - : The [PannerNode.distanceModel](Web-API-PannerNode-distanceModel--07d8014475.md) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `inverse`.)
    - `positionX`
      - : The [PannerNode.positionX](Web-API-PannerNode-positionX--17c078e7ad.md) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `0`.)
    - `positionY`
      - : The [PannerNode.positionY](Web-API-PannerNode-positionY--cdce9253e2.md) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `0`.)
    - `positionZ`
      - : The [PannerNode.positionZ](Web-API-PannerNode-positionZ--687ccdc6dd.md) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `0`.)
    - `orientationX`
      - : The [PannerNode.orientationX](Web-API-PannerNode-orientationX--90917b5f72.md) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `1`.)
    - `orientationY`
      - : The [PannerNode.orientationY](Web-API-PannerNode-orientationY--ade85b04cd.md) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `0`.)
    - `orientationZ`
      - : The [PannerNode.orientationZ](Web-API-PannerNode-orientationZ--bd2b36fc98.md) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `0`.)
    - `refDistance`
      - : The [PannerNode.refDistance](Web-API-PannerNode-refDistance--2c5eea4b03.md) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have. The default is `1`, and negative values are not allowed.
    - `maxDistance`
      - : The [PannerNode.maxDistance](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/maxDistance) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have. The default is `10000`, and non-positive values are not allowed.
    - `rolloffFactor`
      - : The [PannerNode.rolloffFactor](Web-API-PannerNode-rolloffFactor--b1d50f62a2.md) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have. The default is `1`, and negative values are not allowed.
    - `coneInnerAngle`
      - : The [PannerNode.coneInnerAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneInnerAngle) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `360`.)
    - `coneOuterAngle`
      - : The [PannerNode.coneOuterAngle](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneOuterAngle) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have (the default is `360`.)
    - `coneOuterGain`
      - : The [PannerNode.coneOuterGain](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/coneOuterGain) you want the [PannerNode](Web-API-PannerNode--d900ac92c3.md) to have. The default is `0`, and its value can be in the range 0–1.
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

### Exceptions

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the `refDistance`, `maxDistance`, or `rolloffFactor` properties have been given a value that is outside the accepted range.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `coneOuterGain` property has been given a value outside the accepted range (0–1).

## Examples

```js
const ctx = new AudioContext();

const options = {
  positionX: 1,
  maxDistance: 5000,
};

const myPanner = new PannerNode(ctx, options);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/PannerNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/PannerNode)
