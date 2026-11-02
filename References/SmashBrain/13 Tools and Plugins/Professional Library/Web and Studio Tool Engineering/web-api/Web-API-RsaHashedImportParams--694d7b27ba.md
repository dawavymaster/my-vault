---
title: MDN — RsaHashedImportParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RsaHashedImportParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c87cbf4b83d8b0c903236973e6c6bb07ca2c6514faeb77bacc843638b3036e55
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 245
---

# MDN — RsaHashedImportParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto: digest() method](Web-API-SubtleCrypto-digest--2ef8abf045.md) · [SubtleCrypto: encrypt() method](Web-API-SubtleCrypto-encrypt--87ffef4070.md) · [SubtleCrypto: importKey() method](Web-API-SubtleCrypto-importKey--f8637082f2.md) · [SubtleCrypto: sign() method](Web-API-SubtleCrypto-sign--aaa2e216b2.md) · [SubtleCrypto: unwrapKey() method](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RsaHashedImportParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rsahashedimportparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rsahashedimportparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#dfn-RsaHashedImportParams`

## Reference text

The **`RsaHashedImportParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md) or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when importing any RSA-based key pair: that is, when the algorithm is identified as any of [RSASSA-PKCS1-v1_5](Web-API-SubtleCrypto-sign--aaa2e216b2.md), [RSA-PSS](Web-API-SubtleCrypto-sign--aaa2e216b2.md), or [RSA-OAEP](Web-API-SubtleCrypto-encrypt--87ffef4070.md).

## Instance properties

- `name`
  - : A string. This should be set to `RSASSA-PKCS1-v1_5`, `RSA-PSS`, or `RSA-OAEP`, depending on the algorithm you want to use.
- `hash`
  - : A string or an object containing a single property called `name` with a string value. It is an identifier for the [digest algorithm](Web-API-SubtleCrypto-digest--2ef8abf045.md) to use. This should be one of the following:
    - `SHA-256`: selects the [SHA-256](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-384`: selects the [SHA-384](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-512`: selects the [SHA-512](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.

    > [!WARNING]
    > `SHA-1` is also supported here but the [SHA-1](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm is considered vulnerable and should no longer be used.

## Examples

See the examples for [SubtleCrypto.importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RsaHashedImportParams)

## Browser compatibility

Browsers that support any RSA-based algorithm for the [SubtleCrypto.importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md) or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md) methods will support this type.

## See also

- [SubtleCrypto.importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md).
- [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md).
