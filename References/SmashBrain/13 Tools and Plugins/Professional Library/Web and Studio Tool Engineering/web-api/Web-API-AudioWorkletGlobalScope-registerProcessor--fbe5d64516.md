---
title: 'MDN — AudioWorkletGlobalScope: registerProcessor() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope/registerProcessor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9bbfca9ec4b0f289596e34eea61aa80d3cf1c4a1870da7d6d5ab8644cb8dc31e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 231
---

# MDN — AudioWorkletGlobalScope: registerProcessor() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParamDescriptor](Web-API-AudioParamDescriptor--a11340d670.md) · [AudioWorkletGlobalScope](Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) · [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) · [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope/registerProcessor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletglobalscope/registerprocessor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletglobalscope/registerprocessor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioWorkletGlobalScope.registerProcessor`

## Reference text

The **`registerProcessor`** method of the
[AudioWorkletGlobalScope](Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) interface registers a class constructor derived
from [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) interface under a specified _name_.

## Syntax

```js-nolint
registerProcessor(name, processorCtor)
```

### Parameters

- `name`
  - : A string representing the name under which the processor will be registered.
- `processorCtor`
  - : The constructor of a class derived from [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md).

> [!NOTE]
> A key-value pair `{ name: constructor }`
> is saved internally in the [AudioWorkletGlobalScope](Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) once the processor
> is registered. The _name_ is to be referred to when creating an
> [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) based on the registered processor. A new processor by
> the given name is internally created and associated with the new node.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown under the following conditions:
    - The _name_ is an empty string.
    - A constructor under the given _name_ is already registered. Registering
      the same name twice is not allowed.

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown under the following conditions:
    - The _processorCtor_ is not a callable constructor.
    - The [parameterDescriptors](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors) property of the constructor exists and doesn't return an array of [AudioParamDescriptor](Web-API-AudioParamDescriptor--a11340d670.md)-based objects.

## Examples

In this example we create a custom `AudioWorkletNode` that outputs silence.

First, we need to define a custom [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) and register it.
Note that this should be done in a separate file.

```js
// test-processor.js
class TestProcessor extends AudioWorkletProcessor {
  process(inputs, outputs, parameters) {
    return true;
  }
}

registerProcessor("test-processor", TestProcessor);
```

Next, in our main script file we'll load the processor, create an instance of
`AudioWorkletNode` — passing it the processor name that we used when calling
`registerProcessor` — and connect it to an audio graph.

```js
const audioContext = new AudioContext();
await audioContext.audioWorklet.addModule("test-processor.js");
const node = new AudioWorkletNode(audioContext, "test-processor");
node.connect(audioContext.destination);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope/registerProcessor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope/registerProcessor)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
