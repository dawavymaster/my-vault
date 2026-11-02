---
title: 'MDN — AudioWorkletNode: AudioWorkletNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode/AudioWorkletNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f9e8402e8fe19630ab4456fac3487fe3435ef7823ec0fc2b3d51864fb7db055
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 466
---

# MDN — AudioWorkletNode: AudioWorkletNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioNode: channelCountMode property](Web-API-AudioNode-channelCountMode--d8673c82ae.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioWorkletGlobalScope: registerProcessor() method](Web-API-AudioWorkletGlobalScope-registerProcessor--fbe5d64516.md) · [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) · [AudioWorkletNode: parameters property](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode/AudioWorkletNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletnode/audioworkletnode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletnode/audioworkletnode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.AudioWorkletNode.AudioWorkletNode`

## Reference text

*[secure context required]*

The **`AudioWorkletNode()`**
constructor creates a new [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) object, which represents an
[AudioNode](Web-API-AudioNode--a6e726fdda.md) that uses a JavaScript function to perform custom audio
processing.

## Syntax

```js-nolint
new AudioWorkletNode(context, name)
new AudioWorkletNode(context, name, options)
```

### Parameters

- `context`
  - : The [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) instance this node will be associated with.
- `name`
  - : A string, which represents the name of the [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) this
    node will be based on. A processor with the provided name must first be registered
    using the [AudioWorkletGlobalScope.registerProcessor()](Web-API-AudioWorkletGlobalScope-registerProcessor--fbe5d64516.md) method.
- `options` *[optional]*
  - : An object containing zero or more of the following optional properties to configure the new node:

    <!-- The specification refers to this object as: AudioWorkletNodeOptions -->

    > [!NOTE]
    > The result of [the structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md)
    > applied to the object is also internally passed into the associated [AudioWorkletProcessor()](Web-API-AudioWorkletProcessor-AudioWorkletProcessor--2e48233864.md) constructor
    > — this allows custom initialization of an underlying user-defined [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md).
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

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The specified `options.outputChannelCount` is `0` or larger
    than the current implementation supports.

    Both `options.numberOfInputs` and `options.numberOfOutputs` are 0.

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The length of `options.outputChannelCount` array does not match
    `options.numberOfOutputs`.

## Usage notes

Different `options` parameter values can have the following effects.

If the number of inputs and number of outputs are both set to 0, a `NotSupportedError` will be thrown and the node construction process aborted. If the length of the `outputChannelCount` array doesn't match `numberOfOutputs`, an `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md) will be thrown.

If `outputChannelCount` isn't specified, and `numberOfInputs` and `numberOfOutputs` are both 1, the `AudioWorkletNode`'s initial channel count is set to 1. This has the effect of changing the output channel count to dynamically change to the computed number of channels, based on the input's channel count and the current setting of the [AudioNode](Web-API-AudioNode--a6e726fdda.md) property [channelCountMode](Web-API-AudioNode-channelCountMode--d8673c82ae.md).

Otherwise, if `outputChannelCount` is provided _and_ if the values of `numberOfInputs` and `numberOfOutputs` are both 1, the audio worklet node's channel count is set to the value of `outputChannelCount`. Otherwise, the channel count of each channel in the set of output channels is set to match the corresponding value in the `outputChannelCount` array.

## Examples

_For a complete example demonstrating user-defined audio processing, see the
[AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) page._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode/AudioWorkletNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode/AudioWorkletNode)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Background audio processing using AudioWorklet](Web-API-Web_Audio_API-Using_AudioWorklet--ec00f65597.md)
- [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) interface
