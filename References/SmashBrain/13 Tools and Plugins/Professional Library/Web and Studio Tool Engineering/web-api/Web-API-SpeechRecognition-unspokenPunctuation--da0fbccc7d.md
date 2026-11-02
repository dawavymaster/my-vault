---
title: 'MDN — SpeechRecognition: unspokenPunctuation property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/unspokenPunctuation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 03cf5e41f6f098bb3653b5d1db334bd75a521c19315ef972f9dbf2eca760b957
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 281
upstream_status:
- experimental
---

# MDN — SpeechRecognition: unspokenPunctuation property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) · [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/unspokenPunctuation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognition/unspokenpunctuation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognition/unspokenpunctuation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SpeechRecognition.unspokenPunctuation`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/unspokenPunctuation)

The **`unspokenPunctuation`** property of the
[SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) interface specifies whether the speech recognition engine will infer and insert punctuation marks based on the user's natural speech patterns.

## Value

A boolean value.

- If set to `true`, punctuation will be inferred and inserted automatically.
- If set to `false` (the default), no punctuation will be inserted automatically.

## Description

By default, text output by the Web Speech API's speech recognition engine is unpunctuated. To get this text ready for presentation, an additional step is required to add punctuation in appropriate places, for example by manual editing, or using some kind of Natural Language Processing (NLP) model to infer punctuation. Users can help by manually speaking punctuation (for example, stopping to say "comma" or "question mark"), but this still normally requires processing and is inconvenient.

This process can be made much easier by using the `unspokenPunctuation` property. Setting it to `true` causes the speech recognition engine to automatically infer and insert punctuation marks (such as periods, commas, and question marks) based on the user's natural pauses, grammatical structure, and prosody.

For example, speaking the line

"I am hungry [insert pause] and I must eat soon."

would result in the engine outputting

"I am hungry, and I must eat soon."

The output is not always perfect, but it results in text that is much closer to presentation quality than when `unspokenPunctuation` is not used.

## Examples

### Basic usage

The following code creates a new `SpeechRecognition` object instance using the [SpeechRecognition()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/SpeechRecognition) constructor, then specifies that it should infer punctuation marks by setting `unspokenPunctuation` to `true`:

```js
const recognition = new SpeechRecognition();
recognition.unspokenPunctuation = true;
```

See this in action in the [Web Speech API Playground](https://speech.evanliu.com/).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/unspokenPunctuation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/unspokenPunctuation)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
