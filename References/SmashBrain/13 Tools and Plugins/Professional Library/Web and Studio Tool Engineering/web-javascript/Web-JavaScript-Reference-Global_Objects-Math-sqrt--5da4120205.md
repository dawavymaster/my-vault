---
title: MDN — Math.sqrt()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sqrt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 96e4d6a8ed04ef8d6324a68f73259078bd7b8fa09c3c07509ce836a8d64dbd20
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 201
---

# MDN — Math.sqrt()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Math.cbrt()](Web-JavaScript-Reference-Global_Objects-Math-cbrt--f7155d4417.md) · [Math.exp()](Web-JavaScript-Reference-Global_Objects-Math-exp--5236c2c677.md) · [Math.log()](Web-JavaScript-Reference-Global_Objects-Math-log--dfb9bc090f.md) · [Math.pow()](Web-JavaScript-Reference-Global_Objects-Math-pow--f10d9614e5.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sqrt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/sqrt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/sqrt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Math.sqrt`

## Reference text

The **`Math.sqrt()`** static method returns the square root of a number. That is

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><mrow><mo>∀</mo><mi>x</mi><mo>≥</mo><mn>0</mn><mo>,</mo><mspace width="0.2777777777777778em"></mspace><mrow><mo lspace="0em" rspace="0.16666666666666666em">𝙼𝚊𝚝𝚑.𝚜𝚚𝚛𝚝</mo><mo stretchy="false">(</mo><mi>𝚡</mi><mo stretchy="false">)</mo></mrow><mo>=</mo><msqrt><mi>x</mi></msqrt><mo>=</mo><mtext>the unique&nbsp;</mtext><mi>y</mi><mo>≥</mo><mn>0</mn><mtext>&nbsp;such that&nbsp;</mtext><msup><mi>y</mi><mn>2</mn></msup><mo>=</mo><mi>x</mi></mrow><annotation encoding="TeX">\forall x \geq 0,\;\mathtt{\operatorname{Math.sqrt}(x)} = \sqrt{x} = \text{the unique } y \geq 0 \text{ such that } y^2 = x</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

[MDN InteractiveExample — JavaScript Demo: Math.sqrt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sqrt)

```js interactive-example
function calcHypotenuse(a, b) {
  return Math.sqrt(a * a + b * b);
}

console.log(calcHypotenuse(3, 4));
// Expected output: 5

console.log(calcHypotenuse(5, 12));
// Expected output: 13

console.log(calcHypotenuse(0, 0));
// Expected output: 0
```

## Syntax

```js-nolint
Math.sqrt(x)
```

### Parameters

- `x`
  - : A number greater than or equal to 0.

### Return value

The square root of `x`, a nonnegative number. If `x < 0`, returns [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).

## Description

Because `sqrt()` is a static method of `Math`, you always use it as `Math.sqrt()`, rather than as a method of a `Math` object you created (`Math` is not a constructor).

## Examples

### Using Math.sqrt()

```js
Math.sqrt(-1); // NaN
Math.sqrt(-0); // -0
Math.sqrt(0); // 0
Math.sqrt(1); // 1
Math.sqrt(2); // 1.414213562373095
Math.sqrt(9); // 3
Math.sqrt(Infinity); // Infinity
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sqrt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sqrt)

## See also

- [Math.cbrt()](Web-JavaScript-Reference-Global_Objects-Math-cbrt--f7155d4417.md)
- [Math.exp()](Web-JavaScript-Reference-Global_Objects-Math-exp--5236c2c677.md)
- [Math.log()](Web-JavaScript-Reference-Global_Objects-Math-log--dfb9bc090f.md)
- [Math.pow()](Web-JavaScript-Reference-Global_Objects-Math-pow--f10d9614e5.md)
