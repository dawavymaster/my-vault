---
title: 'MDN — PeriodicWave: PeriodicWave() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PeriodicWave/PeriodicWave
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 04ac83d7d8bdba77d6145a4056ba5baed023629c80ef68a87b6d2b4bf331c23f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — PeriodicWave: PeriodicWave() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [BaseAudioContext: createPeriodicWave() method](Web-API-BaseAudioContext-createPeriodicWave--75338caa9b.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) · [Basic concepts behind Web Audio API](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicWave/PeriodicWave) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/periodicwave/periodicwave/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/periodicwave/periodicwave/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PeriodicWave.PeriodicWave`

## Reference text

The **`PeriodicWave()`** constructor of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) creates a new
[PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md) object instance.

## Syntax

```js-nolint
new PeriodicWave(context)
new PeriodicWave(context, options)
```

### Parameters

- `context`
  - : A [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) representing the audio context you want the node
    to be associated with.
- `options` *[optional]*
  - : A
    [`PeriodicWaveOptions`](https://webaudio.github.io/web-audio-api/#idl-def-PeriodicWaveOptions)
    dictionary object defining the properties you want the `PeriodicWave` to
    have (It also inherits the options defined in the [PeriodicWaveConstraints](https://webaudio.github.io/web-audio-api/#idl-def-PeriodicWaveConstraints)
    dictionary.):
    - `real`
      - : A [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) containing the cosine terms
        that you want to use to form the wave (equivalent to the `real`
        parameter of [BaseAudioContext.createPeriodicWave](Web-API-BaseAudioContext-createPeriodicWave--75338caa9b.md)).
    - `imag`
      - : A [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) containing the sine terms that
        you want to use to form the wave (equivalent to the `imag` parameter of
        [BaseAudioContext.createPeriodicWave](Web-API-BaseAudioContext-createPeriodicWave--75338caa9b.md)).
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

A new [PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md) object instance.

## Examples

```js
const real = new Float32Array(2);
const imag = new Float32Array(2);
const ac = new AudioContext();

real[0] = 0;
imag[0] = 0;
real[1] = 1;
imag[1] = 0;

const wave = new PeriodicWave(ac, {
  real,
  imag,
  disableNormalization: false,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicWave/PeriodicWave)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicWave/PeriodicWave)
