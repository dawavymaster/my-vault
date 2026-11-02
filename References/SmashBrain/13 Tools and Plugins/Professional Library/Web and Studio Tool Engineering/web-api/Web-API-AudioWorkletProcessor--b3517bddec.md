---
title: MDN — AudioWorkletProcessor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9af5bc3df3e344546177a2214bfcbbdaaca3b5f67794ba59d01f4c9442f18c4c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 531
---

# MDN — AudioWorkletProcessor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParam: linearRampToValueAtTime() method](Web-API-AudioParam-linearRampToValueAtTime--03bbe42659.md) · [AudioParamDescriptor](Web-API-AudioParamDescriptor--a11340d670.md) · [AudioWorkletGlobalScope](Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) · [AudioWorkletGlobalScope: registerProcessor() method](Web-API-AudioWorkletGlobalScope-registerProcessor--fbe5d64516.md) · [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletprocessor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletprocessor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioWorkletProcessor`

## Reference text

The **`AudioWorkletProcessor`** interface of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) represents an audio processing code behind a custom [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md). It lives in the [AudioWorkletGlobalScope](Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) and runs on the Web Audio rendering thread. In turn, an [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) based on it runs on the main thread.

## Constructor

> [!NOTE]
> The `AudioWorkletProcessor` and classes that derive from it cannot be instantiated directly from user-supplied code. Instead, they are created only internally by the creation of an associated [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md). The constructor of the deriving class is getting called with an options object, so you can perform custom initialization procedures — see constructor page for details.

- [AudioWorkletProcessor()](Web-API-AudioWorkletProcessor-AudioWorkletProcessor--2e48233864.md)
  - : Creates a new instance of an `AudioWorkletProcessor` object.

## Instance properties

- [port](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/port) *[read-only]*
  - : Returns a [MessagePort](Web-API-MessagePort--5fbb540541.md) used for bidirectional communication between the processor and the [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) which it belongs to. The other end is available under the [port](Web-API-AudioWorkletNode-port--96fc8ccc9e.md) property of the node.

## Instance methods

_The `AudioWorkletProcessor` interface does not define any methods of its own. However, you must provide a [process()](Web-API-AudioWorkletProcessor-process--072abb27ee.md) method, which is called in order to process the audio stream._

## Events

_The `AudioWorkletProcessor` interface doesn't respond to any events._

## Usage notes

### Deriving classes

To define custom audio processing code you have to derive a class from the `AudioWorkletProcessor` interface. Although not defined on the interface, the deriving class must have the [process](Web-API-AudioWorkletProcessor-process--072abb27ee.md) method. This method gets called for each block of 128 sample-frames and takes input and output arrays and calculated values of custom [AudioParam](Web-API-AudioParam--969f837bc1.md)s (if they are defined) as parameters. You can use inputs and audio parameter values to fill the outputs array, which by default holds silence.

Optionally, if you want custom [AudioParam](Web-API-AudioParam--969f837bc1.md)s on your node, you can supply a [parameterDescriptors](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/parameterDescriptors) property as a _static getter_ on the processor. The array of [AudioParamDescriptor](Web-API-AudioParamDescriptor--a11340d670.md)-based objects returned is used internally to create the [AudioParam](Web-API-AudioParam--969f837bc1.md)s during the instantiation of the `AudioWorkletNode`.

The resulting `AudioParam`s reside in the [parameters](Web-API-AudioWorkletNode-parameters--5eb08fbd9a.md) property of the node and can be automated using standard methods such as [`linearRampToValueAtTime`](Web-API-AudioParam-linearRampToValueAtTime--03bbe42659.md). Their calculated values will be passed into the [process()](Web-API-AudioWorkletProcessor-process--072abb27ee.md) method of the processor for you to shape the node output accordingly.

### Processing audio

An example algorithm of creating a custom audio processing mechanism is:

1. Create a separate file;
2. In the file:
   1. Extend the `AudioWorkletProcessor` class (see ["Deriving classes" section](#deriving_classes)) and supply your own [process()](Web-API-AudioWorkletProcessor-process--072abb27ee.md) method in it;
   2. Register the processor using [AudioWorkletGlobalScope.registerProcessor()](Web-API-AudioWorkletGlobalScope-registerProcessor--fbe5d64516.md) method;

3. Load the file using [addModule()](Web-API-Worklet-addModule--9b2a77f100.md) method on your audio context's [audioWorklet](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/audioWorklet) property;
4. Create an [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) based on the processor. The processor will be instantiated internally by the `AudioWorkletNode` constructor.
5. Connect the node to the other nodes.

## Examples

In the example below we create a custom [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) that outputs white noise.

First, we need to define a custom `AudioWorkletProcessor`, which will output white noise, and register it. Note that this should be done in a separate file.

```js
// white-noise-processor.js
class WhiteNoiseProcessor extends AudioWorkletProcessor {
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

registerProcessor("white-noise-processor", WhiteNoiseProcessor);
```

Next, in our main script file we'll load the processor, create an instance of [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md), passing it the name of the processor, then connect the node to an audio graph.

```js
const audioContext = new AudioContext();
await audioContext.audioWorklet.addModule("white-noise-processor.js");
const whiteNoiseNode = new AudioWorkletNode(
  audioContext,
  "white-noise-processor",
);
whiteNoiseNode.connect(audioContext.destination);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Using AudioWorklet](Web-API-Web_Audio_API-Using_AudioWorklet--ec00f65597.md)
