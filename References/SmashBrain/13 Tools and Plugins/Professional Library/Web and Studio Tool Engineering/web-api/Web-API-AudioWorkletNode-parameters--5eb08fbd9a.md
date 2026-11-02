---
title: 'MDN — AudioWorkletNode: parameters property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode/parameters
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e8a303a4e328e17e1d1d2547a827782eb048f0a211b9437fbed966a67f5fd86
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
---

# MDN — AudioWorkletNode: parameters property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParamMap](Web-API-AudioParamMap--522107fd84.md) · [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) · [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) · [AudioWorkletProcessor: process() method](Web-API-AudioWorkletProcessor-process--072abb27ee.md) · [GainNode](Web-API-GainNode--2168985175.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode/parameters) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletnode/parameters/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletnode/parameters/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioWorkletNode.parameters`

## Reference text

*[secure context required]*

The read-only **`parameters`** property of the
[AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) interface returns the associated
[AudioParamMap](Web-API-AudioParamMap--522107fd84.md) — that is, a `Map`-like collection of
[AudioParam](Web-API-AudioParam--969f837bc1.md) objects. They are instantiated during creation of the
underlying [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) according to its
[parameterDescriptors](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors) static
getter.

## Value

The [AudioParamMap](Web-API-AudioParamMap--522107fd84.md) object containing [AudioParam](Web-API-AudioParam--969f837bc1.md) instances.
They can be automated in the same way as with default `AudioNode`s, and their
calculated values can be used in the [process](Web-API-AudioWorkletProcessor-process--072abb27ee.md) method of your [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md).

## Examples

To demonstrate creation and usage of custom `AudioParam`s, we'll expand the
example from [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) page. There we've created a simple node
which outputs white noise. Here, additionally, we'll create a custom gain parameter, so
we can directly change volume of the output (although you could use
[GainNode](Web-API-GainNode--2168985175.md) to achieve this as well).

First, we need to define a custom `AudioWorkletProcessor`, and register it.
Note that this should be done in a separate file.

We expand the processor by adding a static
[parameterDescriptors](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors)
getter. It will be used internally by the `AudioWorkletNode` constructor to
populate its `parameters` with instantiated `AudioParam` objects.

```js
// white-noise-processor.js
class WhiteNoiseProcessor extends AudioWorkletProcessor {
  static get parameterDescriptors() {
    return [
      {
        name: "customGain",
        defaultValue: 1,
        minValue: 0,
        maxValue: 1,
        automationRate: "a-rate",
      },
    ];
  }

  process(inputs, outputs, parameters) {
    const output = outputs[0];
    output.forEach((channel) => {
      for (let i = 0; i < channel.length; i++) {
        channel[i] =
          (Math.random() * 2 - 1) *
          (parameters["customGain"].length > 1
            ? parameters["customGain"][i]
            : parameters["customGain"][0]);
        // note: a parameter contains an array of 128 values (one value for each of 128 samples),
        // however it may contain a single value which is to be used for all 128 samples
        // if no automation is scheduled for the moment.
      }
    });
    return true;
  }
}

registerProcessor("white-noise-processor", WhiteNoiseProcessor);
```

Next, in our main scripts file we'll load the processor, create an instance of
`AudioWorkletNode` passing it the name of the processor, and connect the node
to an audio graph.

```js
const audioContext = new AudioContext();
await audioContext.audioWorklet.addModule("white-noise-processor.js");
const whiteNoiseNode = new AudioWorkletNode(
  audioContext,
  "white-noise-processor",
);
whiteNoiseNode.connect(audioContext.destination);
```

Now we can change the gain on the node like this:

```js
const gainParam = whiteNoiseNode.parameters.get("customGain");
gainParam.setValueAtTime(0, audioContext.currentTime);
gainParam.linearRampToValueAtTime(0.5, audioContext.currentTime + 0.5);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode/parameters)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode/parameters)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
