---
title: MDN — Summarizer API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b258c34d428c7335be6b8f36e778890b6055e230c177583d2a866c195f72000
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 464
upstream_status:
- experimental
---

# MDN — Summarizer API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Summarizer](Web-API-Summarizer--e07a34e819.md) · [Summarizer: availability() static method](Web-API-Summarizer-availability_static--e305998f1a.md) · [Summarizer: create() static method](Web-API-Summarizer-create_static--d8c2f3baea.md) · [Summarizer: summarize() method](Web-API-Summarizer-summarize--7f8579b81b.md) · [Using the Summarizer API](Web-API-Summarizer_API-Using--1e64f20dc9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Summarizer`
- spec-urls: `https://webmachinelearning.github.io/writing-assistance-apis/#summarizer-api`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API)[MDN DefaultAPISidebar — Summarizer API](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API)

The **Summarizer API** summarizes a given body of text via a browser's internal AI model (which may differ between browsers).

## Concepts and usage

Writing a summary of a larger body of text is a common writing task, and one that AI is well-suited to. Typical use cases include:

- Providing a summary of a full article so the reader can judge whether to read the whole thing.
- Summarizing a meeting transcript so those joining the meeting late can get up to speed with what they've missed.
- Summarizing a set of product reviews to quickly communicate overall sentiment.

The Summarizer API provides an asynchronous ([Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based) mechanism for a website to feed a body of text into the browser's own internal AI model and request that it returns a summary of the text based on specified options.

This is done using the functionality made available by the [Summarizer](Web-API-Summarizer--e07a34e819.md) interface, in a two-step process:

1. Create a `Summarizer` object instance using the [Summarizer.create()](Web-API-Summarizer-create_static--d8c2f3baea.md) static method, specifying options for what kind of summary you want written. Options include length, type (for example, "tldr" or key points), format (plain text or markdown), and input and output languages.
   > [!NOTE]
   > If you want to check whether the browser AI model is able to support your preferences, you can do so with the [Summarizer.availability()](Web-API-Summarizer-availability_static--e305998f1a.md) static method.
2. Run the [Summarizer.summarize()](Web-API-Summarizer-summarize--7f8579b81b.md) instance method to request the summary.

You can cancel a pending `create()` or `summarize()` operation using an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).

After a `Summarizer` instance has been created, you can release its assigned resources and stop any further activity by calling its [Summarizer.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/destroy) method. You are encouraged to do this after you've finished with the `Summarizer` object as it can consume a lot of resources.

See [Using the Summarizer API](Web-API-Summarizer_API-Using--1e64f20dc9.md) for a walkthrough of how the API works.

## Interfaces

- [CreateMonitor](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor) *[experimental]*
  - : Provides information on the progress of an AI model download, for example a language pack or some fine-tuning data.
- [Summarizer](Web-API-Summarizer--e07a34e819.md) *[experimental]*
  - : Contains all the functionality for the Summarizer API, including checking AI model availability, creating a new `Summarizer` instance, using it to generate a new summary, and more.

## HTTP headers

- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md); the [summarizer](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/summarizer) directive
  - : Controls access to the Summarizer API. Where a policy specifically disallows the use of the Summarizer API, any attempts to call the API's methods will fail with a `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md).

## Security considerations

The specification requires that a user has recently interacted with the page when creating `Summarizer` objects ([transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required).

In addition, the specification controls access to the API via [summarizer](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/summarizer) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directives.

## Examples

For a full example, see [Using the Summarizer API](Web-API-Summarizer_API-Using--1e64f20dc9.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API)

## See also

- [Summarize with built-in AI](https://developer.chrome.com/docs/ai/summarizer-api) on developer.chrome.com (2025)
- [Web AI demos](https://chrome.dev/web-ai-demos/) on chrome.dev
