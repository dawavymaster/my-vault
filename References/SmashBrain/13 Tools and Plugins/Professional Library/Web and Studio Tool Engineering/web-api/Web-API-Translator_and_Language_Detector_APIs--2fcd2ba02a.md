---
title: MDN — Translator and Language Detector APIs
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Translator_and_Language_Detector_APIs
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6674a38b8da881a83557de69a8004a486ac2d28ff99d5b5e6a8ae3df1daada45
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 585
upstream_status:
- experimental
---

# MDN — Translator and Language Detector APIs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) · [LanguageDetector: availability() static method](Web-API-LanguageDetector-availability_static--c08a5d77fb.md) · [LanguageDetector: create() static method](Web-API-LanguageDetector-create_static--badf286609.md) · [LanguageDetector: detect() method](Web-API-LanguageDetector-detect--6d1069d968.md) · [Translator](Web-API-Translator--56f163a086.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Translator_and_Language_Detector_APIs) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator_and_language_detector_apis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/translator_and_language_detector_apis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Translator`
- spec-urls: `https://webmachinelearning.github.io/translation-api`

## Reference text

[MDN DefaultAPISidebar — Translator and Language Detector APIs](https://developer.mozilla.org/en-US/docs/Web/API/Translator_and_Language_Detector_APIs)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Translator_and_Language_Detector_APIs)*[secure context required]*

The **Translator and Language Detector APIs** provide functionality to detect the language that text is written in, and to translate text into different languages, via a browser's own internal AI model (which may differ between browsers).

## Concepts and usage

Translating a body of text is a common task on today's web. Typical use cases include:

- On-the-fly translation of an article that isn't available in your language.
- Translating a user's support requests into a language the support agent understands.
- Facilitating chats between users that don't speak each other's languages.

Detecting the language of a body of test is an important precursor for successful automated translation, but has other uses beyond direct translation. For example, it allows automatic UI configuration based on user text entry, ranging from updating UI and error strings, to automatically loading appropriate dictionaries for spell checking or curse word detection.

AI is well-suited to facilitating language detection and translation. The Translator and Language Detector APIs provide asynchronous ([Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based) mechanisms for a website to detect languages and translate text via the browser's own internal AI model. This is useful and efficient because the browser handles the service, rather than the developer having to rely on the user downloading AI models, or host or pay for a cloud-based translation service.

- Language detection is done via the [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) interface. A `LanguageDetector` object instance is created using the [LanguageDetector.create()](Web-API-LanguageDetector-create_static--badf286609.md) static method, then the [detect()](Web-API-LanguageDetector-detect--6d1069d968.md) instance method is passed the text string to detect the language for.
- Translation is done via the [Translator](Web-API-Translator--56f163a086.md) interface. A `Translator` object instance is created using the [Translator.create()](Web-API-Translator-create_static--267f0dcdf7.md) static method, then the [translate()](https://developer.mozilla.org/en-US/docs/Web/API/Translator/translate) instance method is passed the text string to translate.

You can cancel a pending `create()`, `detect()`, or `translate()` operation using an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).

After a `LanguageDetector` or `Translator` instance has been created, you can release its assigned resources and stop any further activity by calling its [LanguageDetector.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/LanguageDetector/destroy)/[Translator.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/Translator/destroy) method. You are encouraged to do this after you've finished with the object as it can consume a lot of resources.

See [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md) for a walkthrough of how to use the APIs.

## Interfaces

- [CreateMonitor](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor) *[experimental]*
  - : Provides information on the progress of an AI model download, for example a language pack or some fine-tuning data.
- [LanguageDetector](Web-API-LanguageDetector--4ae0dc35b7.md) *[experimental]*
  - : Contains all the language detection functionality, including checking AI model availability, creating a new `LanguageDetector` instance, using it to detect a language, and more.
- [Translator](Web-API-Translator--56f163a086.md) *[experimental]*
  - : Contains all the translation functionality, including checking AI model availability, creating a new `Translator` instance, using it to create a translation, and more.

## HTTP headers

- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md); the [language-detector](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-detector) directive
  - : Controls access to the language detection functionality.
    Where a policy specifically disallows its use, the [LanguageDetector.availability()](Web-API-LanguageDetector-availability_static--c08a5d77fb.md) static method will return `unavailable`, and any attempts to call other `LanguageDetector` methods will fail with a `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md).
- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md); the [translator](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/translator) directive
  - : Controls access to the translation functionality.
    Where a policy specifically disallows its use, the [Translator.availability()](Web-API-Translator-availability_static--01e09386f1.md) static method will return `unavailable`, and any attempts to call other `Translator` methods will fail with a `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md).

## Security considerations

Creation of `LanguageDetector` and `Translator` objects requires that the user has recently interacted with the page ([transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required).

Access to the API is also controlled via [language-detector](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-detector) and [translator](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/translator) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directives.

## Examples

For a full example, see [Using the Translator and Language Detector APIs](Web-API-Translator_and_Language_Detector_APIs-Using--1c346f2079.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator_and_Language_Detector_APIs)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Translator_and_Language_Detector_APIs)

## See also

- [Language detection with built-in AI](https://developer.chrome.com/docs/ai/language-detection) on developer.chrome.com (2025)
- [Translation with built-in AI](https://developer.chrome.com/docs/ai/translator-api) on developer.chrome.com (2025)
