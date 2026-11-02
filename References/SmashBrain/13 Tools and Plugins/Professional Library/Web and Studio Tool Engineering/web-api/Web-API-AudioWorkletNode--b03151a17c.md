---
title: MDN — AudioWorkletNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d510defea6ba859ad76ab42a4f4fde4c3abb656b39a54c6ca4257192a91800c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 331
---

# MDN — AudioWorkletNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParamDescriptor](Web-API-AudioParamDescriptor--a11340d670.md) · [AudioParamMap](Web-API-AudioParamMap--522107fd84.md) · [AudioWorkletNode: AudioWorkletNode() constructor](Web-API-AudioWorkletNode-AudioWorkletNode--4abb0c092a.md) · [AudioWorkletNode: parameters property](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletnode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletnode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioWorkletNode`

## Reference text

*[secure context required]*

> [!NOTE]
> Although the interface is available outside [secure contexts](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md), the [BaseAudioContext.audioWorklet](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/audioWorklet) property is not, thus custom [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md)s cannot be defined outside them.

The **`AudioWorkletNode`** interface of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) represents a base class for a user-defined [AudioNode](Web-API-AudioNode--a6e726fdda.md), which can be connected to an audio routing graph along with other nodes. It has an associated [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md), which does the actual audio processing in a Web Audio rendering thread.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode)

## Constructor

- [AudioWorkletNode()](Web-API-AudioWorkletNode-AudioWorkletNode--4abb0c092a.md)
  - : Creates a new instance of an `AudioWorkletNode` object.

## Instance properties

_Also Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [AudioWorkletNode.port](Web-API-AudioWorkletNode-port--96fc8ccc9e.md) *[read-only]*
  - : Returns a [MessagePort](Web-API-MessagePort--5fbb540541.md) used for bidirectional communication between the node and its associated [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md). The other end is available under the [port](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/port) property of the processor.
- [AudioWorkletNode.parameters](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) *[read-only]*
  - : Returns an [AudioParamMap](Web-API-AudioParamMap--522107fd84.md) — a collection of [AudioParam](Web-API-AudioParam--969f837bc1.md) objects. They are instantiated during the creation of the underlying `AudioWorkletProcessor`. If the `AudioWorkletProcessor` has a static [parameterDescriptors](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors) getter, the [AudioParamDescriptor](Web-API-AudioParamDescriptor--a11340d670.md) array returned from it is used to create `AudioParam` objects on the `AudioWorkletNode`. With this mechanism it is possible to make your own `AudioParam` objects accessible from your `AudioWorkletNode`. You can then use their values in the associated `AudioWorkletProcessor`.

### Events

- [processorerror](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode/processorerror_event)
  - : Fired when an error is thrown in associated [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md). Once fired, the processor and consequently the node will output silence throughout its lifetime.

## Instance methods

_Also inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

_The `AudioWorkletNode` interface does not define any methods of its own._

## Examples

In this example we create a custom `AudioWorkletNode` that outputs random noise.

First, we need to define a custom [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md), which will output random noise, and register it. Note that this should be done in a separate file.

```js
// random-noise-processor.js
class RandomNoiseProcessor extends AudioWorkletProcessor {
  process(inputs, outputs, parameters) {
    const output = outputs[0];
    output.forEach((channel) => {
      for (let i = 0; i < channel.length; i++) {
        channel[i] = Math.random() * 2 - 1;
      }
    });
    return true;
  }
}

registerProcessor("random-noise-processor", RandomNoiseProcessor);
```

Next, in our main script file we'll load the processor, create an instance of `AudioWorkletNode` passing it the name of the processor, and connect the node to an audio graph.

```js
const audioContext = new AudioContext();
await audioContext.audioWorklet.addModule("random-noise-processor.js");
const randomNoiseNode = new AudioWorkletNode(
  audioContext,
  "random-noise-processor",
);
randomNoiseNode.connect(audioContext.destination);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletNode)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Using AudioWorklet](Web-API-Web_Audio_API-Using_AudioWorklet--ec00f65597.md)
