---
title: 'MDN — SubtleCrypto: decrypt() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/decrypt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d427fa41e01b0f18e642c284bd6a834a02c0a584878fea4290109b8a43185f12
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 389
---

# MDN — SubtleCrypto: decrypt() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AesCtrParams](Web-API-AesCtrParams--dffad65f4d.md) · [AesGcmParams](Web-API-AesGcmParams--7c05fdbe26.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [CryptoKeyPair](Web-API-CryptoKeyPair--49e58f12f6.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/decrypt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/decrypt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subtlecrypto/decrypt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SubtleCrypto.decrypt`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`decrypt()`** method of the [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) interface decrypts some encrypted data.
It takes as arguments a [key](https://developer.mozilla.org/en-US/docs/Glossary/key) to decrypt with, some optional extra parameters, and the data to decrypt (also known as "ciphertext").
It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which will be fulfilled with the decrypted data (also known as "plaintext").

## Syntax

```js-nolint
decrypt(algorithm, key, data)
```

### Parameters

- `algorithm`
  - : An object specifying the [algorithm](#supported_algorithms) to be used, and any extra parameters as required.
    The values given for the extra parameters must match those passed into the corresponding [encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md) call.
    - To use [RSA-OAEP](#rsa-oaep), pass an [RsaOaepParams](https://developer.mozilla.org/en-US/docs/Web/API/RsaOaepParams) object.
    - To use [AES-CTR](#aes-ctr), pass an [AesCtrParams](Web-API-AesCtrParams--dffad65f4d.md) object.
    - To use [AES-CBC](#aes-cbc), pass an [AesCbcParams](https://developer.mozilla.org/en-US/docs/Web/API/AesCbcParams) object.
    - To use [AES-GCM](#aes-gcm), pass an [AesGcmParams](Web-API-AesGcmParams--7c05fdbe26.md) object.

- `key`
  - : A [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) containing the key to be used for decryption.
    If using RSA-OAEP, this is the `privateKey` property of the [CryptoKeyPair](Web-API-CryptoKeyPair--49e58f12f6.md) object.
- `data`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing the data to be decrypted (also known as [ciphertext](https://developer.mozilla.org/en-US/docs/Glossary/ciphertext)).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the plaintext.

### Exceptions

The promise is rejected when the following exceptions are encountered:

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when the requested operation is not valid for the provided key (e.g., invalid encryption algorithm, or invalid key for the specified encryption algorithm).
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised when the operation failed for an operation-specific reason (e.g., algorithm parameters of invalid sizes, or there was an error decrypting the ciphertext).

## Supported algorithms

The `decrypt()` method supports the same algorithms as the [`encrypt()`](Web-API-SubtleCrypto-encrypt--87ffef4070.md) method.

## Examples

> [!NOTE]
> You can [try the working examples](https://mdn.github.io/dom-examples/web-crypto/encrypt-decrypt/index.html) on GitHub.

### RSA-OAEP

This code decrypts `ciphertext` using RSA-OAEP. [See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/rsa-oaep.js)

```js
function decryptMessage(privateKey, ciphertext) {
  return window.crypto.subtle.decrypt(
    { name: "RSA-OAEP" },
    privateKey,
    ciphertext,
  );
}
```

### AES-CTR

This code decrypts `ciphertext` using AES in CTR mode.
Note that `counter` must match the value that was used for encryption. [See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-ctr.js)

```js
function decryptMessage(key, ciphertext) {
  return window.crypto.subtle.decrypt(
    { name: "AES-CTR", counter, length: 64 },
    key,
    ciphertext,
  );
}
```

### AES-CBC

This code decrypts `ciphertext` using AES in CBC mode. Note that
`iv` must match the value that was used for encryption. [See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-cbc.js)

```js
function decryptMessage(key, ciphertext) {
  // The iv value is the same as that used for encryption
  return window.crypto.subtle.decrypt({ name: "AES-CBC", iv }, key, ciphertext);
}
```

### AES-GCM

This code decrypts `ciphertext` using AES in GCM mode. Note that
`iv` must match the value that was used for encryption. [See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-gcm.js)

```js
function decryptMessage(key, ciphertext) {
  // The iv value is the same as that used for encryption
  return window.crypto.subtle.decrypt({ name: "AES-GCM", iv }, key, ciphertext);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/decrypt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/decrypt)

## See also

- [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md).
- [RFC 3447](https://datatracker.ietf.org/doc/html/rfc3447) specifies RSAOAEP.
- [NIST SP800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final) specifies CTR mode.
- [NIST SP800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final) specifies CBC mode.
- [NIST SP800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) specifies GCM mode.
- [FIPS 198-1](https://csrc.nist.gov/files/pubs/fips/198-1/final/docs/fips-198-1_final.pdf) specifies HMAC.
