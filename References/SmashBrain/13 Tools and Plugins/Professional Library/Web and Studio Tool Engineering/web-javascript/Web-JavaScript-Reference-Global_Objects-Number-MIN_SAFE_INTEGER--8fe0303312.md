---
title: MDN — Number.MIN_SAFE_INTEGER
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MIN_SAFE_INTEGER
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: feec58d4dd60150154fabec8dcde7ff27e8a299d046c636247669f268edb3d99
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — Number.MIN_SAFE_INTEGER

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Number.EPSILON](Web-JavaScript-Reference-Global_Objects-Number-EPSILON--146c199bd7.md) · [Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md) · [Number.isSafeInteger()](Web-JavaScript-Reference-Global_Objects-Number-isSafeInteger--8fbb09dbfa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MIN_SAFE_INTEGER) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/min_safe_integer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/min_safe_integer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-data-property`
- browser-compat: `javascript.builtins.Number.MIN_SAFE_INTEGER`

## Reference text

The **`Number.MIN_SAFE_INTEGER`** static data property represents the minimum safe integer in JavaScript, or -(2<sup>53</sup> - 1).

To represent integers smaller than this, consider using [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md).

[MDN InteractiveExample — JavaScript Demo: Number.MIN_SAFE_INTEGER](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MIN_SAFE_INTEGER)

```js interactive-example
const x = Number.MIN_SAFE_INTEGER - 1;
const y = Number.MIN_SAFE_INTEGER - 2;

console.log(Number.MIN_SAFE_INTEGER);
// Expected output: -9007199254740991

console.log(x);
// Expected output: -9007199254740992

console.log(x === y);
// Expected output: true
```

## Value

`-9007199254740991` (-9,007,199,254,740,991, or about -9 quadrillion).

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MIN_SAFE_INTEGER)

## Description

[Double precision floating point format](https://en.wikipedia.org/wiki/Double_precision_floating-point_format) only has 52 bits to represent the [mantissa](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), so it can only safely represent integers between -(2<sup>53</sup> – 1) and 2<sup>53</sup> – 1. Safe in this context refers to the ability to represent integers exactly and to correctly compare them. For example, `Number.MIN_SAFE_INTEGER - 1 === Number.MIN_SAFE_INTEGER - 2` will evaluate to true, which is mathematically incorrect. See [Number.isSafeInteger()](Web-JavaScript-Reference-Global_Objects-Number-isSafeInteger--8fbb09dbfa.md) for more information.

As mentioned in [Number.EPSILON](Web-JavaScript-Reference-Global_Objects-Number-EPSILON--146c199bd7.md), the precision of numbers depends on their magnitude. `Number.MIN_SAFE_INTEGER` represents the smallest value at which integer-level operations can be performed precisely, but you can still perform meaningful arithmetic on numbers more negative than that, just without integer-level precision. The largest representable number in JavaScript is actually [Number.MAX_VALUE](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_VALUE), which is approximately 1.7976931348623157 × 10<sup>308</sup>.

Because `MIN_SAFE_INTEGER` is a static property of [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), you always use it as `Number.MIN_SAFE_INTEGER`, rather than as a property of a number value.

## Examples

### Using MIN_SAFE_INTEGER

```js
Number.MIN_SAFE_INTEGER; // -9007199254740991
-(2 ** 53 - 1); // -9007199254740991
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MIN_SAFE_INTEGER)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MIN_SAFE_INTEGER)

## See also

- [Polyfill of `Number.MIN_SAFE_INTEGER` in `core-js`](https://github.com/zloirock/core-js#ecmascript-number)
- [es-shims polyfill of `Number.MIN_SAFE_INTEGER`](https://www.npmjs.com/package/es-constants)
- [Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md)
- [Number.isSafeInteger()](Web-JavaScript-Reference-Global_Objects-Number-isSafeInteger--8fbb09dbfa.md)
- [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md)
