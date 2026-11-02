---
title: MDN — Hash function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Hash_function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed4bad26e29bbde8021d96c45aff623aba10e88f23d0e6dc69d5cd2050910c3d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
---

# MDN — Hash function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto](../web-api/Web-API-SubtleCrypto--e77e712ecd.md) · [SubtleCrypto: digest() method](../web-api/Web-API-SubtleCrypto-digest--2ef8abf045.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Hash_function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/hash_function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/hash_function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **hash function** is a function that takes a variable-length input and produces a fixed-length output, also called a _digest_ (or just a "hash"). Hash functions should be quick to compute, and different inputs should as far as possible produce different outputs (this is called _collision-resistance_).

Hash functions have both [cryptographic](https://developer.mozilla.org/en-US/docs/Glossary/cryptography) and non-cryptographic uses. Outside cryptography, for example, hash functions can be used to generate the keys for an associative array such as a map or a dictionary.

The [digest()](../web-api/Web-API-SubtleCrypto-digest--2ef8abf045.md) function of the [SubtleCrypto](../web-api/Web-API-SubtleCrypto--e77e712ecd.md) interface makes various hash functions available to web applications.

## Cryptographic hash functions

In cryptography, hash functions have many applications, including [digital signatures](https://developer.mozilla.org/en-US/docs/Glossary/digital%20signature), and [message authentication codes](https://developer.mozilla.org/en-US/docs/Glossary/HMAC).

Not all hash functions are appropriate for cryptography. To be used for cryptography, a hash function must be:

- quick to compute
- one-way: given the output, it should be impractical or impossible to regenerate the original input
- tamper-resistant: any change to the input leads to a different output
- collision-resistant: it should be impractical to find two different inputs that produce the same output

The hash functions most commonly used in cryptography are from the _SHA-2_ (Secure Hash Algorithm 2) family, whose names are `"SHA-"` followed by the length of the output digest in bits: for example, `"SHA-256"` and `"SHA-512"`.

SHA-2 is the successor to the SHA-1 algorithm, which is no longer considered secure and should not be used in cryptography. Note that the MD5 algorithm is also considered insecure.

## See also

- [SubtleCrypto.digest()](../web-api/Web-API-SubtleCrypto-digest--2ef8abf045.md)
- [Hash function](https://en.wikipedia.org/wiki/Hash_function) on Wikipedia
- [Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) on Wikipedia
- Related glossary terms:
  - [Symmetric-key cryptography](https://developer.mozilla.org/en-US/docs/Glossary/Symmetric-key%20cryptography)
