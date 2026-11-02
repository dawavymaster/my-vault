---
title: MDN — Uint8Array.prototype.toBase64()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/toBase64
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87caf4e87f8ac56f0bec23deb5f2583a3967f294d6c5947480539e6a6d04d64f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 261
---

# MDN — Uint8Array.prototype.toBase64()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [URLSearchParams](../web-api/Web-API-URLSearchParams--796a7aa970.md) · [Window: btoa() method](../web-api/Web-API-Window-btoa--6b5eb661d6.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) · [Uint8Array.fromBase64()](Web-JavaScript-Reference-Global_Objects-Uint8Array-fromBase64--357aead6b4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/toBase64) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/uint8array/tobase64/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/uint8array/tobase64/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Uint8Array.toBase64`

## Reference text

The **`toBase64()`** method of [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) instances returns a [base64](../glossary/Glossary-Base64--04edb03913.md)-encoded string based on the data in this `Uint8Array` object.

This method should be preferred over [Window.btoa()](../web-api/Web-API-Window-btoa--6b5eb661d6.md), especially if you already have a `Uint8Array` holding the object, because you don't need to convert it to a string first.

## Syntax

```js-nolint
toBase64()
toBase64(options)
```

### Parameters

- `options` *[optional]*
  - : An object customizing the base64 string format. It can contain the following properties:
    - `alphabet` *[optional]*
      - : A string specifying the base64 alphabet to use. It can be one of the following:
        - `"base64"` (default)
          - : Encode input with the standard base64 alphabet, which uses `+` and `/`.
        - `"base64url"`
          - : Encode input with the URL-safe base64 alphabet, which uses `-` and `_`.
    - `omitPadding` *[optional]*
      - : A boolean specifying whether to omit padding characters (`=`) at the end of the base64 string. The default is `false`.

### Return value

A base64-encoded string representing the data in the `Uint8Array`.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown in one of the following cases:
    - The `options` object is not an object or `undefined`.
    - The `options.alphabet` is not of the expected values or `undefined`.

## Examples

### Encoding binary data

This example uses the default `alphabet` and `omitPadding` options to encode data from a `Uint8Array` into a base64 string.

```js
const uint8Array = new Uint8Array([29, 233, 101, 161]);
console.log(uint8Array.toBase64()); // "HelloQ=="
```

### Encoding data without padding

```js
const uint8Array = new Uint8Array([29, 233, 101, 161]);
console.log(uint8Array.toBase64({ omitPadding: true })); // "HelloQ"
```

### Encoding data with URL-safe alphabet

This example populates a [URLSearchParams](../web-api/Web-API-URLSearchParams--796a7aa970.md) object with a base64-encoded string using the URL-safe alphabet.

```js
const uint8Array = new Uint8Array([46, 139, 222, 255, 42, 46]);
const base64 = uint8Array.toBase64({ alphabet: "base64url" });
const params = new URLSearchParams();
params.set("data", base64);
console.log(params.toString()); // "data=Love_you"
```

### Stream encoding

This example is adapted from the [original proposal](https://github.com/tc39/proposal-arraybuffer-base64/blob/main/stream.mjs), showcasing how to implement streaming in userland. It mimics the [TextEncoder](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder) API with the `stream` option.

```js
class Base64Encoder {
  #extra;
  #extraLength;
  constructor() {
    this.#extra = new Uint8Array(3);
    this.#extraLength = 0;
  }

  // Partly derived from https://github.com/lucacasonato/base64_streams/blob/main/src/iterator/encoder.ts
  encode(chunk = Uint8Array.of(), options = {}) {
    const stream = options.stream ?? false;

    if (this.#extraLength > 0) {
      const bytesNeeded = 3 - this.#extraLength;
      const bytesAvailable = Math.min(bytesNeeded, chunk.length);
      this.#extra.set(chunk.subarray(0, bytesAvailable), this.#extraLength);
      chunk = chunk.subarray(bytesAvailable);
      this.#extraLength += bytesAvailable;
    }

    if (!stream) {
      // assert: this.#extraLength.length === 0 || this.#extraLength === 3 || chunk.length === 0
      const prefix = this.#extra.subarray(0, this.#extraLength).toBase64();
      this.#extraLength = 0;
      return prefix + chunk.toBase64();
    }

    let extraReturn = "";

    if (this.#extraLength === 3) {
      extraReturn = this.#extra.toBase64();
      this.#extraLength = 0;
    }

    const remainder = chunk.length % 3;
    if (remainder > 0) {
      this.#extra.set(chunk.subarray(chunk.length - remainder));
      this.#extraLength = remainder;
      chunk = chunk.subarray(0, chunk.length - remainder);
    }

    return extraReturn + chunk.toBase64();
  }
}

const encoder = new Base64Encoder();

console.log(
  encoder.encode(Uint8Array.of(72, 101, 108, 108, 111), { stream: true }),
);
// "SGVs"
console.log(
  encoder.encode(Uint8Array.of(32, 87, 111, 114, 108, 100), { stream: true }),
);
// "bG8gV29y"
console.log(encoder.encode());
// "bGQ="
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/toBase64)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/toBase64)

## See also

- [Polyfill of `Uint8Array.prototype.toBase64` in `core-js`](https://github.com/zloirock/core-js#uint8array-to--from-base64-and-hex)
- [es-shims polyfill of `Uint8Array.prototype.toBase64`](https://www.npmjs.com/package/es-arraybuffer-base64)
- [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md)
- [Uint8Array.fromBase64()](Web-JavaScript-Reference-Global_Objects-Uint8Array-fromBase64--357aead6b4.md)
- [Uint8Array.prototype.setFromBase64()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/prototype/setFromBase64)
- [Window.btoa()](../web-api/Web-API-Window-btoa--6b5eb661d6.md)
