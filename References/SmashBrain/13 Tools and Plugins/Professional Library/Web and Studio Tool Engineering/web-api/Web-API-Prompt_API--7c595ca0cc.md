---
title: MDN — Prompt API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27f6e6c07dff37b4dd616ba22b718a9831b123ca40c87b28120a2e008ce11aec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 627
---

# MDN — Prompt API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web standards](../glossary/Glossary-Web_standards--6f70d766f2.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) · [LanguageModel: append() method](Web-API-LanguageModel-append--ebd775d1b9.md) · [LanguageModel: availability() static method](Web-API-LanguageModel-availability_static--6d20961a2c.md) · [LanguageModel: create() static method](Web-API-LanguageModel-create_static--bb7f346fde.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/prompt_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/prompt_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.LanguageModel`
- spec-urls: `https://webmachinelearning.github.io/prompt-api/`

## Reference text

[MDN DefaultAPISidebar — Prompt API](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API)*[secure context required]*

> [!WARNING]
> This feature is currently opposed by two browser vendor(s). See the [Standards positions](#standards_positions) section below for details of opposition.

The **Prompt API** allows web pages to directly prompt a language model provided by the user agent via a JavaScript interface, without needing to manage implementation-specific details of the AI model being used.

## Concepts and usage

Using AI prompts to return information is very common on the web, with examples including rapid information look up, code and content generation, chatbots to provide customer service functions, image identification and description, audio transcription, and more.

The Prompt API provides an asynchronous ([Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based) mechanism for a website to prompt the browser's own internal AI model. Having an on-device model is useful and efficient because sensitive data can stay on the user's device, the model is available offline, and developers can avoid the cost and latency of API calls to external services. The API abstracts away model-specific details such as tokenization and templating, so developers don't need to handle those differences across different implementations.

All interaction with the language model happens through a [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) session.
You can use this session to specify context for the model, such as providing documents, background information, or conversation history, and to prompt it for responses to specific questions.

Before creating a session, you can call the static [LanguageModel.availability()](Web-API-LanguageModel-availability_static--6d20961a2c.md) method to determine whether the language model supports a given configuration on the current device. This allows pages to adapt gracefully if data for the desired configuration can't be provided or is not downloaded. For example, you could display a download prompt or fall back to a cloud-based AI service, rather than creating a session only to have it fail.

A session is created by calling the static [create()](Web-API-LanguageModel-create_static--bb7f346fde.md) method. Once you have a session, you can call [append()](Web-API-LanguageModel-append--ebd775d1b9.md) to preload content into the session without generating a response, and [prompt()](Web-API-LanguageModel-prompt--92deeef642.md) or [promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md) to send text or multimodal input and receive the response.

You can cancel pending operations such as `create()`, `prompt()`, and `append()` using an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).

After a `LanguageModel` instance has been created, you can release its assigned resources and stop any further activity by calling its [LanguageModel.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/destroy) method. You are encouraged to do this after you've finished with the object as it can consume a lot of resources.

To get started, check out [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md) for a walkthrough of the basics.

## Interfaces

- [CreateMonitor](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor) *[experimental]*
  - : Provides information on the progress of an AI model download, for example a language pack or some fine-tuning data.
- [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) *[experimental]*
  - : Represents a session with a browser-provided language model. Provides static methods for creating sessions and checking availability, and instance methods for prompting the model, managing context, cloning sessions, etc.

## HTTP headers

- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md); the [language-model](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-language-model--8ea82ab97b.md) directive *[experimental]*
  - : Controls access to the prompt functionality.
    Where a policy specifically disallows its use, the [LanguageModel.availability()](Web-API-LanguageModel-availability_static--6d20961a2c.md) static method will return `unavailable`, and any attempts to call other `LanguageModel` methods will fail with a `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md).

## Security considerations

The Prompt API is restricted to [secure contexts](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md) (HTTPS). In addition, creation of `LanguageModel` objects requires that the user has recently interacted with the page ([transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required).

Access to the API is also controlled via the [language-model](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-language-model--8ea82ab97b.md) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directive.

## Examples

For full examples, check out our guides, starting with [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md).

Also see the Chrome dev rel team's demos:

- [Prompt API playground](https://chrome.dev/web-ai-demos/prompt-api-playground/)
- [MediaRecorder audio transcription](https://chrome.dev/web-ai-demos/mediarecorder-audio-prompt/)
- [Canvas API image prompt](https://chrome.dev/web-ai-demos/canvas-image-prompt/)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API)

### Standards positions

Two browser vendors [oppose](../glossary/Glossary-Web_standards--6f70d766f2.md) this specification.
Known standards positions are as follows:

- Mozilla (Firefox): [Negative](https://github.com/mozilla/standards-positions/issues/1213)
- Apple (WebKit): [Negative](https://github.com/WebKit/standards-positions/issues/495)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API)

## See also

- [The Prompt API](https://developer.chrome.com/docs/ai/prompt-api) on developer.chrome.com (2026)
