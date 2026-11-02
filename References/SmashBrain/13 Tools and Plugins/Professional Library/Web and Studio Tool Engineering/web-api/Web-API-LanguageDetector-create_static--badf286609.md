---
title: 'MDN — LanguageDetector: create() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/create_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 97e261d318376350aaf82720250d3bb3d6e76585cd8c68a2158d816c22f02906
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 315
upstream_status:
- experimental
---

# MDN — LanguageDetector: create() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) · [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/create_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/create_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagedetector/create_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.LanguageDetector.create_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/create_static)*[secure context required]*

The **`create()`** static method of the [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) interface creates a new `LanguageDetector` instance to detect languages.

> [!NOTE]
> The `create()` method requires [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md), that is, it must be invoked in response to a user action such as a mouse click or button press.

## Syntax

```js-nolint
LanguageDetector.create(options)
```

### Parameters

- `options`
  - : An object specifying configuration options for the `LanguageDetector`. Possible values include:
    - `expectedInputLanguages`
      - : An array of strings specifying the expected languages of the input text, which helps improve the accuracy of the language detection. These should be valid [BCP 47 language tags](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag). Defaults to `["en"]`.
    - `monitor` *[optional]*
      - : A callback function with a [CreateMonitor](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor) argument that enables monitoring download progress of the AI model.
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) object instance, which allows a `create()` operation to be aborted via the associated [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController). The exact effect is dependent on when [AbortController.abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) is called:
        - If `abort()` is called before the `create()` promise resolves, the `create()` operation is canceled.
        - If `abort()` is called after the `create()` promise fulfills, it has the same effect as calling [LanguageDetector.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/destroy): The resources assigned to the resulting `LanguageDetector` instance are released, and any ongoing and subsequent `LanguageDetector` method calls will reject with an `AbortError`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a `LanguageDetector` object instance.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the page's [Document](Web-API-Document--50ea3a2869.md) is not yet active.
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The network was not available to download the AI model.
    - The user has canceled the AI model download.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - Usage of the method is blocked by a [language-detector](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-detector) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).
    - The user has blocked the AI model download in some way.
    - The `create()` method wasn't called via [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation).
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The language tags specified in `expectedInputLanguages` are invalid, or not supported.
    - An AI model to support the specified `expectedInputLanguages` is not available.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : General-purpose exception thrown if `LanguageDetector` creation failed for any other reason.

## Examples

### Basic `LanguageDetector` creation

```js
const detector = await LanguageDetector.create({
  expectedInputLanguages: ["en-US", "zh"],
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/create_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/create_static)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
