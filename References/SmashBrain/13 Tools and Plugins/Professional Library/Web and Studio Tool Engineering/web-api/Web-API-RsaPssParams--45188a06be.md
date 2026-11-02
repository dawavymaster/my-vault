---
title: MDN — RsaPssParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RsaPssParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 118cd1040bc60abfc4be96c5505eb3a452cc2b2e414f087cd80f30cc9b2e6cea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — RsaPssParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) · [SubtleCrypto: digest() method](Web-API-SubtleCrypto-digest--2ef8abf045.md) · [SubtleCrypto: generateKey() method](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) · [SubtleCrypto: sign() method](Web-API-SubtleCrypto-sign--aaa2e216b2.md) · [SubtleCrypto: verify() method](Web-API-SubtleCrypto-verify--b41291a943.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RsaPssParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rsapssparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rsapssparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#dfn-RsaPssParams`

## Reference text

The **`RsaPssParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) or [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md), when using the [RSA-PSS](Web-API-SubtleCrypto-sign--aaa2e216b2.md) algorithm.

## Instance properties

- `name`
  - : A string. This should be set to `RSA-PSS`.
- `saltLength`
  - : A `long` integer representing the length of the random salt to use, in bytes.

    [RFC 3447](https://datatracker.ietf.org/doc/html/rfc3447) says that "Typical salt lengths" are either 0 or the length of the output of the [digest algorithm](Web-API-SubtleCrypto--e77e712ecd.md) that was selected when this key was [generated](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md). For example, if you use [SHA-256](Web-API-SubtleCrypto-digest--2ef8abf045.md) as the digest algorithm, this could be 32.

    The maximum size of `saltLength` is given by:

    ```js
    Math.ceil((keySizeInBits - 1) / 8) - digestSizeInBytes - 2;
    ```

    So for a key length of 2048 bits and a digest output size of 32 bytes, the maximum size would be 222.

## Examples

See the examples for [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) and [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RsaPssParams)

## Browser compatibility

Browsers that support the "RSA-PSS" algorithm for the [SubtleCrypto.sign()](Web-API-SubtleCrypto-sign--aaa2e216b2.md) and [SubtleCrypto.verify()](Web-API-SubtleCrypto-verify--b41291a943.md) methods will support this type.

## See also

- [RFC 3447: RSASSA-PSS](https://datatracker.ietf.org/doc/html/rfc3447#section-8.1)
