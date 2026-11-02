---
title: 'MDN — Translator: inputQuota property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Translator/inputQuota
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 15a5821d6093d78f9be0088e3e24a40ded7d24f06e8a01f3551cde6bae85d3b1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
upstream_status:
- experimental
---

# MDN — Translator: inputQuota property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Translator](Web-API-Translator--56f163a086.md) · [Translator: create() static method](Web-API-Translator-create_static--267f0dcdf7.md) · [Translator: measureInputUsage() method](Web-API-Translator-measureInputUsage--b594a5f958.md) · [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Translator/inputQuota) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/inputquota/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/inputquota/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Translator.inputQuota`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Translator/inputQuota)*[secure context required]*

The **`inputQuota`** read-only property of the [Translator](Web-API-Translator--56f163a086.md) interface returns the input quota available to the browser for generating translations.

## Value

A number specifying the available input quota.

This number is implementation-dependent. For example, it might be [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) if there are no limits beyond the user's memory and the maximum length of JavaScript strings, or it might be a number of tokens in the case of AI models that use a token/credits scheme.

The only guarantee is that `inputQuota` - [measureInputUsage()](Web-API-Translator-measureInputUsage--b594a5f958.md) will be non-negative if there is sufficient quota to translate the text.

## Examples

### Checking if you have enough quota

In the below snippet, we create a new `Translator` instance using [create()](Web-API-Translator-create_static--267f0dcdf7.md), then return the total input quota via `inputQuota` and the input quota usage for a translating a particular text string via [measureInputUsage()](Web-API-Translator-measureInputUsage--b594a5f958.md).

We then test to see if the individual input usage for that string is greater than the total available quota. If so, we throw an appropriate error; it not, we commence translating the string using [translate()](https://developer.mozilla.org/en-US/docs/Web/API/Translator/translate).

```js
const translator = await Translator.create({
  sourceLanguage: "en",
  targetLanguage: "ja",
});

const totalInputQuota = translator.inputQuota;
const inputUsage = await translator.measureInputUsage(myTextString);

if (inputUsage > totalInputQuota) {
  throw new Error("Insufficient quota to translate.");
} else {
  console.log("Quota available to translate.");
  const translation = await translator.translate(myTextString);
  // ...
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator/inputQuota)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator/inputQuota)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
