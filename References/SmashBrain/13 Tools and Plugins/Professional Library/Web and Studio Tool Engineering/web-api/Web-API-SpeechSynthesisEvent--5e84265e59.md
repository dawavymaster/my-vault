---
title: MDN — SpeechSynthesisEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d65aa3f539ec459518b385e2c2fc6030bc1cd26f38965c659360c12e26022d3b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — SpeechSynthesisEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [SpeechSynthesisEvent: SpeechSynthesisEvent() constructor](Web-API-SpeechSynthesisEvent-SpeechSynthesisEvent--615558f8d6.md) · [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) · [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesisevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesisevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SpeechSynthesisEvent`

## Reference text

The **`SpeechSynthesisEvent`** interface of the [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) contains information about the current state of [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) objects that have been processed in the speech service.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent)

## Constructor

- [SpeechSynthesisEvent()](Web-API-SpeechSynthesisEvent-SpeechSynthesisEvent--615558f8d6.md)
  - : Creates a new `SpeechSynthesisEvent`.

## Instance properties

_The `SpeechSynthesisEvent` interface also inherits properties from its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

- [SpeechSynthesisEvent.charIndex](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/charIndex) *[read-only]*
  - : Returns the index position of the character in the [SpeechSynthesisUtterance.text](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/text) that was being spoken when the event was triggered.
- [SpeechSynthesisEvent.charLength](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/charLength) *[read-only]*
  - : Returns the number of characters left to be spoken after the `charIndex` position, if the speaking engine supports it. Returns 0 if the speaking engine can't provide the information.
- [SpeechSynthesisEvent.elapsedTime](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/elapsedTime) *[read-only]*
  - : Returns the elapsed time in seconds after the [SpeechSynthesisUtterance.text](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/text) started being spoken that the event was triggered at.
- [SpeechSynthesisEvent.name](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/name) *[read-only]*
  - : Returns the name associated with certain types of events occurring as the [SpeechSynthesisUtterance.text](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/text) is being spoken: the name of the [SSML](https://www.w3.org/TR/speech-synthesis/#S3.3.2) marker reached in the case of a [mark](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/mark_event) event, or the type of boundary reached in the case of a [boundary](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/boundary_event) event.
- [SpeechSynthesisEvent.utterance](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/utterance) *[read-only]*
  - : Returns the [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) instance that the event was triggered on.

## Instance methods

_The `SpeechSynthesisEvent` interface also inherits methods from its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Examples

```js
utterThis.onpause = (event) => {
  const char = event.utterance.text.charAt(event.charIndex);
  console.log(
    `Speech paused at character ${event.charIndex} of "${event.utterance.text}", which is "${char}".`,
  );
};

utterThis.onboundary = (event) => {
  console.log(
    `${event.name} boundary reached after ${event.elapsedTime} seconds.`,
  );
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
