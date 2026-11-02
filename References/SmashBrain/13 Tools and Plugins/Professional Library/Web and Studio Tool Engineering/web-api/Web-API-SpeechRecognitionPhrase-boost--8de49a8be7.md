---
title: 'MDN — SpeechRecognitionPhrase: boost property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/boost
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6a5183e96cfe3e6f8be82dca2d8eae63e0efa1945197caebf87e9f9740d5e861
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
upstream_status:
- experimental
---

# MDN — SpeechRecognitionPhrase: boost property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SpeechRecognitionPhrase](Web-API-SpeechRecognitionPhrase--5bfd0a623d.md) · [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/boost) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognitionphrase/boost/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognitionphrase/boost/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SpeechRecognitionPhrase.boost`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/boost)

The **`boost`** read-only property of the
[SpeechRecognitionPhrase](Web-API-SpeechRecognitionPhrase--5bfd0a623d.md) interface returns a floating point number representing the weight you want to give the corresponding [phrase](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/phrase).

## Value

A floating point number between `0.0` and `10.0` (inclusive) that represents the weight you want to apply to the `phrase`. This value is roughly equivalent to the natural log of the number of times more likely the website thinks this phrase to appear than what the speech recognition model knows. Higher values make the `phrase` more likely to be recognized.

A high value such as `9.0` or `10.0` might make the recognition engine erroneously recognize other phrases as the specified phrase. Therefore, such values should be used rarely when constructing `SpeechRecognitionPhrase` objects.

## Examples

### Basic usage

The [SpeechRecognition.phrases](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/phrases) property holds an array of `SpeechRecognitionPhrase` objects representing contextual biasing phrases. This array can be modified just like a normal JavaScript array, for example by pushing new phrases to it dynamically:

```js
recognition.phrases.push(new SpeechRecognitionPhrase("thistle", 5.0));
```

You can then access these objects and their properties like so. To return the `boost` value of the added phrase, you could do this:

```js
// Should return 5.0
recognition.phrases[0].boost;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/boost)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/boost)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
