---
title: MDN — AesKeyGenParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AesKeyGenParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7a9f1efcf9922d21e328aa68f899f7d34215a08edc25c409980a3198923dd74
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
---

# MDN — AesKeyGenParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto: encrypt() method](Web-API-SubtleCrypto-encrypt--87ffef4070.md) · [SubtleCrypto: generateKey() method](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) · [SubtleCrypto: wrapKey() method](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AesKeyGenParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/aeskeygenparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/aeskeygenparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#dfn-AesKeyGenParams`

## Reference text

The **`AesKeyGenParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), when generating an AES key: that is, when the algorithm is identified as any of [AES-CBC](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [AES-CTR](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [AES-GCM](Web-API-SubtleCrypto-encrypt--87ffef4070.md), or [AES-KW](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md).

## Instance properties

- `name`
  - : A string. This should be set to `AES-CBC`, `AES-CTR`, `AES-GCM`, or `AES-KW`, depending on the algorithm you want to use.
- `length`
  - : A `Number` — the length in bits of the key to generate. This must be one of: 128, 192, or 256.

## Examples

See the examples for [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AesKeyGenParams)

## Browser compatibility

Browsers that support any of the AES-based algorithms for the [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) method will support this type.

## See also

- [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md).
