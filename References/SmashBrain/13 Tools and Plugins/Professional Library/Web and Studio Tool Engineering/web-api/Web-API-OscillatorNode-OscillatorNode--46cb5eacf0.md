---
title: 'MDN — OscillatorNode: OscillatorNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/OscillatorNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe81bb88cfe19e90d619ae4e9064f90083737d97e81977b5135cdb9dacacf4c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 305
---

# MDN — OscillatorNode: OscillatorNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) · [PeriodicWave: PeriodicWave() constructor](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/OscillatorNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oscillatornode/oscillatornode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oscillatornode/oscillatornode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.OscillatorNode.OscillatorNode`

## Reference text

The **`OscillatorNode()`** constructor of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) creates a new
[OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) object which is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that
represents a periodic waveform, like a sine wave, optionally setting the node's
properties' values to match values in a specified object.

If the default values of the properties are acceptable, you can optionally use the
[BaseAudioContext.createOscillator()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createOscillator) factory method instead; see
[Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Syntax

```js-nolint
new OscillatorNode(context, options)
```

### Parameters

- `context`
  - : A reference to an [AudioContext](Web-API-AudioContext--93abcf6983.md).
- `options` *[optional]*
  - : An object whose properties specify the initial values for the oscillator node's
    properties. Any properties omitted from the object will take on the default value
    as documented.
    - `type`
      - : The shape of the wave produced by the node. Valid values are
        `"sine"`, `"square"`, `"sawtooth"`,
        `"triangle"` and `"custom"`. The default is
        `"sine"`.
    - `detune`
      - : A detuning value (in cents) which will offset
        the `frequency` by the given amount. Its default is 0.
    - `frequency`
      - : The frequency (in [hertz](https://en.wikipedia.org/wiki/Hertz)) of the periodic
        waveform. Its default is 440.
    - `periodicWave`
      - : An arbitrary period waveform described by a [PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md)
        object.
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

A new [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) object instance.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/OscillatorNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/OscillatorNode)
