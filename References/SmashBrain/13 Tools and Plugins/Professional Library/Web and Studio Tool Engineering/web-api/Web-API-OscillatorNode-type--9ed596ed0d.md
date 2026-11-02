---
title: 'MDN — OscillatorNode: type property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92f8c9c496824a74c73a4c3601a4d0ca6c9f4d6780c9b0234d7473ba3ba3cb7d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 219
---

# MDN — OscillatorNode: type property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) · [OscillatorNode: setPeriodicWave() method](Web-API-OscillatorNode-setPeriodicWave--f7759ebd2c.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oscillatornode/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oscillatornode/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.OscillatorNode.type`

## Reference text

The **`type`** property of the [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) interface specifies what shape of [waveform](https://en.wikipedia.org/wiki/Waveform) the
oscillator will output. There are several common waveforms available, as well as an
option to specify a custom waveform shape. The shape of the waveform will affect the
tone that is produced.

## Value

A string specifying the shape of oscillator wave. The different
available values are:

- `sine`
  - : A [sine wave](https://en.wikipedia.org/wiki/Sine_wave). This is the default value.
- `square`
  - : A [square wave](https://en.wikipedia.org/wiki/Square_wave) with a [duty cycle](https://en.wikipedia.org/wiki/Duty_cycle) of 0.5; that is, the signal is "high" for half of each period.
- `sawtooth`
  - : A [sawtooth wave](https://en.wikipedia.org/wiki/Sawtooth_wave).
- `triangle`
  - : A [triangle wave](https://en.wikipedia.org/wiki/Triangle_wave).
- `custom`
  - : A custom waveform. You never set `type` to `custom` manually;
    instead, use the [setPeriodicWave()](Web-API-OscillatorNode-setPeriodicWave--f7759ebd2c.md)
    method to provide the data representing the waveform. Doing so automatically sets the
    `type` to `custom`.

Also see [different oscillator node types](Web-API-OscillatorNode--ee780fd961.md) for a visualization of the different waveform shapes.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the value `custom` was specified. To set a custom waveform, just call
    [setPeriodicWave()](Web-API-OscillatorNode-setPeriodicWave--f7759ebd2c.md). Doing so
    automatically sets the type for you.

## Examples

The following example shows basic usage of an [AudioContext](Web-API-AudioContext--93abcf6983.md) to create
an oscillator node. For an applied example, check out our [Violent Theremin demo](https://mdn.github.io/webaudio-examples/violent-theremin/) ([see app.js](https://github.com/mdn/webaudio-examples/blob/main/violent-theremin/scripts/app.js) for relevant code).

```js
// create web audio api context
const audioCtx = new AudioContext();

// create Oscillator node
const oscillator = audioCtx.createOscillator();

oscillator.type = "square";
oscillator.frequency.setValueAtTime(440, audioCtx.currentTime); // value in hertz
oscillator.start();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OscillatorNode/type)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
