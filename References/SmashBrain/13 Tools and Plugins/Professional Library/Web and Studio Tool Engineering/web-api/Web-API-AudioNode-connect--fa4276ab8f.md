---
title: 'MDN — AudioNode: connect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/connect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4801adefb78c95d3319ffbf0d843a75400e4eeae2120ff7f8655b1e94c4199b4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 653
---

# MDN — AudioNode: connect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DelayNode](Web-API-DelayNode--47cd795a4f.md) · [GainNode](Web-API-GainNode--2168985175.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/connect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audionode/connect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audionode/connect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioNode.connect`

## Reference text

The `connect()` method of the [AudioNode](Web-API-AudioNode--a6e726fdda.md) interface lets
you connect one of the node's outputs to a target, which may be either another
`AudioNode` (thereby directing the sound data to the specified node) or an
[AudioParam](Web-API-AudioParam--969f837bc1.md), so that the node's output data is automatically used to
change the value of that parameter over time.

## Syntax

```js-nolint
connect(destination)
connect(destination, outputIndex)
connect(destination, outputIndex, inputIndex)
```

### Parameters

- `destination`
  - : The [AudioNode](Web-API-AudioNode--a6e726fdda.md) or [AudioParam](Web-API-AudioParam--969f837bc1.md) to which to connect.
- `outputIndex` *[optional]*
  - : An index specifying which output of the current `AudioNode` to connect to
    the destination. The index numbers are defined according to the number of output
    channels (see [Audio channels](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)).
    While you can only connect a given output to a given input once
    (repeated attempts are ignored), you can connect an output to multiple inputs by
    calling `connect()` repeatedly. This makes [fan-out](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)
    possible. The default value is 0.
- `inputIndex` *[optional]*
  - : An index describing which input of the destination you want to connect the current
    `AudioNode` to; the default is 0. The index numbers are defined according
    to the number of input channels
    (see [Audio channels](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)). It is possible to connect an `AudioNode` to another
    `AudioNode`, which in turn connects back to the first
    `AudioNode`, creating a cycle.

### Return value

If the destination is a node, `connect()` returns a reference to the
destination [AudioNode](Web-API-AudioNode--a6e726fdda.md) object, allowing you to chain multiple
`connect()` calls. In some browsers, older implementations of this interface
return [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

If the destination is an `AudioParam`, `connect()` returns
`undefined`.

### Exceptions

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the value specified as `outputIndex` or `inputIndex` doesn't correspond to an existing input or output.
- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the destination node is not part of the same audio context as the source node.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified connection would create a cycle (in which the audio loops back through
    the same nodes repeatedly) and there are no [DelayNode](Web-API-DelayNode--47cd795a4f.md) objects in the cycle to
    prevent the resulting waveform from getting stuck constructing the same audio frame
    indefinitely. Also thrown if the `inputIndex` parameter is used while the destination is an [AudioParam](Web-API-AudioParam--969f837bc1.md).

## Examples

### Connecting to an audio input

The most obvious use of the `connect()` method is to direct the audio output
from one node into the audio input of another node for further processing. For example,
you might send the audio from a [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md)—that is, the
audio from an HTML media element such as [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)—through a band pass
filter implemented using a [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) to reduce noise before then
sending the audio along to the speakers.

This example creates an oscillator, then links it to a gain node, so that the gain node
controls the volume of the oscillator node.

```js
const audioCtx = new AudioContext();

const oscillator = audioCtx.createOscillator();
const gainNode = audioCtx.createGain();

oscillator.connect(gainNode);
gainNode.connect(audioCtx.destination);
```

### AudioParam example

In this example, we will be altering the gain value of a [GainNode](Web-API-GainNode--2168985175.md) using
an [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) with a slow frequency value. This technique is know as
an _LFO_-controlled parameter.

```js
const audioCtx = new AudioContext();

// create a normal oscillator to make sound
const oscillator = audioCtx.createOscillator();

// create a second oscillator that will be used as an LFO (Low-frequency
// oscillator), and will control a parameter
const lfo = audioCtx.createOscillator();

// set the frequency of the second oscillator to a low number
lfo.frequency.value = 2.0; // 2Hz: two oscillations per second

// create a gain whose gain AudioParam will be controlled by the LFO
const gain = audioCtx.createGain();

// connect the LFO to the gain AudioParam. This means the value of the LFO
// will not produce any audio, but will change the value of the gain instead
lfo.connect(gain.gain);

// connect the oscillator that will produce audio to the gain
oscillator.connect(gain);

// connect the gain to the destination so we hear sound
gain.connect(audioCtx.destination);

// start the oscillator that will produce audio
oscillator.start();

// start the oscillator that will modify the gain value
lfo.start();
```

#### AudioParam notes

It is possible to connect an `AudioNode` output to more than one [AudioParam](Web-API-AudioParam--969f837bc1.md), and more than one AudioNode output to a single [AudioParam](Web-API-AudioParam--969f837bc1.md), with multiple calls to `connect()`.
[Fan-in and fan-out](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) are therefore supported.

An [AudioParam](Web-API-AudioParam--969f837bc1.md) will take the rendered audio data from any
`AudioNode` output connected to it and convert it to mono by [down-mixing](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md)
(if it is not already mono). Next, it will mix it together with any other such outputs,
and the intrinsic parameter value (the value the [AudioParam](Web-API-AudioParam--969f837bc1.md) would
normally have without any audio connections), including any timeline changes scheduled
for the parameter.

Therefore, it is possible to choose the range in which an [AudioParam](Web-API-AudioParam--969f837bc1.md)
will change by setting the value of the [AudioParam](Web-API-AudioParam--969f837bc1.md) to the central
frequency, and to use a [GainNode](Web-API-GainNode--2168985175.md) between the audio source and the
[AudioParam](Web-API-AudioParam--969f837bc1.md) to adjust the range of the [AudioParam](Web-API-AudioParam--969f837bc1.md) changes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/connect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/connect)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
