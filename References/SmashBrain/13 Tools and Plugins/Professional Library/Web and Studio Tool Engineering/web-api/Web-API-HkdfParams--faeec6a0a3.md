---
title: MDN — HkdfParams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HkdfParams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: abb336339b2e5ab4e75d187ef8102258f176f9f316476d7c8ac42500258a9850
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 307
---

# MDN — HkdfParams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto: deriveKey() method](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) · [SubtleCrypto: digest() method](Web-API-SubtleCrypto-digest--2ef8abf045.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HkdfParams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hkdfparams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hkdfparams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webcrypto/#dfn-HkdfParams`

## Reference text

The **`HkdfParams`** dictionary of the [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) represents the object that should be passed as the `algorithm` parameter into [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md), when using the [HKDF](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) algorithm.

## Instance properties

- `name`
  - : A string. This should be set to `HKDF`.
- `hash`
  - : A string or an object containing a single property called `name` with a string value. It is an identifier for the [digest algorithm](Web-API-SubtleCrypto-digest--2ef8abf045.md) to use. This should be one of the following:
    - `SHA-256`: selects the [SHA-256](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-384`: selects the [SHA-384](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.
    - `SHA-512`: selects the [SHA-512](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm.

    > [!WARNING]
    > `SHA-1` is also supported here but the [SHA-1](Web-API-SubtleCrypto-digest--2ef8abf045.md) algorithm is considered vulnerable and should no longer be used.

- `salt`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md). The [HKDF specification](https://datatracker.ietf.org/doc/html/rfc5869) states that adding salt "adds significantly to the strength of HKDF". Ideally, the salt is a random or pseudo-random value with the same length as the output of the digest function. Unlike the input key material passed into `deriveKey()`, salt does not need to be kept secret.
- `info`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) representing application-specific contextual information. This is used to bind the derived key to an application or context, and enables you to derive different keys for different contexts while using the same input key material. It's important that this should be independent of the input key material itself. This property is required but may be an empty buffer.

## Examples

See the examples for [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HkdfParams)

## Browser compatibility

Browsers that support the "HKDF" algorithm for the [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md) method will support this type.

## See also

- [SubtleCrypto.deriveKey()](Web-API-SubtleCrypto-deriveKey--87c9c7dd2a.md).
