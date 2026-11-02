---
title: 'MDN — Crypto: getRandomValues() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7f0202009fc8f94387b17ceebfcbd78697f8007d93de4fe0c561025d9425ee36
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
---

# MDN — Crypto: getRandomValues() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SubtleCrypto: generateKey() method](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) · [BigInt64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) · [BigUint64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md) · [Int16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int16Array--2e092104fb.md) · [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/crypto/getrandomvalues/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/crypto/getrandomvalues/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Crypto.getRandomValues`

## Reference text

*[worker availability: see upstream page]*

The **`Crypto.getRandomValues()`** method lets you get cryptographically strong random values.
The array given as the parameter is filled with random numbers (random in its cryptographic meaning).

To guarantee enough performance, implementations are not using a truly random number generator, but they are using a pseudo-random number generator _seeded_ with a value with enough entropy.
The pseudo-random number generator algorithm (PRNG) may vary across [user agents](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent), but is suitable for cryptographic purposes.

`getRandomValues()` is the only member of the `Crypto` interface which can be used from an insecure context.

## Syntax

```js-nolint
getRandomValues(typedArray)
```

### Parameters

- `typedArray`
  - : An integer-based [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), that is one of: [Int8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int8Array--874ad0c71b.md), [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md),
    [Uint8ClampedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md), [Int16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int16Array--2e092104fb.md), [Uint16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint16Array--91ed7bd7ae.md),
    [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md), [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md), [BigInt64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md),
    [BigUint64Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md) (but **not** `Float16Array`, `Float32Array` nor `Float64Array`).
    All elements in the array will be overwritten with random numbers.

### Return value

The same array passed as `typedArray` but with its contents replaced with the newly generated random numbers.
Note that `typedArray` is modified in-place, and no copy is made.

### Exceptions

- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Thrown if the [byteLength](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/byteLength) of `typedArray` exceeds 65,536.

## Usage notes

Prefer the [generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) method for key generation, which is guaranteed to be running in a secure context.

There is no minimum degree of entropy mandated by the Web Cryptography specification.
User agents are instead urged to provide the best entropy they can when generating random numbers,
using a well-defined, efficient pseudorandom number generator built into the user agent itself,
but seeded with values taken from an external source of pseudorandom numbers, such as a platform-specific random number function,
the Unix `/dev/urandom` device, or other source of random or pseudorandom data.

## Examples

```js
const array = new Uint32Array(10);
self.crypto.getRandomValues(array);

console.log("Your lucky numbers:");
for (const num of array) {
  console.log(num);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues)

## See also

- [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)
- [Math.random](../web-javascript/Web-JavaScript-Reference-Global_Objects-Math-random--0b3066f363.md), a non-cryptographic source of random numbers.
