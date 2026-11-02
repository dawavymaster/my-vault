---
title: MDN — EcdsaParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EcdsaParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87f85f98830ad5b4a6ce75a9ce01fe67a69b210ef6f2c02dda634cf5a5f26e81
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — EcdsaParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto: digest() method](Web-API-SubtleCrypto-digest--2ef8abf045.md) · [SubtleCrypto: sign() method](Web-API-SubtleCrypto-sign--aaa2e216b2.md) · [SubtleCrypto: verify() method](Web-API-SubtleCrypto-verify--b41291a943.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EcdsaParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ecdsaparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ecdsaparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `['api.SubtleCrypto.sign', 'api.SubtleCrypto.verify']`

## Reference text

The **`EcdsaParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) or [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md) when using the [ECDSA](Web-API-SubtleCrypto-sign--aaa2e216b2.md) algorithm.

## Instance properties

- `name`
  - : A string. This should be set to `ECDSA`.
- `hash`
  - : A string or an object containing a single property called `name` with a string value. It is an identifier for the [digest algorithm](Web-API-SubtleCrypto-digest--2ef8abf045.md) to use. This should be one of the following:
    - `SHA-256`: selects the [SHA-256](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-384`: selects the [SHA-384](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-512`: selects the [SHA-512](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.

    > [!WARNING]
    > `SHA-1` is also supported here but the [SHA-1](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm is considered vulnerable and should no longer be used.

## Examples

See the examples for [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) or [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EcdsaParams)

## Browser compatibility

Browsers that support the "ECDSA" algorithm for the [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) and [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md) methods will support this type.

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EcdsaParams)

## See also

- [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) and [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md).
