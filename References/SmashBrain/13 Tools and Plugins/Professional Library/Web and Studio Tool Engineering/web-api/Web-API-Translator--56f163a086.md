---
title: MDN — Translator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Translator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a39eceaef62db9de158fa8db62c3a33673c7ca4af4c8467c339487bd446160a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
upstream_status:
- experimental
---

# MDN — Translator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [Translator: availability() static method](Web-API-Translator-availability_static--01e09386f1.md) · [Translator: create() static method](Web-API-Translator-create_static--267f0dcdf7.md) · [Translator: inputQuota property](Web-API-Translator-inputQuota--5cce1e75ae.md) · [Translator: measureInputUsage() method](Web-API-Translator-measureInputUsage--b594a5f958.md) · [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Translator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Translator`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Translator)*[secure context required]*

The **`Translator`** interface of the [Translator and Language Detector APIs](https://developer.mozilla.org/en-US/docs/Web/API/Translator%20and%20Language%20Detector%20APIs) contains all the associated translation functionality, including checking AI model availability, creating a new `Translator` instance, using it to create a translation, and more.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator)

## Instance properties

- [inputQuota](Web-API-Translator-inputQuota--5cce1e75ae.md) *[read-only]* *[experimental]*
  - : The input quota available to the browser for generating translations.
- [sourceLanguage](https://developer.mozilla.org/en-US/docs/Web/API/Translator/sourceLanguage) *[read-only]* *[experimental]*
  - : The expected language of the input text to be translated.
- [targetLanguage](https://developer.mozilla.org/en-US/docs/Web/API/Translator/targetLanguage) *[read-only]* *[experimental]*
  - : The language that the input text will be translated into.

## Static methods

- [availability()](Web-API-Translator-availability_static--01e09386f1.md) *[experimental]*
  - : Returns an enumerated value that indicates the availability of the AI model for the given `Translator` configuration.
- [create()](Web-API-Translator-create_static--267f0dcdf7.md) *[experimental]*
  - : Creates a new `Translator` instance from which to generate translations.

## Instance methods

- [destroy()](https://developer.mozilla.org/en-US/docs/Web/API/Translator/destroy) *[experimental]*
  - : Releases the resources assigned to the `Translator` instance it is called on and stops any further activity on it.
- [measureInputUsage()](Web-API-Translator-measureInputUsage--b594a5f958.md) *[experimental]*
  - : Reports how much input quota would be used by a translation operation for a given text input.
- [translate()](https://developer.mozilla.org/en-US/docs/Web/API/Translator/translate) *[experimental]*
  - : Returns a string containing a translation of the input string.
- [translateStreaming()](https://developer.mozilla.org/en-US/docs/Web/API/Translator/translateStreaming) *[experimental]*
  - : Generates a translation of the input string as a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md).

## Examples

See [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md) for a complete example.

### Creating a `Translator` instance

```js
const translator = await Translator.create({
  sourceLanguage: "en",
  targetLanguage: "ja",
});
```

### Generating a translation

```js
const translation = await translator.translate(myTextString);
console.log(translation);
```

### Generating a translation stream

```js
const stream = translator.translateStreaming(myTextString);
let translation = "";

for await (const chunk of stream) {
  translation += chunk;
}

console.log("Stream complete");
console.log(translation);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
