---
title: 'MDN — Translator: measureInputUsage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Translator/measureInputUsage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 361f5b1fd2e26bb6ec2088b82e76d6dff20cca460c67773b7b3c0a86aa5b522c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
upstream_status:
- experimental
---

# MDN — Translator: measureInputUsage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Translator](Web-API-Translator--56f163a086.md) · [Translator: create() static method](Web-API-Translator-create_static--267f0dcdf7.md) · [Translator: inputQuota property](Web-API-Translator-inputQuota--5cce1e75ae.md) · [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Translator/measureInputUsage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/measureinputusage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/measureinputusage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Translator.measureInputUsage`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Translator/measureInputUsage)*[secure context required]*

The **`measureInputUsage()`** method of the [Translator](Web-API-Translator--56f163a086.md) interface reports how much input quota would be used by a translation operation for a given text input.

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

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a number specifying the [inputQuota](Web-API-Translator-inputQuota--5cce1e75ae.md) usage of the given input text.

This number is implementation-dependent; if it is less than the [inputQuota](Web-API-Translator-inputQuota--5cce1e75ae.md), the string can be translated.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if usage of the `Translator` API is blocked by a [translator](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/translator) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).
- `NotReadableError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the output translation was filtered by the user agent, for example because it was detected to be harmful, inaccurate, or nonsensical.
- `UnknownError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `measureInputUsage()` call failed for any other reason, or a reason the user agent did not wish to disclose.

## Examples

### Checking if you have enough quota

In the below snippet, we create a new `Translator` instance using [create()](Web-API-Translator-create_static--267f0dcdf7.md), then return the total input quota via [inputQuota](Web-API-Translator-inputQuota--5cce1e75ae.md) and the input quota usage for a translating a particular text string via `measureInputUsage()`.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator/measureInputUsage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator/measureInputUsage)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
