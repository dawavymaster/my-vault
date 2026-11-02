---
title: MDN — EcdhKeyDeriveParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EcdhKeyDeriveParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31a8660a1c6254001628f40c4c805e995f52bff16f2575286689ef21a4ca40e1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — EcdhKeyDeriveParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [SubtleCrypto: deriveBits() method](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md) · [SubtleCrypto: deriveKey() method](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EcdhKeyDeriveParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ecdhkeyderiveparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ecdhkeyderiveparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#dfn-EcdhKeyDeriveParams`

## Reference text

The **`EcdhKeyDeriveParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) and [SubtleCrypto.deriveBits()](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md), when using the [ECDH](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) or [X25519](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) algorithms.

ECDH enables two people who each have a key pair consisting of a public and a private key to derive a shared secret. They exchange public keys and use the combination of their private key and the other entity's public key to derive a secret key that they — and no one else — share.

The parameters for ECDH `deriveKey()` therefore include the other entity's public key, which is combined with this entity's private key to derive the shared secret.

## Instance properties

- `name`
  - : A string.
    This should be set to `ECDH` or `X25519`, depending on the algorithm used.
- `public`
  - : A [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) object representing the public key of the other entity.

## Examples

See the examples for [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) and [SubtleCrypto.deriveBits()](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EcdhKeyDeriveParams)

## Browser compatibility

Browsers that support the "ECDH" or "X25519" algorithm for the [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) method will support this type.

## See also

- [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md).
- [SubtleCrypto.deriveBits()](Web-API-SubtleCrypto-deriveBits--bf14d01de6.md)
