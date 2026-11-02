---
title: MDN — RsaHashedKeyGenParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RsaHashedKeyGenParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2f24f0ec12f5eac0c64ff4bcf877aafca1ce3ce42404a93e566e93dbc2df79ac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 300
---

# MDN — RsaHashedKeyGenParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto: digest() method](Web-API-SubtleCrypto-digest--2ef8abf045.md) · [SubtleCrypto: encrypt() method](Web-API-SubtleCrypto-encrypt--87ffef4070.md) · [SubtleCrypto: generateKey() method](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) · [SubtleCrypto: sign() method](Web-API-SubtleCrypto-sign--aaa2e216b2.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) · [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RsaHashedKeyGenParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rsahashedkeygenparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rsahashedkeygenparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#dfn-RsaHashedKeyGenParams`

## Reference text

The **`RsaHashedKeyGenParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), when generating any RSA-based key pair: that is, when the algorithm is identified as any of [RSASSA-PKCS1-v1_5](Web-API-SubtleCrypto-sign--aaa2e216b2.md), [RSA-PSS](Web-API-SubtleCrypto-sign--aaa2e216b2.md), or [RSA-OAEP](Web-API-SubtleCrypto-encrypt--87ffef4070.md).

## Instance properties

- `name`
  - : A string. This should be set to `RSASSA-PKCS1-v1_5`, `RSA-PSS`, or `RSA-OAEP`, depending on the algorithm you want to use.
- `modulusLength`
  - : A `Number`. The length in bits of the RSA modulus. This should be at least 2048: see for example see [SP 800-131A Rev. 2](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final). Some organizations are now recommending that it should be 4096.
- `publicExponent`
  - : A [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md). The public exponent. Unless you have a good reason to use something else, specify 65537 here (`[0x01, 0x00, 0x01]`).
- `hash`
  - : A string or an object containing a single property called `name` with a string value. It is an identifier for the [digest algorithm](Web-API-SubtleCrypto-digest--2ef8abf045.md) to use. This should be one of the following:
    - `SHA-256`: selects the [SHA-256](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-384`: selects the [SHA-384](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-512`: selects the [SHA-512](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.

    > [!WARNING]
    > `SHA-1` is also supported here but the [SHA-1](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm is considered vulnerable and should no longer be used.

## Examples

See the examples for [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RsaHashedKeyGenParams)

## Browser compatibility

Browsers that support any RSA-based algorithm for the [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) method will support this type.

## See also

- [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md).
