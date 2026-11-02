---
title: 'MDN — LanguageDetector: measureInputUsage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/measureInputUsage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a166e36eb56c46e2938ac9b3e7d8d04275cc7fa2736f438cc3ae269a4f4f467b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
upstream_status:
- experimental
---

# MDN — LanguageDetector: measureInputUsage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) · [LanguageDetector: create() static method](Web-API-LanguageDetector-create_static--badf286609.md) · [LanguageDetector: detect() method](Web-API-LanguageDetector-detect--6d1069d968.md) · [LanguageDetector: inputQuota property](Web-API-LanguageDetector-inputQuota--7bc9336771.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/measureInputUsage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/measureinputusage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/measureinputusage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.LanguageDetector.measureInputUsage`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/measureInputUsage)*[secure context required]*

The **`measureInputUsage()`** method of the [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) interface reports how much input quota would be used by a language detection operation for a given text input.

## Syntax

```js-nolint
measureInputUsage(input)
measureInputUsage(input, options)
```

### Parameters

- `input`
  - : A string representing the input text you want an input usage measurement for.
- `options` *[optional]*
  - : An object specifying configuration options for the `measureInputUsage()` operation. Possible values include:
    - `signal`
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) object instance, which allows the `measureInputUsage()` operation to be aborted via the associated [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a number specifying the [inputQuota](Web-API-LanguageDetector-inputQuota--7bc9336771.md) usage of the given input text.

This number is implementation-dependent; if it is less than the [inputQuota](Web-API-LanguageDetector-inputQuota--7bc9336771.md), the string's language can be detected.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if usage of the `LanguageDetector` API is blocked by a [language-detector](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-detector) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).
- `UnknownError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `measureInputUsage()` call failed for any other reason, or a reason the user agent did not wish to disclose.

## Examples

### Checking if you have enough quota

In the below snippet, we create a new `LanguageDetector` instance using [create()](Web-API-LanguageDetector-create_static--badf286609.md), then return the total input quota via [inputQuota](Web-API-LanguageDetector-inputQuota--7bc9336771.md) and the input quota usage for a detecting a particular text string's language via `measureInputUsage()`.

We then test to see if the individual input usage for that string is greater than the total available quota. If so, we throw an appropriate error; it not, we commence detecting the string's language using [detect()](Web-API-LanguageDetector-detect--6d1069d968.md).

```js
const detector = await LanguageDetector.create({
  expectedInputLanguages: ["en-US", "zh"],
});

const totalInputQuota = detector.inputQuota;
const inputUsage = await detector.measureInputUsage(myTextString);

if (inputUsage > totalInputQuota) {
  throw new Error("Insufficient quota to detect languages.");
} else {
  console.log("Quota available to detect languages.");
  const results = await detector.detect(myTextString);
  // ...
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/measureInputUsage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/measureInputUsage)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
