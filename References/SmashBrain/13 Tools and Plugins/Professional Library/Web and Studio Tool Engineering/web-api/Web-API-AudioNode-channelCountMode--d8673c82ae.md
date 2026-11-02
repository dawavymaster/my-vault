---
title: 'MDN — AudioNode: channelCountMode property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCountMode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c893cdcae256f51e69e245a57608843558b3497653cd5205f0182b557a1ec48
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — AudioNode: channelCountMode property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md) · [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) · [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md) · [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCountMode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audionode/channelcountmode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audionode/channelcountmode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioNode.channelCountMode`

## Reference text

The `channelCountMode` property of the [AudioNode](Web-API-AudioNode--a6e726fdda.md) interface represents an enumerated value describing the way channels must be matched between the node's inputs and outputs.

## Value

The possible values of the `channelCountMode` enumerated value, and their meanings are:

- `max`
  - : The number of channels is equal to the maximum number of channels of all connections.
    In this case, `channelCount` is ignored and only up-mixing happens.

    The following AudioNode children default to this value: [GainNode](Web-API-GainNode--2168985175.md), [DelayNode](Web-API-DelayNode--47cd795a4f.md), [ScriptProcessorNode](https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode), [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md), [WaveShaperNode](Web-API-WaveShaperNode--84212a7e23.md).

- `clamped-max`
  - : The number of channels is equal to the maximum number of channels of all connections, clamped to the value of `channelCount`.

    The following AudioNode children default to this value: [PannerNode](Web-API-PannerNode--d900ac92c3.md), [ConvolverNode](Web-API-ConvolverNode--75c87d3947.md), [DynamicsCompressorNode](Web-API-DynamicsCompressorNode--dd67f82b08.md)

- `explicit`
  - : The number of channels is defined by the value of `channelCount`.

    The following AudioNode children default to this value: [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md), [AnalyserNode](Web-API-AnalyserNode--2bf48df6e3.md), [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md), [ChannelMergerNode](Web-API-ChannelMergerNode--ff496ca00b.md)

> [!NOTE]
> In older versions of the spec, the default for a [ChannelSplitterNode](Web-API-ChannelSplitterNode--f9d08c33ab.md) was `max`.

## Examples

```js
const audioCtx = new AudioContext();

const oscillator = audioCtx.createOscillator();
const gainNode = audioCtx.createGain();

oscillator.connect(gainNode);
gainNode.connect(audioCtx.destination);

oscillator.channelCountMode = "explicit";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCountMode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCountMode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
