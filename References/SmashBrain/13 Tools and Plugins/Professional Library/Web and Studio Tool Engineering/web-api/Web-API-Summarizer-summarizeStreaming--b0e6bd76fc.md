---
title: 'MDN — Summarizer: summarizeStreaming() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/summarizeStreaming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e726be6513e4eece37048e09bd08a6042b1863757e726ce94117da90ee1cd8c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
upstream_status:
- experimental
---

# MDN — Summarizer: summarizeStreaming() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [Summarizer](Web-API-Summarizer--e07a34e819.md) · [Summarizer: create() static method](Web-API-Summarizer-create_static--d8c2f3baea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/summarizeStreaming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer/summarizestreaming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer/summarizestreaming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Summarizer.summarizeStreaming`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/summarizeStreaming)*[secure context required]*

The **`summarizeStreaming()`** method of the [Summarizer](Web-API-Summarizer--e07a34e819.md) interface generates a new summary as a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md).

## Syntax

```js-nolint
summarizeStreaming(input)
summarizeStreaming(input, options)
```

### Parameters

- `input`
  - : A string representing the text to be summarized.
- `options` *[optional]*
  - : An object specifying configuration options for the `summarizeStreaming()` operation. Possible values include:
    - `context`
      - : A string describing the context the input text is being used in, which helps the `Summarizer` generate a more suitable summary.
    - `signal`
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) object instance, which allows the `summarizeStreaming()` operation to be aborted via the associated [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).

### Return value

A [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) containing the generated summary.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `Summarizer` was previously destroyed (had [Summarizer.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/destroy) called on it, or was aborted via its abort [`signal`](Web-API-Summarizer-create_static--d8c2f3baea.md) after creation).
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the current [Document](Web-API-Document--50ea3a2869.md) is not active.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if usage of the Summarizer API is blocked by a [summarizer](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/summarizer) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).
- `NotReadableError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the output summary was filtered by the user agent, for example because it was detected to be harmful, inaccurate, or nonsensical.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `context` is not in language the `Summarizer` supports.
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Thrown if the summarize operation exceeds the available [inputQuota](Web-API-Summarizer-inputQuota--4f48660726.md).
- `UnknownError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `summarizeStreaming()` call failed for any other reason, or a reason the user agent did not wish to disclose.

## Examples

### Basic `summarizeStreaming()` usage

```js
const summarizer = await Summarizer.create({
  sharedContext:
    "A general summary to help a user decide if the text is worth reading",
  type: "tldr",
  length: "short",
});

const stream = summarizer.summarizeStreaming(myTextString);
let summary = "";

for await (const chunk of stream) {
  summary += chunk;
}

console.log("Stream complete");
summaryOutput.textContent = summary;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/summarizeStreaming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/summarizeStreaming)

## See also

- [Using the Summarizer API](Web-API-Summarizer_API-Using--1e64f20dc9.md)
- [Web AI demos](https://chrome.dev/web-ai-demos/) on chrome.dev
