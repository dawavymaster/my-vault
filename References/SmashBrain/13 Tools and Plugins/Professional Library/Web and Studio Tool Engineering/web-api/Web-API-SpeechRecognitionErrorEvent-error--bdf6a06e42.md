---
title: 'MDN — SpeechRecognitionErrorEvent: error property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionErrorEvent/error
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50f763d38e923231ae7d539bb419f07ce23d16dc97f0221ef9a0948672c6d300
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 305
---

# MDN — SpeechRecognitionErrorEvent: error property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) · [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) · [Using the Web Speech API](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionErrorEvent/error) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognitionerrorevent/error/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognitionerrorevent/error/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SpeechRecognitionErrorEvent.error`

## Reference text

The **`error`** read-only property of the
[SpeechRecognitionErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionErrorEvent) interface returns the type of error raised.

## Value

An enumerated value representing the type of error. Possible values include:

- `aborted`
  - : Speech input was aborted in some manner, perhaps by some user-agent-specific
    behavior like a button the user can press to cancel speech input.
- `audio-capture`
  - : Audio capture failed.
- `bad-grammar` *[deprecated]* [Upstream template: non-standard_inline]
  - : There was an error in the speech recognition grammar or semantic tags, or the chosen
    grammar format or semantic tag format was unsupported.
    > [!NOTE]
    > This error is no longer part of the Web Speech API specification; the concept of grammar has been removed from the Web Speech API. Related features remain in the specification and are still recognized by supporting browsers for backwards compatibility, but they have no effect on speech recognition services.
- `language-not-supported`
  - : The user agent does not support the language specified in the [`lang`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/lang) attribute of the [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) object. The set of supported languages is browser-dependent, and there is no way to programmatically determine from front-end code the languages a user's browser supports for speech recognition.
- `network`
  - : Network communication required for completing the recognition failed.
- `no-speech`
  - : No speech was detected.
- `not-allowed`
  - : The user agent disallowed any speech input from occurring for reasons of security,
    privacy or user preference.
- `phrases-not-supported`
  - : The speech recognition model does not support [phrases](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/phrases) for [contextual biasing](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md).
- `service-not-allowed`
  - : The user agent disallowed the requested speech recognition service, either because
    the user agent doesn't support it or because of reasons of security, privacy or user
    preference. In this case it would allow another more suitable speech recognition
    service to be used instead.

## Examples

```js
const recognition = new SpeechRecognition();

recognition.onerror = (event) => {
  console.log(`Speech recognition error detected: ${event.error}`);
  console.log(`Additional information: ${event.message}`);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionErrorEvent/error)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionErrorEvent/error)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
