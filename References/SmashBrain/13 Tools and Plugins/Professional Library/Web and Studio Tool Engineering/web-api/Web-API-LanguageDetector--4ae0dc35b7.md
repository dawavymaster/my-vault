---
title: MDN — LanguageDetector
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb0b516b43f0e6b7bb6c14ab472634fe373e0fec0314ec722121b83fe2d6081c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
upstream_status:
- experimental
---

# MDN — LanguageDetector

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [LanguageDetector: availability() static method](Web-API-LanguageDetector-availability_static--c08a5d77fb.md) · [LanguageDetector: create() static method](Web-API-LanguageDetector-create_static--badf286609.md) · [LanguageDetector: detect() method](Web-API-LanguageDetector-detect--6d1069d968.md) · [LanguageDetector: inputQuota property](Web-API-LanguageDetector-inputQuota--7bc9336771.md) · [LanguageDetector: measureInputUsage() method](Web-API-LanguageDetector-measureInputUsage--a346a7a5ed.md) · [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.LanguageDetector`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector)*[secure context required]*

The **`LanguageDetector`** interface of the [Translator and Language Detector APIs](https://developer.mozilla.org/en-US/docs/Web/API/Translator%20and%20Language%20Detector%20APIs) contains all the language detection functionality, including checking AI model availability, creating a new `LanguageDetector` instance, using it to detect a language, and more.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector)

## Instance properties

- [inputQuota](Web-API-LanguageDetector-inputQuota--7bc9336771.md) *[read-only]* *[experimental]*
  - : The input quota available to the browser for detecting languages.
- [expectedInputLanguages](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/expectedInputLanguages) *[read-only]* *[experimental]*
  - : The expected languages to be detected in the input text.

## Static methods

- [availability()](Web-API-LanguageDetector-availability_static--c08a5d77fb.md) *[experimental]*
  - : Returns an enumerated value that indicates whether the browser AI model supports a given `LanguageDetector` configuration.
- [create()](Web-API-LanguageDetector-create_static--badf286609.md) *[experimental]*
  - : Creates a new `LanguageDetector` instance to detect languages.

## Instance methods

- [destroy()](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/destroy) *[experimental]*
  - : Releases the resources assigned to the `LanguageDetector` instance it is called on and stops any further activity on it.
- [detect()](Web-API-LanguageDetector-detect--6d1069d968.md) *[experimental]*
  - : Detects the closest matching language or languages that a given text string is most likely to be written in.
- [measureInputUsage()](Web-API-LanguageDetector-measureInputUsage--a346a7a5ed.md) *[experimental]*
  - : Reports how much input quota would be used by a language detection operation for a given text input.

## Examples

See [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md) for a complete example.

### Creating a `LanguageDetector` instance

```js
const detector = await LanguageDetector.create({
  expectedInputLanguages: ["en-US", "zh"],
});
```

> [!NOTE]
> Different implementations will likely support different languages.

### Detecting languages

```js
const results = await detector.detect(myTextString);

results.forEach((result) => {
  console.log(`${result.detectedLanguage}: ${result.confidence}`);
});

// Results in logs like this:
// la: 0.8359838724136353
// es: 0.017705978825688362
// sv: 0.012977192178368568
// en: 0.011148443445563316
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
