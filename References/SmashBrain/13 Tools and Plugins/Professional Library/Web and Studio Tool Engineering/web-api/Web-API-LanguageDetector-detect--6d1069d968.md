---
title: 'MDN — LanguageDetector: detect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/detect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0d3223a8339ae66691880c3bbaa8adca11740af5ab2ef64008af892ee30a3fea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
upstream_status:
- experimental
---

# MDN — LanguageDetector: detect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) · [LanguageDetector: create() static method](Web-API-LanguageDetector-create_static--badf286609.md) · [LanguageDetector: inputQuota property](Web-API-LanguageDetector-inputQuota--7bc9336771.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/detect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/detect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/detect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.LanguageDetector.detect`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/detect)*[secure context required]*

The **`detect()`** method of the [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) interface detects the closest matching language or languages that a given text string is most likely to be written in.

## Syntax

```js-nolint
detect(input)
detect(input, options)
```

### Parameters

- `input`
  - : A string representing the text to have its language detected.
- `options` *[optional]*
  - : An object specifying configuration options for the `detect()` operation. Possible values include:
    - `signal`
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) object instance, which allows the `detect()` operation to be aborted via the associated [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an array of objects representing the detected languages. Each object contains the following properties:

- `detectedLanguage`
  - : A [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag) representing the detected language.
- `confidence`
  - : A number between `0` and `1` representing the AI model's confidence that the detected language is correct.

The sum of all the returned `confidence` values should theoretically be 1, however, it may be lower because very low confidence values are excluded from the results.

The last array element returned will always have a `detectedLanguage` value of `und` — this is an abbreviation of "undetermined", and represents the probability that the text is not written in a language the model knows.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `LanguageDetector` was previously destroyed (had [LanguageDetector.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/destroy) called on it, or was aborted via its abort [`signal`](Web-API-LanguageDetector-create_static--badf286609.md) after creation).
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the current [Document](Web-API-Document--50ea3a2869.md) is not active.
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Thrown if the language detection operation exceeds the available [inputQuota](Web-API-LanguageDetector-inputQuota--7bc9336771.md).

## Examples

### Basic `detect()` usage

```js
const detector = await LanguageDetector.create({
  expectedInputLanguages: ["en-US", "zh"],
});

const results = await detector.detect(myTextString);

results.forEach((result) => {
  console.log(`${result.detectedLanguage}: ${result.confidence}`);
});

// Results in logs like this:
// la: 0.8359838724136353
// es: 0.017705978825688362
// sv: 0.012977192178368568
// en: 0.011148443445563316
// und: 0.0003214875760022551
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/detect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/detect)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
