---
title: 'MDN — Summarizer: inputQuota property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/inputQuota
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 799bfaa4c6a33d35ec957cefc4cdb1eda077fb36f450cc0445f69a07e525c43d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
upstream_status:
- experimental
---

# MDN — Summarizer: inputQuota property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Summarizer](Web-API-Summarizer--e07a34e819.md) · [Summarizer: create() static method](Web-API-Summarizer-create_static--d8c2f3baea.md) · [Summarizer: measureInputUsage() method](Web-API-Summarizer-measureInputUsage--7730174043.md) · [Summarizer: summarize() method](Web-API-Summarizer-summarize--7f8579b81b.md) · [Using the Summarizer API](Web-API-Summarizer_API-Using--1e64f20dc9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/inputQuota) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer/inputquota/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer/inputquota/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Summarizer.inputQuota`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/inputQuota)*[secure context required]*

The **`inputQuota`** read-only property of the [Summarizer](Web-API-Summarizer--e07a34e819.md) interface returns the input quota available to the browser for generating summaries.

## Value

A number specifying the available input quota. This number is implementation-dependent. For example, it might be [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) if there are no limits beyond the user's memory and the maximum length of JavaScript strings, or it might be a number of tokens in the case of AI models that use a token/credits scheme.

## Examples

### Checking if you have sufficient quota

In the below snippet, we create a new `Summarizer` instance using [create()](Web-API-Summarizer-create_static--d8c2f3baea.md), then return the total input quota via `inputQuota` and the input quota usage for a summarizing a particular text string via [measureInputUsage()](Web-API-Summarizer-measureInputUsage--7730174043.md).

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/inputQuota)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/inputQuota)

## See also

- [Using the Summarizer API](Web-API-Summarizer_API-Using--1e64f20dc9.md)
- [Web AI demos](https://chrome.dev/web-ai-demos/) on chrome.dev
