---
title: 'MDN — Blob: Blob() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Blob/Blob
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2020fa268c59d39402262ce578e5044263e3a40d3fec2cf6b9dd84f0bee83098
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — Blob: Blob() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) · [Iteration protocols](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Blob/Blob) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blob/blob/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blob/blob/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.Blob.Blob`

## Reference text

*[worker availability: see upstream page]*

The **`Blob()`** constructor returns a
new [Blob](Web-API-Blob--ebae84163e.md) object. The content of the blob consists of the concatenation
of the values given in the parameter `blobParts`.

## Syntax

```js-nolint
new Blob(blobParts)
new Blob(blobParts, options)
```

### Parameters

- `blobParts` *[optional]*
  - : An [iterable](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
    object such as an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), having [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)s,
    [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)s, [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)s, [Blob](Web-API-Blob--ebae84163e.md)s, strings,
    or a mix of any of such elements, that will be put inside the [Blob](Web-API-Blob--ebae84163e.md).
    Strings should be well-formed Unicode, and lone surrogates are sanitized using the same algorithm as [String.prototype.toWellFormed()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/toWellFormed).
    The resulting string is encoded as UTF-8.

- `options` *[optional]*
  - : An object which may specify any of the following properties:
    - `type` *[optional]*
      - : The [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) of the data that will be stored into the blob. The
        default value is the empty string, (`""`).
    - `endings` *[optional]*
      - : How to interpret newline characters (`\n`) within the contents, if
        the data is text. The default value, `transparent`, copies newline
        characters into the blob without changing them. To convert newlines to the host
        system's native convention, specify the value `native`.

### Return value

A new [Blob](Web-API-Blob--ebae84163e.md) object containing the specified data.

## Examples

```js
const blobParts = ['<q id="a"><span id="b">hey!</span></q>']; // an array consisting of a single string
const blob = new Blob(blobParts, { type: "text/html" }); // the blob
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Blob/Blob)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Blob/Blob)
