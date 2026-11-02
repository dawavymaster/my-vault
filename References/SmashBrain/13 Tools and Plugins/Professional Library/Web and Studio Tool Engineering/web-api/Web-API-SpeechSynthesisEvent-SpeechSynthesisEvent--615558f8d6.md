---
title: 'MDN — SpeechSynthesisEvent: SpeechSynthesisEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/SpeechSynthesisEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c194359f40066e07ce922cc37f1887b363a976fd1b7a2f4836426f7f22686ed7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
---

# MDN — SpeechSynthesisEvent: SpeechSynthesisEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SpeechSynthesisErrorEvent: SpeechSynthesisErrorEvent() constructor](Web-API-SpeechSynthesisErrorEvent-SpeechSynthesisErrorEvent--fba7ea2dcc.md) · [SpeechSynthesisEvent](Web-API-SpeechSynthesisEvent--5e84265e59.md) · [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/SpeechSynthesisEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesisevent/speechsynthesisevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesisevent/speechsynthesisevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.SpeechSynthesisEvent.SpeechSynthesisEvent`

## Reference text

The **`SpeechSynthesisEvent()`** constructor creates a new [SpeechSynthesisEvent](Web-API-SpeechSynthesisEvent--5e84265e59.md) object.

> [!NOTE]
> A web developer doesn't typically need to call this constructor, as the browser creates these objects itself when firing events.

## Syntax

```js-nolint
new SpeechSynthesisEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `start`, `end`, `error`, `pause`, `resume`, `mark`, or `boundary`.
- `options`
  - : An object that, _in addition to the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, has the following properties:
    - `utterance`
      - : A [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) object, which is the speech request the event was triggered on.
    - `charIndex` *[optional]*
      - : The index position of the character in [SpeechSynthesisUtterance.text](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/text) that was being spoken when the event was triggered. Its default value is `0`.
    - `charLength` *[optional]*
      - : The number of characters left to be spoken after the character at the [charIndex](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/charIndex) position. Its default value is `0`.
    - `elapsedTime` *[optional]*
      - : The elapsed time in seconds, after the [SpeechSynthesisUtterance.text](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/text) started being spoken, at which the event was triggered. Its default value is `0`.
    - `name` *[optional]*
      - : The name associated with certain types of events: the name of the [SSML](https://www.w3.org/TR/speech-synthesis/#S3.3.2) marker reached in the case of a [mark](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/mark_event) event, or the type of boundary reached in the case of a [boundary](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/boundary_event) event. It defaults to the empty string (`""`).

### Return value

A new [SpeechSynthesisEvent](Web-API-SpeechSynthesisEvent--5e84265e59.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/SpeechSynthesisEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisEvent/SpeechSynthesisEvent)

## See also

- [SpeechSynthesisErrorEvent](Web-API-SpeechSynthesisErrorEvent-SpeechSynthesisErrorEvent--fba7ea2dcc.md)
