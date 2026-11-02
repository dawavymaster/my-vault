---
title: MDN — SpeechRecognitionPhrase
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00006ddbcc0eff7a4eed5666826383c52d1692571fd79f61eb9ca9a71a32698d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
upstream_status:
- experimental
---

# MDN — SpeechRecognitionPhrase

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) · [SpeechRecognitionPhrase: SpeechRecognitionPhrase() constructor](Web-API-SpeechRecognitionPhrase-SpeechRecognitionPhrase--e635b8666e.md) · [SpeechRecognitionPhrase: boost property](Web-API-SpeechRecognitionPhrase-boost--8de49a8be7.md) · [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) · [Using the Web Speech API](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognitionphrase/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognitionphrase/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SpeechRecognitionPhrase`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase)

The **`SpeechRecognitionPhrase`** interface of the [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) represents a phrase that can be passed to the speech recognition engine for [contextual biasing](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md).

## Instance properties

- [SpeechRecognitionPhrase.boost](Web-API-SpeechRecognitionPhrase-boost--8de49a8be7.md) *[read-only]* *[experimental]*
  - : A floating point number representing the amount of boost you want to apply to the corresponding `phrase`.
- [SpeechRecognitionPhrase.phrase](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase/phrase) *[read-only]* *[experimental]*
  - : A string containing the word or phrase you want boosted in the recognition engine's bias.

## Examples

### Basic usage

The following code first creates an array containing the phrases to boost and their [boost](Web-API-SpeechRecognitionPhrase-boost--8de49a8be7.md) values. We convert this data into an `ObservableArray` of `SpeechRecognitionPhrase` objects by mapping the original array elements to [SpeechRecognitionPhrase()](Web-API-SpeechRecognitionPhrase-SpeechRecognitionPhrase--e635b8666e.md) constructor calls:

```js
const phraseData = [
  { phrase: "azure", boost: 5.0 },
  { phrase: "khaki", boost: 3.0 },
  { phrase: "tan", boost: 2.0 },
];

const phraseObjects = phraseData.map(
  (p) => new SpeechRecognitionPhrase(p.phrase, p.boost),
);
```

After creating a [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) instance, we add our contextual biasing phrases by setting the `phraseObjects` array as the value of the [SpeechRecognition.phrases](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/phrases) property:

```js
const recognition = new SpeechRecognition();
recognition.continuous = false;
recognition.lang = "en-US";
recognition.interimResults = false;
recognition.processLocally = true;
recognition.phrases = phraseObjects;

// …
```

This code is excerpted from our [on-device speech color changer](https://github.com/mdn/dom-examples/tree/main/web-speech-api/on-device-speech-color-changer) ([run the demo live](https://mdn.github.io/dom-examples/web-speech-api/on-device-speech-color-changer/)). See [Using the Web Speech API](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md) for a full explanation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionPhrase)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
- [SpeechRecognition.phrases](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/phrases)
