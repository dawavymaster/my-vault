---
title: 'MDN — SpeechSynthesisErrorEvent: SpeechSynthesisErrorEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisErrorEvent/SpeechSynthesisErrorEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ee49f37720f797ac03c13404d1e4e28938103bea94e4f151406bf40661eb213
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 329
---

# MDN — SpeechSynthesisErrorEvent: SpeechSynthesisErrorEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SpeechSynthesisEvent](Web-API-SpeechSynthesisEvent--5e84265e59.md) · [SpeechSynthesisEvent: SpeechSynthesisEvent() constructor](Web-API-SpeechSynthesisEvent-SpeechSynthesisEvent--615558f8d6.md) · [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) · [SpeechSynthesisUtterance: rate property](Web-API-SpeechSynthesisUtterance-rate--27c0a5e09f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisErrorEvent/SpeechSynthesisErrorEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesiserrorevent/speechsynthesiserrorevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesiserrorevent/speechsynthesiserrorevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.SpeechSynthesisErrorEvent.SpeechSynthesisErrorEvent`

## Reference text

The **`SpeechSynthesisErrorEvent()`** constructor creates a new [SpeechSynthesisErrorEvent](Web-API-SpeechSynthesisErrorEvent-SpeechSynthesisErrorEvent--fba7ea2dcc.md) object.

> [!NOTE]
> A web developer doesn't typically need to call this constructor, as the browser creates these objects itself when firing events.

## Syntax

```js-nolint
new SpeechSynthesisErrorEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `error`.
- `options`
  - : An object that, _in addition to the properties defined in [SpeechSynthesisEvent()](Web-API-SpeechSynthesisEvent-SpeechSynthesisEvent--615558f8d6.md)_, has the following properties:
    - `error`
      - : A string containing the error reason. Possible values are:
        - `canceled`
          - : A [SpeechSynthesis.cancel](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/cancel) method call caused the [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) to be removed from the queue before speech started.
        - `interrupted`
          - : A [SpeechSynthesis.cancel](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/cancel) method call caused the [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) to be interrupted after speech had started but before it completed.
        - `audio-busy`
          - : The operation couldn't be completed at this time because the user-agent couldn't access the audio output device (for example, the user may need to correct this by closing another application).
        - `audio-hardware`
          - : The operation couldn't be completed at this time because the user-agent couldn't identify an audio output device (for example, the user may need to connect a speaker or configure system settings.)
        - `network`
          - : The operation couldn't be completed at this time because some required network communication failed.
        - `synthesis-unavailable`
          - : The operation couldn't be completed at this time because no synthesis engine was available (for example, the user may need to install or configure a synthesis engine).
        - `synthesis-failed`
          - : The operation failed because the synthesis engine raised an error.
        - `language-unavailable`
          - : No appropriate voice was available for the language set in [SpeechSynthesisUtterance.lang](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/lang). You can use the [`window.speechSynthesis.getVoices()`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/getVoices) method to determine which voices and languages are supported in the user's browser.
        - `voice-unavailable`
          - : The voice set in [SpeechSynthesisUtterance.voice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/voice) was not available.
        - `text-too-long`
          - : The contents of the [SpeechSynthesisUtterance.text](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/text) attribute was too long to synthesize.
        - `invalid-argument`
          - : The content of the [SpeechSynthesisUtterance.rate](Web-API-SpeechSynthesisUtterance-rate--27c0a5e09f.md), [SpeechSynthesisUtterance.pitch](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/pitch) or [SpeechSynthesisUtterance.volume](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/volume) property was not valid.
        - `not-allowed`
          - : The operation's start was not allowed.

### Return value

A new [SpeechSynthesisErrorEvent](Web-API-SpeechSynthesisErrorEvent-SpeechSynthesisErrorEvent--fba7ea2dcc.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisErrorEvent/SpeechSynthesisErrorEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisErrorEvent/SpeechSynthesisErrorEvent)

## See also

- [SpeechSynthesisEvent](Web-API-SpeechSynthesisEvent--5e84265e59.md)
