---
title: 'MDN — SubtleCrypto: digest() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 11746967ff69afc05d2e5ad5183e8cd049b1011d74769665466e021d53eb70d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 526
---

# MDN — SubtleCrypto: digest() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) · [SubtleCrypto: sign() method](Web-API-SubtleCrypto-sign--aaa2e216b2.md) · [Non-cryptographic uses of SubtleCrypto](Web-API-Web_Crypto_API-Non-cryptographic_uses_of_subtle_crypto--a6c88aafbf.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/digest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/digest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SubtleCrypto.digest`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`digest()`** method of the [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) interface generates a _digest_ of the given data, using the specified [hash function](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function).
A digest is a short fixed-length value derived from some variable-length input.
Cryptographic digests should exhibit collision-resistance, meaning that it's hard to come up with two different inputs that have the same digest value.

It takes as its arguments an identifier for the digest algorithm to use and the data to digest.
It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will be fulfilled with the digest.

Note that this API does not support streaming input: you must read the entire input into memory before passing it into the digest function.

## Syntax

```js-nolint
digest(algorithm, data)
```

### Parameters

- `algorithm`
  - : This may be a string or an object with a single property `name` that is a string. The string names the hash function to use. Supported values are:
    - `"SHA-1"` (but don't use this in cryptographic applications)
    - `"SHA-256"`
    - `"SHA-384"`
    - `"SHA-512"`.
- `data`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) object containing the data to be digested.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the digest.

## Supported algorithms

Digest algorithms, also known as [hash functions](https://developer.mozilla.org/en-US/docs/Glossary/Hash%20function), transform an arbitrarily large block of data into a fixed-size output, usually much shorter than the input.
They have a variety of applications in cryptography.

<table class="standard-table">
  <tbody>
    <tr>
      <th scope="col">Algorithm</th>
      <th scope="col">Output length (bits)</th>
      <th scope="col">Block size (bits)</th>
      <th scope="col">Specification</th>
    </tr>
    <tr>
      <th scope="row">SHA-1</th>
      <td>160</td>
      <td>512</td>
      <td>
        <a href="https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf"
          >FIPS 180-4</a
        >, section 6.1
      </td>
    </tr>
    <tr>
      <th scope="row">SHA-256</th>
      <td>256</td>
      <td>512</td>
      <td>
        <a href="https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf"
          >FIPS 180-4</a
        >, section 6.2
      </td>
    </tr>
    <tr>
      <th scope="row">SHA-384</th>
      <td>384</td>
      <td>1024</td>
      <td>
        <a href="https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf"
          >FIPS 180-4</a
        >, section 6.5
      </td>
    </tr>
    <tr>
      <th scope="row">SHA-512</th>
      <td>512</td>
      <td>1024</td>
      <td>
        <a href="https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf"
          >FIPS 180-4</a
        >, section 6.4
      </td>
    </tr>
  </tbody>
</table>

> [!WARNING]
> SHA-1 is now considered vulnerable and should not be used for cryptographic applications.

> [!NOTE]
> If you are looking here for how to create a keyed-hash message authentication code ([HMAC](https://developer.mozilla.org/en-US/docs/Glossary/HMAC)), you need to use the [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) instead.

## Examples

For more examples of using the `digest()` API, see [Non-cryptographic uses of SubtleCrypto](Web-API-Web_Crypto_API-Non-cryptographic_uses_of_subtle_crypto--a6c88aafbf.md).

### Basic example

This example encodes a message, then calculates its SHA-256 digest and logs the digest
length:

```js
const text =
  "An obscure body in the S-K System, your majesty. The inhabitants refer to it as the planet Earth.";

async function digestMessage(message) {
  const encoder = new TextEncoder();
  const data = encoder.encode(message);
  const hash = await window.crypto.subtle.digest("SHA-256", data);
  return hash;
}

digestMessage(text).then((digestBuffer) =>
  console.log(digestBuffer.byteLength),
);
```

### Converting a digest to a hex string

The digest is returned as an `ArrayBuffer`, but for comparison and display digests are often represented as hex strings.
This example calculates a digest, then converts the `ArrayBuffer` to a hex string:

```js
const text =
  "An obscure body in the S-K System, your majesty. The inhabitants refer to it as the planet Earth.";

async function digestMessage(message) {
  const msgUint8 = new TextEncoder().encode(message); // encode as (utf-8) Uint8Array
  const hashBuffer = await window.crypto.subtle.digest("SHA-256", msgUint8); // hash the message
  const hashHex = new Uint8Array(hashBuffer).toHex(); // Convert ArrayBuffer to hex string.
  return hashHex;
}

digestMessage(text).then((digestHex) => console.log(digestHex));
```

The above example uses [Uint8Array.toHex()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/toHex), which became available in 2025.
To support older browsers, the following alternative can be used instead:

```js
const text =
  "An obscure body in the S-K System, your majesty. The inhabitants refer to it as the planet Earth.";

async function digestMessage(message) {
  const msgUint8 = new TextEncoder().encode(message); // encode as (utf-8) Uint8Array
  const hashBuffer = await window.crypto.subtle.digest("SHA-256", msgUint8); // hash the message
  if (Uint8Array.prototype.toHex) {
    // Use toHex if supported.
    return new Uint8Array(hashBuffer).toHex(); // Convert ArrayBuffer to hex string.
  }
  // If toHex() is not supported, fall back to an alternative implementation.
  const hashArray = Array.from(new Uint8Array(hashBuffer)); // convert buffer to byte array
  const hashHex = hashArray
    .map((b) => b.toString(16).padStart(2, "0"))
    .join(""); // convert bytes to hex string
  return hashHex;
}

digestMessage(text).then((digestHex) => console.log(digestHex));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest)

## See also

- [Non-cryptographic uses of SubtleCrypto](Web-API-Web_Crypto_API-Non-cryptographic_uses_of_subtle_crypto--a6c88aafbf.md)
- [Chromium secure origins specification](https://www.chromium.org/Home/chromium-security/prefer-secure-origins-for-powerful-new-features/)
- [FIPS 180-4](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf) specifies the SHA family of digest algorithms.
- [Uint8Array.toHex()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/toHex)
