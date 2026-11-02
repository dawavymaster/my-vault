---
title: 'MDN — Summarizer: measureInputUsage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/measureInputUsage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6e282458a7a8fc1ae428dc2644a0a5786608912402eb9a956f4fd7d93d348804
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
upstream_status:
- experimental
---

# MDN — Summarizer: measureInputUsage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Summarizer](Web-API-Summarizer--e07a34e819.md) · [Summarizer: create() static method](Web-API-Summarizer-create_static--d8c2f3baea.md) · [Summarizer: inputQuota property](Web-API-Summarizer-inputQuota--4f48660726.md) · [Summarizer: summarize() method](Web-API-Summarizer-summarize--7f8579b81b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/measureInputUsage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer/measureinputusage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer/measureinputusage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Summarizer.measureInputUsage`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/measureInputUsage)*[secure context required]*

The **`measureInputUsage()`** method of the [Summarizer](Web-API-Summarizer--e07a34e819.md) interface reports how much [inputQuota](Web-API-Summarizer-inputQuota--4f48660726.md) would be used by a summarize operation for a given text input.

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
    - `context`
      - : A string describing the context the input text would be used in, to help generate a more suitable summary.
    - `signal`
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) object instance, which allows the `measureInputUsage()` operation to be aborted via the associated [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a number specifying the [inputQuota](Web-API-Summarizer-inputQuota--4f48660726.md) usage of the given input text.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if usage of the Summarizer API is blocked by a [summarizer](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/summarizer) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).
- `NotReadableError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the output summary was filtered by the user agent, for example because it was detected to be harmful, inaccurate, or nonsensical.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `context` is not in language the `Summarizer` supports.
- `UnknownError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `measureInputUsage()` call failed for any other reason, or a reason the user agent did not wish to disclose.

## Examples

### Checking if you have sufficient quota

In the below snippet, we create a new `Summarizer` instance using [create()](Web-API-Summarizer-create_static--d8c2f3baea.md), then return the total input quota via [inputQuota](Web-API-Summarizer-inputQuota--4f48660726.md) and the input quota usage for a summarizing a particular text string via `measureInputUsage()`.

We then test to see if the individual input usage for that string is great than the total available quota. If so, we throw an appropriate error; it not, we commence summarizing the string using [summarize()](Web-API-Summarizer-summarize--7f8579b81b.md).

```js
const summarizer = await Summarizer.create({
  sharedContext:
    "A general summary to help a user decide if the text is worth reading",
  type: "tldr",
  length: "short",
});

const totalInputQuota = summarizer.inputQuota;
const inputUsage = await summarizer.measureInputUsage(myTextString);

if (inputUsage > totalInputQuota) {
  throw new Error("Boo, insufficient quota to generate a summary.");
} else {
  console.log("Yay, quota available to generate a summary.");
  const summary = await summarizer.summarize(myTextString);
  // ...
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/measureInputUsage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/measureInputUsage)

## See also

- [Using the Summarizer API](Web-API-Summarizer_API-Using--1e64f20dc9.md)
- [Web AI demos](https://chrome.dev/web-ai-demos/) on chrome.dev
