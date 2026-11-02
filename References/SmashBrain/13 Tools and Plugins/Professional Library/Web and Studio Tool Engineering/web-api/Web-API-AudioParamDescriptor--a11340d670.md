---
title: MDN — AudioParamDescriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioParamDescriptor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9cb5e0bd0379419e9eb5981a26c764893a1d0571013669d0cb67c29b6d5c3f8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — AudioParamDescriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) · [AudioWorkletNode: parameters property](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) · [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) · [AudioWorkletProcessor: process() method](Web-API-AudioWorkletProcessor-process--072abb27ee.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioParamDescriptor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparamdescriptor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparamdescriptor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://webaudio.github.io/web-audio-api/#AudioParamDescriptor`

## Reference text

The **`AudioParamDescriptor`** dictionary of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) specifies properties for [AudioParam](Web-API-AudioParam--969f837bc1.md) objects.

It is used to create custom `AudioParam`s on an [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md). If the underlying [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) has a [parameterDescriptors](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors) static getter, then the returned array of objects based on this dictionary is used internally by `AudioWorkletNode` constructor to populate its [parameters](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) property accordingly.

## Instance properties

- `name`
  - : The string which represents the name of the `AudioParam`. Under this name the `AudioParam` will be available in the [parameters](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) property of the node, and under this name the [AudioWorkletProcessor.process](Web-API-AudioWorkletProcessor-process--072abb27ee.md) method will acquire the calculated values of this `AudioParam`.
- `automationRate` *[optional]*
  - : Either [`"a-rate"`](Web-API-AudioParam--969f837bc1.md), or [`"k-rate"`](Web-API-AudioParam--969f837bc1.md) string which represents an automation rate of this `AudioParam`. Defaults to `"a-rate"`.
- `minValue` *[optional]*
  - : A `float` which represents minimum value of the `AudioParam`. Defaults to `-3.4028235e38`.
- `maxValue` *[optional]*
  - : A `float` which represents maximum value of the `AudioParam`. Defaults to `3.4028235e38`.
- `defaultValue` *[optional]*
  - : A `float` which represents initial value of the `AudioParam`. Defaults to `0`.

## Examples

The code fragment below shows a descriptor of this type being returned by a static [parameterDescriptors](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors) method defined in a custom `AudioWorkletProcessor` (this is part of the more complete example in [AudioWorkletNode.parameters](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md)).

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

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioParamDescriptor)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
