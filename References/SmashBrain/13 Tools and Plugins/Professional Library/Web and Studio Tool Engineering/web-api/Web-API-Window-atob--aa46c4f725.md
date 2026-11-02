---
title: 'MDN — Window: atob() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/atob
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3d0a9c3be033ad5605ff1ff8236d689dccacdcbe173f09ec1a117a5ca0a9b27f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — Window: atob() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Window](Web-API-Window--0813be973f.md) · [Window: btoa() method](Web-API-Window-btoa--6b5eb661d6.md) · [Uint8Array.fromBase64()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array-fromBase64--357aead6b4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/atob) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/atob/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/atob/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.atob`

## Reference text

The **`atob()`** method of the [Window](Web-API-Window--0813be973f.md) interface decodes a
string of data which has been encoded using [Base64](../glossary/Glossary-Base64--04edb03913.md) encoding. You can use
the [Window.btoa()](Web-API-Window-btoa--6b5eb661d6.md) method to encode and transmit
data which may otherwise cause communication problems, then transmit it and use the
`atob()` method to decode the data again. For example, you can encode,
transmit, and decode control characters such as [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) values 0 through 31.

Also consider using the [Uint8Array.fromBase64()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array-fromBase64--357aead6b4.md) method, which creates a `Uint8Array` object from a base64-encoded string. It results in a byte array, which is easier to work with than a string containing raw bytes.

## Syntax

```js-nolint
atob(encodedData)
```

### Parameters

- `encodedData`
  - : A base64-encoded string, using the alphabet produced by [Window.btoa()](Web-API-Window-btoa--6b5eb661d6.md).

### Return value

A binary string containing raw bytes decoded from `encodedData`. Strings in JavaScript are encoded as [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md), so this means each character must have a code point less than 256, representing one byte of data.

### Exceptions

- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `encodedData` is not valid base64.

## Examples

```js
const encodedData = window.btoa("Hello, world"); // encode a string
const decodedData = window.atob(encodedData); // decode the string
```

For more examples, see the [Window.btoa()](Web-API-Window-btoa--6b5eb661d6.md) method.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/atob)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/atob)

## See also

- [A polyfill of `atob`](https://github.com/zloirock/core-js#base64-utility-methods) is available in [`core-js`](https://github.com/zloirock/core-js)
- [`data` URLs](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md)
- [WorkerGlobalScope.atob()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/atob): the same method, but in worker scopes.
- [Window.btoa()](Web-API-Window-btoa--6b5eb661d6.md)
- [Uint8Array.fromBase64()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array-fromBase64--357aead6b4.md)
