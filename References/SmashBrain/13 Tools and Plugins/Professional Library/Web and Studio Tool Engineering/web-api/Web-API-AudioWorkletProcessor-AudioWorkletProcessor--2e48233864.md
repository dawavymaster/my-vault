---
title: 'MDN — AudioWorkletProcessor: AudioWorkletProcessor() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/AudioWorkletProcessor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bdd486fbc1a5e69c03bba1faf3b2c908d87339d04e669dcf9a552600db427bbd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 361
---

# MDN — AudioWorkletProcessor: AudioWorkletProcessor() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) · [AudioWorkletNode: AudioWorkletNode() constructor](Web-API-AudioWorkletNode-AudioWorkletNode--4abb0c092a.md) · [AudioWorkletNode: parameters property](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) · [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/AudioWorkletProcessor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletprocessor/audioworkletprocessor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletprocessor/audioworkletprocessor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.AudioWorkletProcessor.AudioWorkletProcessor`

## Reference text

The **`AudioWorkletProcessor()`**
constructor creates a new [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) object, which
represents an underlying audio processing mechanism of an
[AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md).

> [!NOTE]
> The `AudioWorkletProcessor` and classes that derive from it
> cannot be instantiated directly from user-supplied code. Instead, they are created
> only internally by the creation of an associated [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md).

## Syntax

```js-nolint
new AudioWorkletProcessor(options)
```

### Parameters

- `options`
  - : An object that is passed as _options_ parameter to the
    [AudioWorkletNode()](Web-API-AudioWorkletNode-AudioWorkletNode--4abb0c092a.md) constructor and
    passed through [the structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).
    Available properties are as follows:

    <!-- The specification refers to this object as: AudioWorkletNodeOptions -->
    - `numberOfInputs` *[optional]*
      - : The value to initialize the [numberOfInputs](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/numberOfInputs) property to. Defaults to 1.
    - `numberOfOutputs` *[optional]*
      - : The value to initialize the [numberOfOutputs](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/numberOfOutputs) property to. Defaults to 1.
    - `outputChannelCount` *[optional]*
      - : An **array** defining the number of channels for each output. For example, _outputChannelCount: \[n, m]_ specifies the number of channels in the first output to be _n_ and the second output to be _m_. The array length must match `numberOfOutputs`.
    - `parameterData` *[optional]*
      - : An object containing the initial values of custom [AudioParam](Web-API-AudioParam--969f837bc1.md) objects on this node (in its [parameters](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) property), with `key` being the name of a custom parameter and `value` being its initial value.
    - `processorOptions` *[optional]*
      - : Any additional data that can be used for custom initialization of the underlying [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md).

    Note that there are default values for the first two properties, so even if there is no
    _options_ object passed to the [AudioWorkletNode()](Web-API-AudioWorkletNode-AudioWorkletNode--4abb0c092a.md) constructor, the _options_ object passed by the node to the `AudioWorkletProcessor` constructor will exist and at minimum have `numberOfInputs` and `numberOfOutputs`.

### Return value

The newly constructed [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) instance.

## Examples

In this example we pass custom options to the
[AudioWorkletNode()](Web-API-AudioWorkletNode-AudioWorkletNode--4abb0c092a.md) constructor and
observe how a [structured clone](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) of them gets passed to our `AudioWorkletProcessor` constructor.

First, we need to define a custom [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) and register it.
Note that this should be done in a separate file.

```js
// test-processor.js
class TestProcessor extends AudioWorkletProcessor {
  constructor(options) {
    super();
    console.log(options.numberOfInputs);
    console.log(options.processorOptions.someUsefulVariable);
  }
  process(inputs, outputs, parameters) {
    return true;
  }
}

registerProcessor("test-processor", TestProcessor);
```

Next, in our main script file we'll load the processor, create an instance of
`AudioWorkletNode` passing it the name of the processor and _options_
object.

In the _options_ object we pass `processorOptions` with a
[Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) instance under `someUsefulVariable` key. We don't pass
`numberOfInputs` and see how it gets its default value.

```js
const audioContext = new AudioContext();
await audioContext.audioWorklet.addModule("test-processor.js");
const testNode = new AudioWorkletNode(audioContext, "test-processor", {
  processorOptions: {
    someUsefulVariable: new Map([
      [1, "one"],
      [2, "two"],
    ]),
  },
});
```

The console output will be as follows:

```plain
> 1 // AudioWorkletNode options.numberOfInputs set to default
> Map(2) { 1 => "one", 2 => "two" } // A cloned map under someUsefulVariable
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/AudioWorkletProcessor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/AudioWorkletProcessor)

## See also

- [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) interface
