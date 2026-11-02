---
title: 'MDN — AudioWorkletProcessor: parameterDescriptors static property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da09f2a982fbe397e7d6fb179b45e803a8605617b4b70400fa8af279004fcbb6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — AudioWorkletProcessor: parameterDescriptors static property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParamDescriptor](Web-API-AudioParamDescriptor--a11340d670.md) · [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) · [AudioWorkletNode: parameters property](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) · [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) · [AudioWorkletProcessor: process() method](Web-API-AudioWorkletProcessor-process--072abb27ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletprocessor/parameterdescriptors_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletprocessor/parameterdescriptors_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-property`
- spec-urls: `https://webaudio.github.io/web-audio-api/#audioworkletprocess-callback-parameters`

## Reference text

The read-only **`parameterDescriptors`** property of an [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md)-derived class is a _static getter_,
which returns an iterable of [AudioParamDescriptor](Web-API-AudioParamDescriptor--a11340d670.md)-based objects.

The property is not a part of the [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md)
interface, but, if defined, it is called internally by the
[AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) constructor to create a list of custom
[AudioParam](Web-API-AudioParam--969f837bc1.md) objects in the [parameters](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) property of the associated [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md).

Defining the getter is optional.

## Value

An iterable of [AudioParamDescriptor](Web-API-AudioParamDescriptor--a11340d670.md)-based objects. The properties of
these objects are as follows:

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

See [`AudioWorkletNode.parameters`](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) for example code showing how to add static `parameterDescriptors` getter to a custom `AudioWorkletProcessor`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors_static)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
