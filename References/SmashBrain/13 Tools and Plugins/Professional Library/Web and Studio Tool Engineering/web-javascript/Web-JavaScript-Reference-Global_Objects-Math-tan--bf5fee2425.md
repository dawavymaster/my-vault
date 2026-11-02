---
title: MDN — Math.tan()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/tan
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d2f9df869b0bde7354a957581b1e23c508981ff752e0f89b1b27eec684016579
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — Math.tan()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`tan()` CSS function](../web-css/Web-CSS-Reference-Values-tan--632120ea6e.md) · [Math.acos()](Web-JavaScript-Reference-Global_Objects-Math-acos--9ad19ad1fc.md) · [Math.asin()](Web-JavaScript-Reference-Global_Objects-Math-asin--95d0771160.md) · [Math.atan()](Web-JavaScript-Reference-Global_Objects-Math-atan--853f79dd8f.md) · [Math.atan2()](Web-JavaScript-Reference-Global_Objects-Math-atan2--06e2f1afba.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/tan) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/tan/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/math/tan/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Math.tan`

## Reference text

The **`Math.tan()`** static method returns the tangent of a number in radians.

[MDN InteractiveExample — JavaScript Demo: Math.tan()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/tan)

```js interactive-example
function getTanFromDegrees(degrees) {
  return Math.tan((degrees * Math.PI) / 180);
}

console.log(getTanFromDegrees(0));
// Expected output: 0

console.log(getTanFromDegrees(45));
// Expected output: 0.9999999999999999

console.log(getTanFromDegrees(90));
// Expected output: 16331239353195370
```

## Syntax

```js-nolint
Math.tan(x)
```

### Parameters

- `x`
  - : A number representing an angle in radians.

### Return value

The tangent of `x`. If `x` is [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity), `-Infinity`, or [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md), returns [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).

> [!NOTE]
> Due to floating point precision, it's not possible to obtain the exact value π/2, so the result is always finite if not `NaN`.

## Description

Because `tan()` is a static method of `Math`, you always use it as `Math.tan()`, rather than as a method of a `Math` object you created (`Math` is not a constructor).

## Examples

### Using Math.tan()

```js
Math.tan(-Infinity); // NaN
Math.tan(-0); // -0
Math.tan(0); // 0
Math.tan(1); // 1.5574077246549023
Math.tan(Math.PI / 4); // 0.9999999999999999 (Floating point error)
Math.tan(Infinity); // NaN
```

### Math.tan() and π/2

It's not possible to calculate `tan(π/2)` exactly.

```js
Math.tan(Math.PI / 2); // 16331239353195370
Math.tan(Math.PI / 2 + Number.EPSILON); // -6218431163823738
```

### Using Math.tan() with a degree value

Because the `Math.tan()` function accepts radians, but it is often easier to work with degrees, the following function accepts a value in degrees, converts it to radians and returns the tangent.

```js
function getTanDeg(deg) {
  const rad = (deg * Math.PI) / 180;
  return Math.tan(rad);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/tan)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/tan)

## See also

- [Math.acos()](Web-JavaScript-Reference-Global_Objects-Math-acos--9ad19ad1fc.md)
- [Math.asin()](Web-JavaScript-Reference-Global_Objects-Math-asin--95d0771160.md)
- [Math.atan()](Web-JavaScript-Reference-Global_Objects-Math-atan--853f79dd8f.md)
- [Math.atan2()](Web-JavaScript-Reference-Global_Objects-Math-atan2--06e2f1afba.md)
- [Math.cos()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/cos)
- [Math.sin()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sin)
- CSS [tan()](../web-css/Web-CSS-Reference-Values-tan--632120ea6e.md) function
