---
title: MDN — AudioScheduledSourceNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a02cca74fd04ca2bf4f102a1e5213d18f15b21b385615257d46b3fa4d3b41636
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
---

# MDN — AudioScheduledSourceNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioScheduledSourceNode: ended event](Web-API-AudioScheduledSourceNode-ended_event--9062f5a326.md) · [AudioScheduledSourceNode: start() method](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md) · [AudioScheduledSourceNode: stop() method](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md) · [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioscheduledsourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioscheduledsourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioScheduledSourceNode`

## Reference text

The `AudioScheduledSourceNode` interface—part of the Web Audio API—is a parent interface for several types of audio source node interfaces which share the ability to be started and stopped, optionally at specified times. Specifically, this interface defines the [start()](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md) and [stop()](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md) methods, as well as the [ended](Web-API-AudioScheduledSourceNode-ended_event--9062f5a326.md) event.

> [!NOTE]
> You can't create an `AudioScheduledSourceNode` object directly. Instead, use an interface which extends it, such as [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md), [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) or [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md).

Unless stated otherwise, nodes based upon `AudioScheduledSourceNode` output silence when not playing (that is, before `start()` is called and after `stop()` is called). Silence is represented, as always, by a stream of samples with the value zero (0).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode)

## Instance properties

_Inherits properties from its parent interface, [AudioNode](Web-API-AudioNode--a6e726fdda.md)._

## Instance methods

_Inherits methods from its parent interface, [AudioNode](Web-API-AudioNode--a6e726fdda.md), and adds the following methods:_

- [start()](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md)
  - : Schedules the node to begin playing the constant sound at the specified time. If no time is specified, the node begins playing immediately.
- [stop()](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md)
  - : Schedules the node to stop playing at the specified time. If no time is specified, the node stops playing at once.

## Events

Listen to these events using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface:

- [`ended`](Web-API-AudioScheduledSourceNode-ended_event--9062f5a326.md)
  - : Fired when the source node has stopped playing, either because it's reached a predetermined stop time, the full duration of the audio has been performed, or because the entire buffer has been played.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [AudioNode](Web-API-AudioNode--a6e726fdda.md)
