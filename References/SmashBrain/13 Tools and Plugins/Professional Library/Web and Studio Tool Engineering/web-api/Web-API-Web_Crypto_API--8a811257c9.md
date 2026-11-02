---
title: MDN — Web Crypto API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c92ed79016fddc6d7222071e258a2184113a943878322e6046d6ad03855feae8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 909
---

# MDN — Web Crypto API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AesCtrParams](Web-API-AesCtrParams--dffad65f4d.md) · [AesGcmParams](Web-API-AesGcmParams--7c05fdbe26.md) · [AesKeyGenParams](Web-API-AesKeyGenParams--a1332ba8ef.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [CryptoKeyPair](Web-API-CryptoKeyPair--49e58f12f6.md) · [EcdhKeyDeriveParams](Web-API-EcdhKeyDeriveParams--e62c61237d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_crypto_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_crypto_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Crypto`

## Reference text

[MDN DefaultAPISidebar — Web Crypto API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API)*[secure context required]**[worker availability: see upstream page]*

The **Web Crypto API** is an interface allowing a script to use cryptographic primitives in order to build systems using cryptography.

Some browsers implemented an interface called [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto) without having it well defined or being cryptographically sound.
In order to avoid confusion, methods and properties of this interface have been removed from browsers implementing the Web Crypto API, and all Web Crypto API methods are available on a new interface: [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md).
The [Crypto.subtle](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/subtle) property gives access to an object implementing it.

> [!WARNING]
> The Web Crypto API provides a number of low-level cryptographic primitives. It's very easy to misuse them, and the pitfalls involved can be very subtle.
>
> Even assuming you use the basic cryptographic functions correctly, secure key management and overall security system design are extremely hard to get right, and are generally the domain of specialist security experts.
>
> Errors in security system design and implementation can make the security of the system completely ineffective.
>
> Please learn and experiment, but don't guarantee or imply the security of your work before an individual knowledgeable in this subject matter thoroughly reviews it. The [Crypto 101 Course](https://www.crypto101.io/) can be a great place to start learning about the design and implementation of secure systems.

## Interfaces

- [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto)
  - : Provides basic cryptography features, such as a cryptographically strong random number generator, and access to cryptographic primitives via a [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) object.
    An object of this type can be accessed in the global scope using [Window.crypto](https://developer.mozilla.org/en-US/docs/Web/API/Window/crypto) or [WorkerGlobalScope.crypto](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/crypto).
- [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md)
  - : Represents an object that provides low-level cryptographic functions for key generation, encryption, decryption, key wrapping and unwrapping, and so on.
- [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md)
  - : Represents a cryptographic [key](https://developer.mozilla.org/en-US/docs/Glossary/key) obtained from one of the [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) methods [generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), [deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), [importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md), or [unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md).

### Dictionaries

- [AesCbcParams](https://developer.mozilla.org/en-US/docs/Web/API/AesCbcParams)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md), [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md), or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when using the [AES-CBC](Web-API-SubtleCrypto-encrypt--87ffef4070.md) algorithm.
- [AesCtrParams](Web-API-AesCtrParams--dffad65f4d.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md), [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md), or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when using the [AES-CTR](Web-API-SubtleCrypto-encrypt--87ffef4070.md) algorithm.
- [AesGcmParams](Web-API-AesGcmParams--7c05fdbe26.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md), [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md), or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when using the [AES-GCM](Web-API-SubtleCrypto-encrypt--87ffef4070.md) algorithm.
- [AesKeyGenParams](Web-API-AesKeyGenParams--a1332ba8ef.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), when generating an AES key: that is, when the algorithm is identified as any of [AES-CBC](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [AES-CTR](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [AES-GCM](Web-API-SubtleCrypto-encrypt--87ffef4070.md), or [AES-KW](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md).
- [CryptoKeyPair](Web-API-CryptoKeyPair--49e58f12f6.md)
  - : Represents a public and private key pair used for an asymmetric cryptography algorithm.
- [EcKeyGenParams](https://developer.mozilla.org/en-US/docs/Web/API/EcKeyGenParams)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), when generating any elliptic-curve-based key pair: that is, when the algorithm is identified as either of [ECDSA](Web-API-SubtleCrypto-sign--aaa2e216b2.md) or [ECDH](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md).
- [EcKeyImportParams](https://developer.mozilla.org/en-US/docs/Web/API/EcKeyImportParams)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md) or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when generating any elliptic-curve-based key pair: that is, when the algorithm is identified as either of [ECDSA](Web-API-SubtleCrypto-sign--aaa2e216b2.md) or [ECDH](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md).
- [EcdhKeyDeriveParams](Web-API-EcdhKeyDeriveParams--e62c61237d.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), when using the [ECDH](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) algorithm.
- [EcdsaParams](Web-API-EcdsaParams--dde788b480.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) or [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md) when using the [ECDSA](Web-API-SubtleCrypto-sign--aaa2e216b2.md) algorithm.
- [HkdfParams](Web-API-HkdfParams--faeec6a0a3.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), when using the [HKDF](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) algorithm.
- [HmacImportParams](Web-API-HmacImportParams--3440c7443c.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md) or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when generating a key for the [HMAC](Web-API-SubtleCrypto-sign--aaa2e216b2.md) algorithm.
- [HmacKeyGenParams](Web-API-HmacKeyGenParams--eb7c9406ec.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), when generating a key for the [HMAC](Web-API-SubtleCrypto-sign--aaa2e216b2.md) algorithm.
- [Pbkdf2Params](Web-API-Pbkdf2Params--67b2bc896c.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), when using the [PBKDF2](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) algorithm.
- [RsaHashedImportParams](Web-API-RsaHashedImportParams--694d7b27ba.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md) or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when importing any RSA-based key pair: that is, when the algorithm is identified as any of [RSASSA-PKCS1-v1_5](Web-API-SubtleCrypto-sign--aaa2e216b2.md), [RSA-PSS](Web-API-SubtleCrypto-sign--aaa2e216b2.md), or [RSA-OAEP](Web-API-SubtleCrypto-encrypt--87ffef4070.md).
- [RsaHashedKeyGenParams](Web-API-RsaHashedKeyGenParams--d2618dbeed.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), when generating any RSA-based key pair: that is, when the algorithm is identified as any of [RSASSA-PKCS1-v1_5](Web-API-SubtleCrypto-sign--aaa2e216b2.md), [RSA-PSS](Web-API-SubtleCrypto-sign--aaa2e216b2.md), or [RSA-OAEP](Web-API-SubtleCrypto-encrypt--87ffef4070.md).
- [RsaOaepParams](https://developer.mozilla.org/en-US/docs/Web/API/RsaOaepParams)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md), [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md), or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when using the [RSA_OAEP](Web-API-SubtleCrypto-encrypt--87ffef4070.md) algorithm.
- [RsaPssParams](Web-API-RsaPssParams--45188a06be.md)
  - : Represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) or [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md), when using the [RSA-PSS](Web-API-SubtleCrypto-sign--aaa2e216b2.md) algorithm.

### Extensions to other interfaces

- [Window.crypto](https://developer.mozilla.org/en-US/docs/Web/API/Window/crypto)
  - : Represents the [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto) object associated with the global object in the main thread scope.
- [WorkerGlobalScope.crypto](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/crypto)
  - : Represents [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto) object associated with the global object in worker scope.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API)
