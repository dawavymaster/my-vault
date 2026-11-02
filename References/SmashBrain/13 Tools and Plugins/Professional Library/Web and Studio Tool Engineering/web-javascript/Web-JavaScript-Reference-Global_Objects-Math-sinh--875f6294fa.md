---
title: MDN — Math.sinh()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sinh
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e013e8ce1b7783a1a6c3eb9fec631c0f87957af8a7333494c97d90be2fec253e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — Math.sinh()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Math.acosh()](Web-JavaScript-Reference-Global_Objects-Math-acosh--ab840439eb.md) · [Math.asinh()](Web-JavaScript-Reference-Global_Objects-Math-asinh--afbc3ef90e.md) · [Math.atanh()](Web-JavaScript-Reference-Global_Objects-Math-atanh--7faa5a08c8.md) · [Math.cosh()](Web-JavaScript-Reference-Global_Objects-Math-cosh--ee99f59be5.md) · [Math.tanh()](Web-JavaScript-Reference-Global_Objects-Math-tanh--e78c098ef1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sinh) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/sinh/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/sinh/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Math.sinh`

## Reference text

The **`Math.sinh()`** static method returns the hyperbolic sine of a number. That is,

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><mrow><mrow><mo lspace="0em" rspace="0.16666666666666666em">𝙼𝚊𝚝𝚑.𝚜𝚒𝚗𝚑</mo><mo stretchy="false">(</mo><mi>𝚡</mi><mo stretchy="false">)</mo></mrow><mo>=</mo><mo lspace="0em" rspace="0em">sinh</mo><mo stretchy="false">(</mo><mi>x</mi><mo stretchy="false">)</mo><mo>=</mo><mfrac><mrow><msup><mi mathvariant="normal">e</mi><mi>x</mi></msup><mo>−</mo><msup><mi mathvariant="normal">e</mi><mrow><mo>−</mo><mi>x</mi></mrow></msup></mrow><mn>2</mn></mfrac></mrow><annotation encoding="TeX">\mathtt{\operatorname{Math.sinh}(x)} = \sinh(x) = \frac{\mathrm{e}^x - \mathrm{e}^{-x}}{2}</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

[MDN InteractiveExample — JavaScript Demo: Math.sinh()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sinh)

```js interactive-example
console.log(Math.sinh(0));
// Expected output: 0

console.log(Math.sinh(1));
// Expected output: 1.1752011936438014

console.log(Math.sinh(-1));
// Expected output: -1.1752011936438014

console.log(Math.sinh(2));
// Expected output: 3.626860407847019
```

## Syntax

```js-nolint
Math.sinh(x)
```

### Parameters

- `x`
  - : A number.

### Return value

The hyperbolic sine of `x`.

## Description

Because `sinh()` is a static method of `Math`, you always use it as `Math.sinh()`, rather than as a method of a `Math` object you created (`Math` is not a constructor).

## Examples

### Using Math.sinh()

```js
Math.sinh(-Infinity); // -Infinity
Math.sinh(-0); // -0
Math.sinh(0); // 0
Math.sinh(1); // 1.1752011936438014
Math.sinh(Infinity); // Infinity
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sinh)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sinh)

## See also

- [Polyfill of `Math.sinh` in `core-js`](https://github.com/zloirock/core-js#ecmascript-math)
- [Math.acosh()](Web-JavaScript-Reference-Global_Objects-Math-acosh--ab840439eb.md)
- [Math.asinh()](Web-JavaScript-Reference-Global_Objects-Math-asinh--afbc3ef90e.md)
- [Math.atanh()](Web-JavaScript-Reference-Global_Objects-Math-atanh--7faa5a08c8.md)
- [Math.cosh()](Web-JavaScript-Reference-Global_Objects-Math-cosh--ee99f59be5.md)
- [Math.tanh()](Web-JavaScript-Reference-Global_Objects-Math-tanh--e78c098ef1.md)
