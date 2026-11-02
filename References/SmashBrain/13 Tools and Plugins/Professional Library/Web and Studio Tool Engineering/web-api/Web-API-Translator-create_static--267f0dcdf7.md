---
title: 'MDN — Translator: create() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Translator/create_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c50dde390e1995ba243b98c09cac28671c72d624a19aa8e5a7ca08ef4b32f0bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 350
upstream_status:
- experimental
---

# MDN — Translator: create() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Translator](Web-API-Translator--56f163a086.md) · [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Translator/create_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/create_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/create_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.Translator.create_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Translator/create_static)*[secure context required]*

The **`create()`** static method of the [Translator](Web-API-Translator--56f163a086.md) interface creates a new `Translator` instance that can be used to translate text.

> [!NOTE]
> The `create()` method requires [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md), that is, it must be invoked in response to a user action such as a mouse click or button press.

## Syntax

```js-nolint
Translator.create(options)
```

### Parameters

- `options`
  - : An object specifying configuration options for the `Translator`. Possible values include:
    - `sourceLanguage`
      - : A string specifying the expected language of the input text to be translated, which should be a valid [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag).
    - `targetLanguage`
      - : A string specifying the language that the input text will be translated into, which should be valid BCP 47 language tag.
    - `monitor` *[optional]*
      - : A callback function with a [CreateMonitor](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor) argument that enables monitoring download progress of the AI model.
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) object instance, which allows a `create()` operation to be aborted via the associated [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController). The exact effect is dependent on when [AbortController.abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) is called:
        - If `abort()` is called before the `create()` promise resolves, the `create()` operation is canceled.
        - If `abort()` is called after the `create()` promise fulfills, it has the same effect as calling [Translator.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/Translator/destroy): The resources assigned to the resulting `Translator` instance are released, and any ongoing and subsequent `Translator` method calls will reject with an `AbortError`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a `Translator` object instance.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the page's [Document](Web-API-Document--50ea3a2869.md) is not yet active.
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The network was not available to download the AI model.
    - The user has canceled the AI model download.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - Usage of the method is blocked by a [translator](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/translator) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).
    - The user has blocked the AI model download in some way.
    - The `create()` method wasn't called via [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation).
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The language tags specified in `sourceLanguage` or `targetLanguage` are invalid, or not supported. This is the case if the specified `sourceLanguage` and `targetLanguage` are the same.
    - An AI model to support the specified combination of `sourceLanguage` and `targetLanguage` is not available.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : General-purpose exception thrown if `Translator` creation failed for any other reason.

## Examples

### Basic `Translator` creation

```js
const translator = await Translator.create({
  sourceLanguage: "en",
  targetLanguage: "ja",
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator/create_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator/create_static)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
