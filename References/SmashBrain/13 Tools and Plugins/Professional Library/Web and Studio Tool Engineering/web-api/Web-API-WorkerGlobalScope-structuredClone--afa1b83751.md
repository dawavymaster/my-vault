---
title: 'MDN — WorkerGlobalScope: structuredClone() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/structuredClone
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ccf6ef06138e9d59475a0630c2119aeab6a51bcd2d0b2ec11a3661497d7ef46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — WorkerGlobalScope: structuredClone() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [Window: structuredClone() method](Web-API-Window-structuredClone--2aa816b89e.md) · [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/structuredClone) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/structuredclone/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/structuredclone/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.structuredClone`

## Reference text

*[worker availability: see upstream page]*

The **`structuredClone()`** method of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface creates a [deep copy](https://developer.mozilla.org/en-US/docs/Glossary/deep%20copy) of a given value using the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).

The method also allows [transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) in the original value to be _transferred_ rather than cloned to the new object.
Transferred objects are detached from the original object and attached to the new object; they are no longer accessible in the original object.

## Syntax

```js-nolint
structuredClone(value)
structuredClone(value, options)
```

### Parameters

- `value`
  - : The object to be cloned.
    This can be any [structured-cloneable type](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).
- `options` *[optional]*
  - : An object with the following properties:
    - `transfer`
      - : An array of [transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) that will be moved rather than cloned to the returned object.

### Return value

A [deep copy](https://developer.mozilla.org/en-US/docs/Glossary/deep%20copy) of the original `value`.

### Exceptions

- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if any part of the input value is not serializable.

## Description

See [Window.structuredClone()](Web-API-Window-structuredClone--2aa816b89e.md) for details of this function.

## Examples

See [Window.structuredClone()](Web-API-Window-structuredClone--2aa816b89e.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/structuredClone)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/structuredClone)

## See also

- [A polyfill of `structuredClone`](https://github.com/zloirock/core-js#structuredclone) is available in [`core-js`](https://github.com/zloirock/core-js)
- [Structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md)
