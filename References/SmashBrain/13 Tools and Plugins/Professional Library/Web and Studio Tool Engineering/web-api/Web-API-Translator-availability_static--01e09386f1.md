---
title: 'MDN — Translator: availability() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Translator/availability_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dce2f2364e7bb9c54d41b874810b7f349a9fa4d075f795d8b4feb020d5390da2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 374
upstream_status:
- experimental
---

# MDN — Translator: availability() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Translator](Web-API-Translator--56f163a086.md) · [Translator: create() static method](Web-API-Translator-create_static--267f0dcdf7.md) · [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md) · [Permissions-Policy header](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Translator/availability_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/availability_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator/availability_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.Translator.availability_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Translator/availability_static)*[secure context required]*

The **`availability()`** static method of the [Translator](Web-API-Translator--56f163a086.md) interface returns an enumerated value that indicates the availability of the AI model for the given `Translator` configuration.

## Syntax

```js-nolint
Translator.availability(options)
```

### Parameters

- `options`
  - : An object specifying configuration options for the `Translator`. Possible values include:
    - `sourceLanguage`
      - : A string specifying the language of the input text to be translated, which should be a valid [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag).
    - `targetLanguage`
      - : A string specifying the language that the input text will be translated into, which should be valid BCP 47 language tag.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an enumerated value indicating whether support is available (or will be available) for a given `Translator` configuration, or `null` if support could not be determined.

Possible values include:

- `available`
  - : The browser supports the given configuration and it can be used immediately.
- `downloadable`
  - : The browser supports the given configuration, but it first needs to download an AI model, or some fine-tuning data for the model.
- `downloading`
  - : The browser supports the given configuration, but it has to finish an ongoing download before it can proceed.
- `unavailable`
  - : The browser does not support the given configuration. This value is also returned if the specified `sourceLanguage` and `targetLanguage` are the same, or if the Translator API is blocked by a [translator](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/translator) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the page's [Document](Web-API-Document--50ea3a2869.md) is not yet active.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if initialization of the AI model failed for any reason.
- `UnknownError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `availability()` call failed for any other reason, or a reason the user agent did not wish to disclose.

## Examples

### Basic `availability()` usage

In the following snippet, we start by checking the availability of the model for translating between two languages using the `availability()` method:

- If it returns `unavailable`, we print an appropriate error message to the console.
- If it returns `available`, we create a translator using the [create()](Web-API-Translator-create_static--267f0dcdf7.md) method, passing it the source and target languages. The required AI model is available, so we can use it immediately.
- If it returns a different value (that is, `downloadable` or `downloading`), we run the same `create()` method call, but this time we include a `monitor` that logs the percentage of the model downloaded each time the [downloadprogress](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor/downloadprogress_event) event fires.

```js
async function getTranslator(languages) {
  const availability = await Translator.availability(languages);

  if (availability === "unavailable") {
    console.log(
      `Translation not supported; try a different language combination.`,
    );
    return undefined;
  } else if (availability === "available") {
    return await Translator.create(languages);
  }
  return await Translator.create({
    ...languages,
    monitor(monitor) {
      monitor.addEventListener("downloadprogress", (e) => {
        console.log(`Downloaded ${Math.floor(e.loaded * 100)}%`);
      });
    },
  });
}

const translator = await getTranslator({
  sourceLanguage: "en",
  targetLanguage: "ja",
});
```

### Detecting language support

```js
async function langSupport(source, target) {
  const availability = await Translator.availability({
    sourceLanguage: source,
    targetLanguage: target,
  });
  return availability;
}

await langSupport("en", "fr");
await langSupport("en", "pt");
await langSupport("en", "zh");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator/availability_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator/availability_static)

## See also

- [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md)
