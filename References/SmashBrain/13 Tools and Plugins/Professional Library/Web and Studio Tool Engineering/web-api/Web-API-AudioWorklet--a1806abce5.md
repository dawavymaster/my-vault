---
title: MDN — AudioWorklet
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioWorklet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6574da835c282cf49f0fbab20e713963e1245392df0b358f5038f7746812dd6e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
---

# MDN — AudioWorklet

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioWorkletGlobalScope](Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) · [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) · [Background audio processing using AudioWorklet](Web-API-Web_Audio_API-Using_AudioWorklet--ec00f65597.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorklet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworklet/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioworklet/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioWorklet`

## Reference text

*[secure context required]*

The **`AudioWorklet`** interface of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) is used to supply custom audio processing scripts that execute in a separate thread to provide very low latency audio processing.

The worklet's code is run in the [AudioWorkletGlobalScope](Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) global execution context, using a separate Web Audio thread which is shared by the worklet and other audio nodes.

Access the audio context's instance of `AudioWorklet` through the [BaseAudioContext.audioWorklet](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/audioWorklet) property.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorklet)

## Instance properties

_This interface also inherits properties defined on its parent interface, [Worklet](Web-API-Worklet--769d95ef3b.md)._

- [port](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorklet/port) *[read-only]* *[experimental]*
  - : Returns a [MessagePort](Web-API-MessagePort--5fbb540541.md) for custom, asynchronous communication between code in the main thread and the global scope of an audio worklet.
    This allows for custom messages, such as sending and receiving control data or global settings.

## Instance methods

_This interface inherits methods from [Worklet](Web-API-Worklet--769d95ef3b.md). The `AudioWorklet` interface does not define any methods of its own._

## Events

_`AudioWorklet` has no events to which it responds._

## Examples

See [AudioWorkletNode](Web-API-AudioWorkletNode--b03151a17c.md) for complete examples of custom audio node creation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorklet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorklet)

## See also

- [AudioWorkletGlobalScope](Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) — the global execution context of an `AudioWorklet`
- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [Using AudioWorklet](Web-API-Web_Audio_API-Using_AudioWorklet--ec00f65597.md)
