---
title: 'MDN — Summarizer: length property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/length
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 11271ec1506853e85b2644df8112b5749941acef5bbe46ee684900a08e5423c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
upstream_status:
- experimental
---

# MDN — Summarizer: length property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Summarizer](Web-API-Summarizer--e07a34e819.md) · [Using the Summarizer API](Web-API-Summarizer_API-Using--1e64f20dc9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/length) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer/length/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer/length/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Summarizer.length`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/length)*[secure context required]*

The **`length`** read-only property of the [Summarizer](Web-API-Summarizer--e07a34e819.md) interface returns the relative length of the generated summaries.

## Value

An enumerated value specifying the relative length of the generated summaries, the exact nature of which depends on the `Summarizer` [type](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/type) value.

Possible values are:

- `short`
  - : A "short" summary
    - For `type` `tldr` and `teaser`, the summary should fit into one sentence.
    - For `type` `key-points`, the summary should be no more than three bullet points.
    - For `type` `headline`, the summary should be no more than 12 words.
- `medium`
  - : A "medium" summary
    - For `type` `tldr` and `teaser`, the summary should fit into one short paragraph.
    - For `type` `key-points`, the summary should be no more than five bullet points.
    - For `type` `headline`, the summary should be no more than 17 words.
- `long`
  - : A "long" summary
    - For `type` `tldr` and `teaser`, the summary should fit into one paragraph.
    - For `type` `key-points`, the summary should be no more than seven bullet points.
    - For `type` `headline`, the summary should be no more than 22 words.

## Examples

```js
const summarizer = await Summarizer.create({
  length: "medium",
  // ...
});

// Logs "medium"
console.log(summarizer.length);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/length)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/length)

## See also

- [Using the Summarizer API](Web-API-Summarizer_API-Using--1e64f20dc9.md)
- [Web AI demos](https://chrome.dev/web-ai-demos/) on chrome.dev.
