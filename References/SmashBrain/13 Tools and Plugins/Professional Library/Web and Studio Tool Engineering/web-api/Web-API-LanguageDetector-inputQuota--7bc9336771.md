---
title: 'MDN — LanguageDetector: inputQuota property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/inputQuota
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3551dd799e528c3f8e64ec8621025fd3414251fa470e6a7d72371c9f5a74f607
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
upstream_status:
- experimental
---

# MDN — LanguageDetector: inputQuota property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) · [LanguageDetector: create() static method](Web-API-LanguageDetector-create_static--badf286609.md) · [LanguageDetector: detect() method](Web-API-LanguageDetector-detect--6d1069d968.md) · [LanguageDetector: measureInputUsage() method](Web-API-LanguageDetector-measureInputUsage--a346a7a5ed.md) · [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/inputQuota) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/inputquota/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/inputquota/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.LanguageDetector.inputQuota`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/inputQuota)*[secure context required]*

The **`inputQuota`** read-only property of the [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) interface returns the input quota available to the browser for detecting languages.

## Value

A number specifying the available input quota.

This number is implementation-dependent. For example, it might be [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) if there are no limits beyond the user's memory and the maximum length of JavaScript strings, or it might be a number of tokens in the case of AI models that use a token/credits scheme.

The only guarantee is that `inputQuota` - [measureInputUsage()](Web-API-LanguageDetector-measureInputUsage--a346a7a5ed.md) will be non-negative if there is sufficient quota to detect the text's language.

## Examples

### Checking if you have enough quota

In the below snippet, we create a new `LanguageDetector` instance using [create()](Web-API-LanguageDetector-create_static--badf286609.md), then return the total input quota via `inputQuota` and the input quota usage for detecting a particular text string's language via [measureInputUsage()](Web-API-LanguageDetector-measureInputUsage--a346a7a5ed.md).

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/inputQuota)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/inputQuota)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
