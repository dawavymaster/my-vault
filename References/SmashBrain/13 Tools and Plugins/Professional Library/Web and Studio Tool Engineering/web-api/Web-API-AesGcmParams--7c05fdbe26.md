---
title: MDN — AesGcmParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AesGcmParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 539df497c4d72acb4a7f0f2963b2bda2d2b648052b506cf6657d5990b39166f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 424
---

# MDN — AesGcmParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto: decrypt() method](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md) · [SubtleCrypto: encrypt() method](Web-API-SubtleCrypto-encrypt--87ffef4070.md) · [SubtleCrypto: unwrapKey() method](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md) · [SubtleCrypto: wrapKey() method](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AesGcmParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/aesgcmparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/aesgcmparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#dfn-AesGcmParams`

## Reference text

The **`AesGcmParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md), [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md), or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when using the [AES-GCM](Web-API-SubtleCrypto-encrypt--87ffef4070.md) algorithm.

For details of how to supply appropriate values for this parameter, see the specification for AES-GCM: [NIST SP800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), in particular section 5.2.1.1 on Input Data.

## Instance properties

- `name`
  - : A string. This should be set to `AES-GCM`.
- `iv`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) with the initialization vector. This must be unique for every encryption operation carried out with a given key. Put another way: never reuse an IV with the same key. The AES-GCM specification recommends that the IV should be 96 bits long, and typically contains bits from a random number generator. [Section 8.2 of the specification](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf#%5B%7B%22num%22%3A65%2C%22gen%22%3A0%7D%2C%7B%22name%22%3A%22XYZ%22%7D%2C0%2C792%2Cnull%5D) outlines methods for constructing IVs. Note that the IV does not have to be secret, just unique: so it is OK, for example, to transmit it in the clear alongside the encrypted message.
- `additionalData` *[optional]*
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md). This contains additional data that will not be encrypted but will be authenticated along with the encrypted data. If `additionalData` is given here then the same data must be given in the corresponding call to [`decrypt()`](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md): if the data given to the `decrypt()` call does not match the original data, the decryption will throw an exception. This gives you a way to authenticate associated data without having to encrypt it.

    The bit length of `additionalData` must be smaller than `2^64 - 1`.

    The `additionalData` property is optional and may be omitted without compromising the security of the encryption operation.

- `tagLength` *[optional]*
  - : A `Number`. This determines the size in bits of the authentication tag generated in the encryption operation and used for authentication in the corresponding decryption.

    The [Web Crypto API specification](https://w3c.github.io/webcrypto/#aes-gcm-operations-encrypt) requires this to have one of the following values: 32, 64, 96, 104, 112, 120, or 128. On the other hand, the AES-GCM specification recommends that it should be 96, 104, 112, 120, or 128, although 32 or 64 bits may be acceptable in some applications. For additional guidance, see [Appendix C](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf#%5B%7B%22num%22%3A92%2C%22gen%22%3A0%7D%2C%7B%22name%22%3A%22XYZ%22%7D%2C0%2C792%2Cnull%5D) of the NIST Publication on "Recommendation for Block Cipher Modes of Operation".

    `tagLength` is optional and defaults to 128 if it is not specified.

## Examples

See the examples for [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md) and [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AesGcmParams)

## Browser compatibility

Browsers that support the "AES-GCM" algorithm for the [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md), [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md), or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md) methods will support this type.

## See also

- [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md).
- [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md).
- [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md).
- [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md).
