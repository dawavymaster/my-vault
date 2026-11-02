---
title: 'MDN — SpeechRecognitionPhrase: SpeechRecognitionPhrase() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/SpeechRecognitionPhrase
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5fe699b2decfd7a809224e88e900e5a0bf30bfa2662a93a5cbe72791bb1eab98
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
upstream_status:
- experimental
---

# MDN — SpeechRecognitionPhrase: SpeechRecognitionPhrase() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) · [SpeechRecognitionPhrase](Web-API-SpeechRecognitionPhrase--5bfd0a623d.md) · [Using the Web Speech API](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/SpeechRecognitionPhrase) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognitionphrase/speechrecognitionphrase/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognitionphrase/speechrecognitionphrase/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.SpeechRecognitionPhrase.SpeechRecognitionPhrase`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/SpeechRecognitionPhrase)

The **`SpeechRecognitionPhrase()`** constructor creates a new [SpeechRecognitionPhrase](Web-API-SpeechRecognitionPhrase--5bfd0a623d.md) object.

An array of `SpeechRecognitionPhrase` objects is passed into the speech recognition engine via the [SpeechRecognition.phrases](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/phrases) property for [contextual biasing](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md).

## Syntax

```js-nolint
new SpeechRecognitionPhrase(phrase)
new SpeechRecognitionPhrase(phrase, boost)
```

### Parameters

- `phrase`
  - : A string containing a word or phrase you want boosted.
- `boost` *[optional]*
  - : A floating point number between `0.0` and `10.0` (inclusive) that represents the weight you want to apply to the `phrase`. This value is roughly equivalent to the natural log of the number of times more likely the website thinks this phrase to appear than what the speech recognition model knows. Higher values make the `phrase` more likely to be recognized. A value of `0.0` means the phrase is not boosted at all, whereas a value of `10.0` means the phrase is extremely likely to appear. If not specified, the `boost` defaults to `1.0`.
    > [!NOTE]
    > A high value such as `9.0` or `10.0` might make the recognition engine erroneously recognize other phrases as the specified phrase. Therefore, such values should be used rarely when constructing `SpeechRecognitionPhrase` objects.

### Return value

A new [SpeechRecognitionPhrase](Web-API-SpeechRecognitionPhrase--5bfd0a623d.md) object.

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The specified `boost` value is less than `0.0` or greater than `10.0`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/SpeechRecognitionPhrase)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/SpeechRecognitionPhrase)

## See also

- [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md)
- [SpeechRecognition.phrases](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/phrases)
