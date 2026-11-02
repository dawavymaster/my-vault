---
title: 'MDN — OscillatorNode: setPeriodicWave() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/setPeriodicWave
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a91d5da61bc97534de736ee9024c5a3401fa376ed829fa14eb186ed362f4a9a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — OscillatorNode: setPeriodicWave() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BaseAudioContext: createPeriodicWave() method](Web-API-BaseAudioContext-createPeriodicWave--75338caa9b.md) · [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) · [OscillatorNode: type property](Web-API-OscillatorNode-type--9ed596ed0d.md) · [PeriodicWave: PeriodicWave() constructor](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/setPeriodicWave) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oscillatornode/setperiodicwave/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oscillatornode/setperiodicwave/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.OscillatorNode.setPeriodicWave`

## Reference text

The **`setPeriodicWave()`** method of the [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) interface is used to point to a [PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md)
defining a periodic waveform that can be used to shape the oscillator's output, when
[type](Web-API-OscillatorNode-type--9ed596ed0d.md) is `custom`.

## Syntax

```js-nolint
setPeriodicWave(wave)
```

### Parameters

- `wave`
  - : A [PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md) object representing the waveform to use as the shape
    of the oscillator's output.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The following example illustrates simple usage of `createPeriodicWave()`,
recreating a sine wave from a periodic wave.

```js
const real = new Float32Array(2);
const imag = new Float32Array(2);
const ac = new AudioContext();
const osc = ac.createOscillator();

real[0] = 0;
imag[0] = 0;
real[1] = 1;
imag[1] = 0;

const wave = ac.createPeriodicWave(real, imag);

osc.setPeriodicWave(wave);

osc.connect(ac.destination);

osc.start();
osc.stop(2);
```

This works because a sound that contains only a fundamental tone is by definition a
sine wave.

Here, we create a [PeriodicWave](Web-API-PeriodicWave-PeriodicWave--55da37b73b.md) with two values. The first value is the DC
offset, which is the value at which the oscillator starts. 0 is good here, because we
want to start the curve at the middle of the \[-1.0; 1.0] range.

The second and subsequent values are sine and cosine components. You can think of it as
the result of a Fourier transform, where you get frequency domain values from time
domain value. Here, with `createPeriodicWave()`, you specify the frequencies,
and the browser performs an inverse Fourier transform to get a time domain buffer for
the frequency of the oscillator. Here, we only set one component at full volume (1.0) on
the fundamental tone, so we get a sine wave.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/setPeriodicWave)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/setPeriodicWave)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [AudioContext.createPeriodicWave](Web-API-BaseAudioContext-createPeriodicWave--75338caa9b.md)
