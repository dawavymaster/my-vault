---
title: 'MDN — AnalyserNode: AnalyserNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/AnalyserNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: abdcde23befb29184df3a829a9fdba2150f9d8f2357a38012314e0599c880f1b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — AnalyserNode: AnalyserNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/AnalyserNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/analysernode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/analysernode/analysernode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.AnalyserNode.AnalyserNode`

## Reference text

The **`AnalyserNode()`** constructor of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) creates a new [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) object instance.

## Syntax

```js-nolint
new AnalyserNode(context)
new AnalyserNode(context, options)
```

### Parameters

- `context`
  - : A reference to an [AudioContext](Web-API-AudioContext--93abcf6983.md) or [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md).
- `options` *[optional]*
  - : An object with the following properties, all optional:
    - `fftSize`
      - : The desired initial size of the [FFT](https://en.wikipedia.org/wiki/Fast_Fourier_transform) for [frequency-domain](https://en.wikipedia.org/wiki/Frequency_domain) analysis.
        The default is `2048`.
    - `maxDecibels`
      - : The desired initial maximum power in [dB](https://en.wikipedia.org/wiki/Decibel) for FFT analysis.
        The default is `-30`.
    - `minDecibels`
      - : The desired initial minimum power in dB for FFT analysis.
        The default is `-100`.
    - `smoothingTimeConstant`
      - : The desired initial smoothing constant for the FFT analysis. The default is `0.8`.
    - `channelCount`
      - : Represents an integer used to determine how many channels are used when [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) connections to any inputs to the node. (See
        [AudioNode.channelCount](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCount) for more information.) Its usage and precise
        definition depend on the value of `channelCountMode`.
    - `channelCountMode`
      - : Represents an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) value describing the way channels must be matched between
        the node's inputs and outputs. (See [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md) for more
        information including default values.)
    - `channelInterpretation`
      - : Represents an enumerated value describing the meaning of the channels. This
        interpretation will define how audio [up-mixing and down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) will happen.
        The possible values are `"speakers"` or `"discrete"`. (See
        [AudioNode.channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md) for more information including default
        values.)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/AnalyserNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/AnalyserNode)

## See also

- [BaseAudioContext.createAnalyser()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createAnalyser), the equivalent factory method
