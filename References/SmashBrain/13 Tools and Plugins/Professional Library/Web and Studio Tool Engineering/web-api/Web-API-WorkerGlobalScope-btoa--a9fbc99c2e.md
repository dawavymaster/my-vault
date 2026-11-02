---
title: 'MDN — WorkerGlobalScope: btoa() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/btoa
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb3ecb98a34504f2de9775cd793fdb022ac8ce36295f719cb441d6827325343b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — WorkerGlobalScope: btoa() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Window: btoa() method](Web-API-Window-btoa--6b5eb661d6.md) · [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) · [data: URLs](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/btoa) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/btoa/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/btoa/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.btoa`

## Reference text

*[worker availability: see upstream page]*

The **`btoa()`** method of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface creates a [Base64](../glossary/Glossary-Base64--04edb03913.md)-encoded [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) string from a _binary string_ (i.e., a string in which each character in the string is treated as a byte of binary data).

You can use this method to encode data which may otherwise cause communication problems, transmit it, then use the [WorkerGlobalScope.atob()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/atob) method to decode the data again.
For example, you can encode control characters such as ASCII values 0 through 31.

## Syntax

```js-nolint
btoa(stringToEncode)
```

### Parameters

- `stringToEncode`
  - : The _binary string_ to encode.

### Return value

An ASCII string containing the Base64 representation of `stringToEncode`.

### Exceptions

- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The string contained a character that did not fit in a single byte. See "Unicode strings" below for more detail.

## Examples

```js
const encodedData = self.btoa("Hello, world"); // encode a string
const decodedData = self.atob(encodedData); // decode the string
```

## Unicode strings

Base64, by design, expects binary data as its input.
In terms of JavaScript strings, this means strings in which the code point of each character occupies only one byte.
So if you pass a string into `btoa()` containing characters that occupy more than one byte, you will get an error, because this is not considered binary data.

For more information and workarounds see [`Window.btoa()`](Web-API-Window-btoa--6b5eb661d6.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/btoa)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/btoa)

## See also

- [A polyfill of `btoa`](https://github.com/zloirock/core-js#base64-utility-methods) is available in [`core-js`](https://github.com/zloirock/core-js)
- [`data` URLs](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md)
- [WorkerGlobalScope.atob()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/atob)
- [Window.btoa()](Web-API-Window-btoa--6b5eb661d6.md): the same method, but in window scopes.
- [Uint8Array.prototype.toBase64()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/prototype/toBase64)
- [Base64](../glossary/Glossary-Base64--04edb03913.md)
