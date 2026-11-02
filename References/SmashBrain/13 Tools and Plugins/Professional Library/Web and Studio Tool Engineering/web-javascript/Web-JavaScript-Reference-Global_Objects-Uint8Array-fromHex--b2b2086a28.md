---
title: MDN — Uint8Array.fromHex()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/fromHex
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ccc54adc378f18d77d1aca27b937c2adc4cbf3264231a43492232f4b3b2b701
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — Uint8Array.fromHex()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) · [parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/fromHex) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/uint8array/fromhex/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/uint8array/fromhex/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Uint8Array.fromHex`

## Reference text

The **`Uint8Array.fromHex()`** static method creates a new [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) object from a hexadecimal string.

This method parses the string into a byte array. To convert the string into a single number, use the [parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md) function with `radix` set to `16` instead.

## Syntax

```js-nolint
Uint8Array.fromHex(string)
```

### Parameters

- `string`
  - : A hexadecimal string encoding bytes to convert to a `Uint8Array`. The string must:
    - Have an even number of characters because two characters encode one byte.
    - Only contain characters in the hexadecimal alphabet, which includes 0–9 and A–F (case-insensitive).
    - Not contain whitespace (unlike [Uint8Array.prototype.setFromBase64()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/prototype/setFromBase64)).

### Return value

A new `Uint8Array` object containing the decoded bytes from the hexadecimal string.

### Exceptions

- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Thrown if the input string contains characters outside the hex alphabet, or its length is odd.
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the input string is not a string.

## Examples

### Decoding a hexadecimal string

This example decodes a hexadecimal string into a `Uint8Array`.

```js
const hexString = "cafed00d";
const bytes = Uint8Array.fromHex(hexString);
console.log(bytes); // Uint8Array [ 202, 254, 208, 13 ]
```

Uppercase characters are also supported:

```js
const hexString = "CAFEd00d";
const bytes = Uint8Array.fromHex(hexString);
console.log(bytes); // Uint8Array [ 202, 254, 208, 13 ]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/fromHex)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/fromHex)

## See also

- [Polyfill of `Uint8Array.fromHex` in `core-js`](https://github.com/zloirock/core-js#uint8array-to--from-base64-and-hex)
- [es-shims polyfill of `Uint8Array.fromHex`](https://www.npmjs.com/package/es-arraybuffer-base64)
- [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md)
- [Uint8Array.prototype.setFromHex()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/prototype/setFromHex)
- [Uint8Array.prototype.toHex()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/prototype/toHex)
- [parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md)
