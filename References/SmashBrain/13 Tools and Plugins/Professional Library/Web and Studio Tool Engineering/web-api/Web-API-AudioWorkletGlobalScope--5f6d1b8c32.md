---
title: MDN — AudioWorkletGlobalScope
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a2976329ff227798712bb7e11b7a06e9d6f65b6afa60411fe80ebd79dc657a80
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 345
---

# MDN — AudioWorkletGlobalScope

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioWorklet](Web-API-AudioWorklet--a1806abce5.md) · [AudioWorkletGlobalScope: registerProcessor() method](Web-API-AudioWorkletGlobalScope-registerProcessor--fbe5d64516.md) · [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) · [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [BaseAudioContext: currentTime property](Web-API-BaseAudioContext-currentTime--326c9e421a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletglobalscope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworkletglobalscope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioWorkletGlobalScope`

## Reference text

The **`AudioWorkletGlobalScope`** interface of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) represents a global execution context for user-supplied code, which defines custom [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md)-derived classes.

Each [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) has a single [AudioWorklet](Web-API-AudioWorklet--a1806abce5.md) available under the [audioWorklet](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/audioWorklet) property, which runs its code in a single `AudioWorkletGlobalScope`.

As the global execution context is shared across the current `BaseAudioContext`, it's possible to define any other variables and perform any actions allowed in worklets — apart from defining `AudioWorkletProcessor` derived classes.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope)

## Instance properties

_This interface also inherits properties defined on its parent interface, [WorkletGlobalScope](https://developer.mozilla.org/en-US/docs/Web/API/WorkletGlobalScope)._

- [currentFrame](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope/currentFrame) *[read-only]*
  - : Returns an integer that represents the ever-increasing current sample-frame of the audio block being processed. It is incremented by 128 (the size of a render quantum) after the processing of each audio block.
- [currentTime](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope/currentTime) *[read-only]*
  - : Returns a double that represents the ever-increasing context time of the audio block being processed. It is equal to the [currentTime](Web-API-BaseAudioContext-currentTime--326c9e421a.md) property of the [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) the worklet belongs to.
- [sampleRate](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope/sampleRate) *[read-only]*
  - : Returns a float that represents the sample rate of the associated [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md).
- [port](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope/port) *[read-only]* *[experimental]*
  - : Returns a [MessagePort](Web-API-MessagePort--5fbb540541.md) for custom, asynchronous communication between code in the main thread and the global scope of an audio worklet.
    This allows for custom messages, such as sending and receiving control data or global settings.

## Instance methods

_This interface also inherits methods defined on its parent interface, [WorkletGlobalScope](https://developer.mozilla.org/en-US/docs/Web/API/WorkletGlobalScope)._

- [registerProcessor()](Web-API-AudioWorkletGlobalScope-registerProcessor--fbe5d64516.md)
  - : Registers a class derived from the [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md) interface. The class can then be used by creating an [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md), providing its registered name.

## Examples

In this example we output all global properties into the console in the constructor of a custom [AudioWorkletProcessor](Web-API-AudioWorkletProcessor--b3517bddec.md).

First we need to define the processor, and register it. Note that this should be done in a separate file.

```js
// AudioWorkletProcessor defined in : test-processor.js
class TestProcessor extends AudioWorkletProcessor {
  constructor() {
    super();

    // Logs the current sample-frame and time at the moment of instantiation.
    // They are accessible from the AudioWorkletGlobalScope.
    console.log(currentFrame);
    console.log(currentTime);
  }

  // The process method is required - output silence,
  // which the outputs are already filled with.
  process(inputs, outputs, parameters) {
    return true;
  }
}

// Logs the sample rate, that is not going to change ever,
// because it's a read-only property of a BaseAudioContext
// and is set only during its instantiation.
console.log(sampleRate);

// You can declare any variables and use them in your processors
// for example it may be an ArrayBuffer with a wavetable
const usefulVariable = 42;
console.log(usefulVariable);

registerProcessor("test-processor", TestProcessor);
```

Next, in our main scripts file we'll load the processor, create an instance of [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) — passing the name of the processor to it — and connect the node to an audio graph. We should see the output of [console.log()](Web-API-console-log_static--e8f16ac90e.md) calls in the console:

```js
const audioContext = new AudioContext();
await audioContext.audioWorklet.addModule("test-processor.js");
const testNode = new AudioWorkletNode(audioContext, "test-processor");
testNode.connect(audioContext.destination);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletGlobalScope)

## See also

- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Using AudioWorklet](Web-API-Web_Audio_API-Using_AudioWorklet--ec00f65597.md)
