---
title: MDN — Cipher
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Cipher
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 874e17cb1bda93d1fce4934da1a3096793b48d4d3d413ae57fc42dfe73c5b9b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 218
---

# MDN — Cipher

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto](../web-api/Web-API-SubtleCrypto--e77e712ecd.md) · [Web Crypto API](../web-api/Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Cipher) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cipher/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/cipher/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In [cryptography](https://developer.mozilla.org/en-US/docs/Glossary/cryptography), a **cipher** is an algorithm that can [encrypt](https://developer.mozilla.org/en-US/docs/Glossary/encryption) [plaintext](https://developer.mozilla.org/en-US/docs/Glossary/plaintext) to make it unreadable, and to [decrypt](https://developer.mozilla.org/en-US/docs/Glossary/decryption) the encoded data back to plaintext again.

Ciphers were common long before the information age (e.g., [substitution ciphers](https://en.wikipedia.org/wiki/Substitution_cipher), [transposition ciphers](https://en.wikipedia.org/wiki/Transposition_cipher), and [permutation ciphers](https://en.wikipedia.org/wiki/Permutation_cipher)), but none of them were cryptographically secure except for the [one-time pad](https://en.wikipedia.org/wiki/One-time_pad).

In the modern age, ciphers have evolved dramatically. [AES](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard), [RSA](https://en.wikipedia.org/wiki/RSA_(cryptosystem)) and [Blowfish](https://en.wikipedia.org/wiki/Blowfish_(cipher)) are examples of ciphers that are integral part of contemporary encryption standards and systems.

Modern ciphers are designed to withstand attacks discovered through [cryptanalysis](https://developer.mozilla.org/en-US/docs/Glossary/cryptanalysis). There is no guarantee that all attack methods have been discovered, so each algorithm is [recommended for different purposes](../web-api/Web-API-SubtleCrypto--e77e712ecd.md) based on known classes of attacks.

Ciphers operate either as [block ciphers](https://en.wikipedia.org/wiki/Block_cipher) on successive blocks (or buffers) of data, or as [stream ciphers](https://en.wikipedia.org/wiki/Stream_cipher) on a continuous data flow (often of sound or video).

Ciphers are also classified according to how their [keys](https://developer.mozilla.org/en-US/docs/Glossary/key) are handled:

- [symmetric key](https://developer.mozilla.org/en-US/docs/Glossary/Symmetric-key%20cryptography) algorithms use the same key to encode and decode a message. The key also must be sent securely if the message is to stay confidential.
- [asymmetric key](https://developer.mozilla.org/en-US/docs/Glossary/Public-key%20cryptography) algorithms use one key for encryption and the other for decryption.

## See also

- [Web Crypto API](../web-api/Web-API-Web_Crypto_API--8a811257c9.md)
- [SubtleCrypto supported algorithms](../web-api/Web-API-SubtleCrypto--e77e712ecd.md)
- Related glossary terms:
  - [Block cipher mode of operation](https://developer.mozilla.org/en-US/docs/Glossary/Block%20cipher%20mode%20of%20operation)
  - [Ciphertext](https://developer.mozilla.org/en-US/docs/Glossary/Ciphertext)
  - [Cipher suite](https://developer.mozilla.org/en-US/docs/Glossary/Cipher%20suite)
  - [Cryptanalysis](https://developer.mozilla.org/en-US/docs/Glossary/Cryptanalysis)
  - [Cryptography](https://developer.mozilla.org/en-US/docs/Glossary/Cryptography)
  - [Decryption](https://developer.mozilla.org/en-US/docs/Glossary/Decryption)
  - [Encryption](https://developer.mozilla.org/en-US/docs/Glossary/Encryption)
  - [Key](https://developer.mozilla.org/en-US/docs/Glossary/Key)
  - [Plaintext](https://developer.mozilla.org/en-US/docs/Glossary/Plaintext)
  - [Public-key cryptography](https://developer.mozilla.org/en-US/docs/Glossary/Public-key%20cryptography)
  - [Symmetric-key cryptography](https://developer.mozilla.org/en-US/docs/Glossary/Symmetric-key%20cryptography)
- [Cipher](https://en.wikipedia.org/wiki/Cipher) on Wikipedia
