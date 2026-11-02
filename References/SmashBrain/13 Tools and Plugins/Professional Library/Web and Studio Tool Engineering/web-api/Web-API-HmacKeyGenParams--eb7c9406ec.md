---
title: MDN — HmacKeyGenParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HmacKeyGenParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e6289ffbfc55db041835a54c1f8072d1bdb6dcfeda973ac913588b0fcba583e1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 240
---

# MDN — HmacKeyGenParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto: digest() method](Web-API-SubtleCrypto-digest--2ef8abf045.md) · [SubtleCrypto: generateKey() method](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) · [SubtleCrypto: sign() method](Web-API-SubtleCrypto-sign--aaa2e216b2.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HmacKeyGenParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hmackeygenparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hmackeygenparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#dfn-HmacKeyGenParams`

## Reference text

The **`HmacKeyGenParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), when generating a key for the [HMAC](Web-API-SubtleCrypto-sign--aaa2e216b2.md) algorithm.

## Instance properties

- `name`
  - : A string. This should be set to `HMAC`.

- `hash`
  - : A string or an object containing a single property called `name` with a string value. It is an identifier for the [digest algorithm](Web-API-SubtleCrypto-digest--2ef8abf045.md) to use. This should be one of the following:
    - `SHA-256`: selects the [SHA-256](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-384`: selects the [SHA-384](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-512`: selects the [SHA-512](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.

    > [!WARNING]
    > `SHA-1` is also supported here but the [SHA-1](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm is considered vulnerable and should no longer be used.

- `length` *[optional]*
  - : A `Number` — the length in bits of the key. If this is omitted, the length of the key is equal to the block size of the hash function you have chosen. Unless you have a good reason to use a different length, omit this property and use the default.

## Examples

See the examples for [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HmacKeyGenParams)

## Browser compatibility

Browsers that support the "HMAC" algorithm for the [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) method will support this type.

## See also

- [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md).
