---
title: MDN — AesCtrParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AesCtrParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82864994cf9b20f30ec7141097c33e72b1fa69df25fe3a75692f42b493f9ebed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 481
---

# MDN — AesCtrParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto: decrypt() method](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md) · [SubtleCrypto: encrypt() method](Web-API-SubtleCrypto-encrypt--87ffef4070.md) · [SubtleCrypto: unwrapKey() method](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md) · [SubtleCrypto: wrapKey() method](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AesCtrParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/aesctrparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/aesctrparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#dfn-AesCtrParams`

## Reference text

The **`AesCtrParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md), [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md), or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md), when using the [AES-CTR](Web-API-SubtleCrypto-encrypt--87ffef4070.md) algorithm.

AES is a block cipher, meaning that it splits the message into blocks and encrypts it a block at a time. In CTR mode, every time a block of the message is encrypted, an extra block of data is mixed in. This extra block is called the "counter block".

A given counter block value must never be used more than once with the same key:

- Given a message _n_ blocks long, a different counter block must be used for every block.
- If the same key is used to encrypt more than one message, a different counter block must be used for all blocks across all messages.

Typically this is achieved by splitting the initial counter block value into two concatenated parts:

- A [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) (that is, a number that may only be used once). The nonce part of the block stays the same for every block in the message. Each time a new message is to be encrypted, a new nonce is chosen. Nonces don't have to be secret, but they must not be reused with the same key.
- A counter. This part of the block gets incremented each time a block is encrypted.

Essentially: the nonce should ensure that counter blocks are not reused from one message to the next, while the counter should ensure that counter blocks are not reused within a single message.

> [!NOTE]
> See [Appendix B of the NIST SP800-38A standard](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38a.pdf#%5B%7B%22num%22%3A70%2C%22gen%22%3A0%7D%2C%7B%22name%22%3A%22Fit%22%7D%5D) for more information.

## Instance properties

- `name`
  - : A string. This should be set to `AES-CTR`.
- `counter`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) — the initial value of the counter block. This must be 16 bytes long (the AES block size). The rightmost `length` bits of this block are used for the counter, and the rest is used for the nonce. For example, if `length` is set to 64, then the first half of `counter` is the nonce and the second half is used for the counter.
- `length`
  - : A `Number` — the number of bits in the counter block that are used for the actual counter. The counter must be big enough that it doesn't wrap: if the message is `n` blocks and the counter is `m` bits long, then the following must be true: `n <= 2^m`. The [NIST SP800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final) standard, which defines CTR, suggests that the counter should occupy half of the counter block (see [Appendix B.2](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38a.pdf#%5B%7B%22num%22%3A73%2C%22gen%22%3A0%7D%2C%7B%22name%22%3A%22Fit%22%7D%5D)), so for AES it would be 64.

## Examples

See the examples for [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md) and [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AesCtrParams)

## Browser compatibility

Browsers that support the "AES-CTR" algorithm for the [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md), [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md), [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md), or [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md) methods will support this type.

## See also

- CTR mode is defined in section 6.5 of the [NIST SP800-38A standard](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38a.pdf#%5B%7B%22num%22%3A70%2C%22gen%22%3A0%7D%2C%7B%22name%22%3A%22Fit%22%7D%5D).
- [SubtleCrypto.encrypt()](Web-API-SubtleCrypto-encrypt--87ffef4070.md).
- [SubtleCrypto.decrypt()](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md).
- [SubtleCrypto.wrapKey()](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md).
- [SubtleCrypto.unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md).
