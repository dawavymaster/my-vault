---
title: MDN — Public-key cryptography
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Public-key_cryptography
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26c818c4cbeef0ad8a94981f20585d70858fd9d2f88fb2af2390b896fe7ff724
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 330
---

# MDN — Public-key cryptography

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto](../web-api/Web-API-SubtleCrypto--e77e712ecd.md) · [Web Crypto API](../web-api/Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Public-key_cryptography) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/public-key_cryptography/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/public-key_cryptography/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Public-key cryptography — or _asymmetric cryptography_ — is a cryptographic system in which keys come in pairs. The transformation performed by one of the keys can only be undone with the other key. One key (the _private key_) is kept secret while the other is made public.

## Digital signatures

When used for [digital signatures](https://developer.mozilla.org/en-US/docs/Glossary/digital%20signature), the private key is used to sign, and the public key is used to verify. This means that anyone can verify a signature, but only the owner of the corresponding private key could have generated it.

## Encryption

When used for [encryption](https://developer.mozilla.org/en-US/docs/Glossary/encryption), the public key is used to encrypt, and the private key is used to decrypt. This gives public-key encryption systems an advantage over symmetric encryption systems: The encryption key can be made public. Anyone can encrypt a message to the owner of the private key, but only the owner of the private key can decrypt it.

However, public-key encryption systems are typically much slower than symmetric algorithms, and the size of the messages they can encrypt is proportional to the size of the key, so they do not scale well for long messages.

As a result, it's common for an encryption system to use a symmetric algorithm to encrypt the messages, then a public-key system to encrypt the symmetric key. This arrangement can confer the benefits of both systems.

## Common public-key cryptosystems

Commonly used public-key cryptosystems are [RSA](https://en.wikipedia.org/wiki/RSA_cryptosystem) (for both signing and encryption), [DSA](https://en.wikipedia.org/wiki/Digital_Signature_Algorithm) (for signing) and [Diffie–Hellman](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) (for key agreement).

Elliptic-curve cryptography offers an alternative approach to these cryptographic systems with the benefit of using comparatively smaller key sizes, faster operations, and smaller storage and transmission.
Popular elliptic-curve algorithms include [Elliptic-curve Diffie–Hellman](https://en.wikipedia.org/wiki/Elliptic-curve_Diffie–Hellman) and [Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm), which developers will often encounter abbreviated as **ECDH** and **ECDSA**.

## See also

- [Web Crypto API](../web-api/Web-API-Web_Crypto_API--8a811257c9.md)
- [SubtleCrypto supported algorithms](../web-api/Web-API-SubtleCrypto--e77e712ecd.md)
- Related glossary terms:
  - [Symmetric-key cryptography](https://developer.mozilla.org/en-US/docs/Glossary/Symmetric-key%20cryptography)
- [Public-key cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography) on Wikipedia
