---
title: MDN — Symmetric-key cryptography
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Symmetric-key_cryptography
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31fe044a07890ed31aadcbc5da69242a4fbb4d416212936b663a3b203a035940
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — Symmetric-key cryptography

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cipher](Glossary-Cipher--c52c5a81a0.md) · [SubtleCrypto](../web-api/Web-API-SubtleCrypto--e77e712ecd.md) · [Web Crypto API](../web-api/Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Symmetric-key_cryptography) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/symmetric-key_cryptography/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/symmetric-key_cryptography/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Symmetric-key cryptography is a term used for cryptographic algorithms that use the same key for encryption and for decryption. The key is usually called a "symmetric key" or a "secret key".

This is usually contrasted with [public-key cryptography](https://developer.mozilla.org/en-US/docs/Glossary/public-key%20cryptography), in which keys are generated in pairs and the transformation made by one key can only be reversed using the other key.

Symmetric-key algorithms should be secure when used properly and are highly efficient, so they can be used to encrypt large amounts of data without having a negative effect on performance.

Most symmetric-key algorithms currently in use are block [ciphers](Glossary-Cipher--c52c5a81a0.md): this means that they encrypt data one block at a time. The size of each block is fixed and determined by the algorithm: for example AES uses 16-byte blocks. Block ciphers are always used with a _[mode](https://developer.mozilla.org/en-US/docs/Glossary/Block%20cipher%20mode%20of%20operation)_, which specifies how to securely encrypt messages that are longer than the block size. For example, AES is a cipher, while CTR, CBC, and GCM are all modes. Using an inappropriate mode, or using a mode incorrectly, can completely undermine the security provided by the underlying cipher.

## See also

- [Web Crypto API](../web-api/Web-API-Web_Crypto_API--8a811257c9.md)
- [SubtleCrypto supported algorithms](../web-api/Web-API-SubtleCrypto--e77e712ecd.md)
- Related glossary terms:
  - [Block cipher mode of operation](https://developer.mozilla.org/en-US/docs/Glossary/Block%20cipher%20mode%20of%20operation)
  - [Cryptography](https://developer.mozilla.org/en-US/docs/Glossary/Cryptography)
  - [Hash function](https://developer.mozilla.org/en-US/docs/Glossary/Hash%20function)
