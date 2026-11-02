---
title: MDN — CryptoKey
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f969d3956f973587900edf2e92c49f59de743d9533ed4f9582178fbc92c2665e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — CryptoKey

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CryptoKey: usages property](Web-API-CryptoKey-usages--6c3255f799.md) · [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) · [SubtleCrypto: decrypt() method](Web-API-SubtleCrypto-decrypt--e4c1efb8b5.md) · [SubtleCrypto: deriveKey() method](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) · [SubtleCrypto: encrypt() method](Web-API-SubtleCrypto-encrypt--87ffef4070.md) · [SubtleCrypto: exportKey() method](Web-API-SubtleCrypto-exportKey--499fe91e8b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cryptokey/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cryptokey/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CryptoKey`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`CryptoKey`** interface of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents a cryptographic [key](https://developer.mozilla.org/en-US/docs/Glossary/key) obtained from one of the [SubtleCrypto](Web-API-SubtleCrypto--e77e712ecd.md) methods [generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md), [deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), [importKey()](Web-API-SubtleCrypto-importKey--f8637082f2.md), or [unwrapKey()](Web-API-SubtleCrypto-unwrapKey--4bb3dfc489.md).

For security reasons, the `CryptoKey` interface can only be used in a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).

## Instance properties

- [CryptoKey.type](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/type) *[read-only]*
  - : The type of key the object represents. It may take one of the following values: `"secret"`, `"private"` or `"public"`.

- [CryptoKey.extractable](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/extractable) *[read-only]*
  - : A boolean value indicating whether or not the key may be extracted using [`SubtleCrypto.exportKey()`](Web-API-SubtleCrypto-exportKey--499fe91e8b.md) or [`SubtleCrypto.wrapKey()`](Web-API-SubtleCrypto-wrapKey--69e2d5d7f2.md).

- [CryptoKey.algorithm](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/algorithm) *[read-only]*
  - : An object describing the algorithm for which this key can be used and any associated extra parameters.

- [CryptoKey.usages](Web-API-CryptoKey-usages--6c3255f799.md) *[read-only]*
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of strings, indicating what can be done with the key. Possible values for array elements are `"encrypt"`, `"decrypt"`, `"sign"`, `"verify"`, `"deriveKey"`, `"deriveBits"`, `"wrapKey"`, and `"unwrapKey"`.

## Examples

The examples for `SubtleCrypto` methods often use `CryptoKey` objects. For example:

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey)

## See also

- [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)
- [Web security](../web-security/Web-Security--9f10cefc0d.md)
- [Privacy, permissions, and information security](../web-privacy/Web-Privacy--0ba38ab3ea.md)
- [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto) and [Crypto.subtle](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/subtle).
