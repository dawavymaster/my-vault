---
title: MDN — CryptoKeyPair
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CryptoKeyPair
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b44fcbf397351263f26f7706163033247f5f4034b4346fd57d0e80aed990fc8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — CryptoKeyPair

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [SubtleCrypto: decrypt() method](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md) · [SubtleCrypto: deriveKey() method](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) · [SubtleCrypto: encrypt() method](Web-API-SubtleCrypto-encrypt--87ffef4070.md) · [SubtleCrypto: exportKey() method](Web-API-SubtleCrypto-exportKey--499fe91e8b.md) · [SubtleCrypto: generateKey() method](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKeyPair) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cryptokeypair/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cryptokeypair/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#keypair`

## Reference text

The **`CryptoKeyPair`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents a key pair for an asymmetric cryptography algorithm, also known as a public-key algorithm.

A `CryptoKeyPair` object can be obtained using [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), when the selected algorithm is one of the asymmetric algorithms: RSASSA-PKCS1-v1_5, RSA-PSS, RSA-OAEP, ECDSA, or ECDH.

It contains two properties, which are both [`CryptoKey`](Web-API-CryptoKey--4dec4f8b68.md) objects: a `privateKey` property containing the private key and a `publicKey` property containing the public key.

## Instance properties

- `CryptoKeyPair.privateKey`
  - : A [`CryptoKey`](Web-API-CryptoKey--4dec4f8b68.md) object representing the private key. For encryption and decryption algorithms, this key is used to decrypt. For signing and verification algorithms it is used to sign.
- `CryptoKeyPair.publicKey`
  - : A [`CryptoKey`](Web-API-CryptoKey--4dec4f8b68.md) object representing the public key. For encryption and decryption algorithms, this key is used to encrypt. For signing and verification algorithms it is used to verify signatures.

## Examples

The examples for `SubtleCrypto` methods often use `CryptoKeyPair` objects. For example:

- [`SubtleCrypto.generateKey()`](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md)
- [`SubtleCrypto.deriveKey()`](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md)
- [`SubtleCrypto.importKey()`](Web-API-SubtleCrypto-importKey--f8637082f2.md)
- [`SubtleCrypto.exportKey()`](Web-API-SubtleCrypto-exportKey--499fe91e8b.md)
- [`SubtleCrypto.wrapKey()`](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md)
- [`SubtleCrypto.unwrapKey()`](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md)
- [`SubtleCrypto.encrypt()`](Web-API-SubtleCrypto-encrypt--87ffef4070.md)
- [`SubtleCrypto.decrypt()`](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md)
- [`SubtleCrypto.sign()`](Web-API-SubtleCrypto-sign--aaa2e216b2.md)
- [`SubtleCrypto.verify()`](Web-API-SubtleCrypto-verify--b41291a943.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKeyPair)

## See also

- [SubtleCrypto.generateKey](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md).
- [SubtleCrypto.sign](Web-API-SubtleCrypto-sign--aaa2e216b2.md) and [SubtleCrypto.verify](Web-API-SubtleCrypto-verify--b41291a943.md).
- [SubtleCrypto.encrypt](Web-API-SubtleCrypto-encrypt--87ffef4070.md) and [SubtleCrypto.decrypt](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md).
