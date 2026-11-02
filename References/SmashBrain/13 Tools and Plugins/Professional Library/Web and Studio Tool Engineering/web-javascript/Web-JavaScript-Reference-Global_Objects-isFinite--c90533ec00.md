---
title: MDN — isFinite()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/isFinite
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 36d2c4ea63dab9885fabf38cc288eb2ebbc2134eb4803cf34e2f1a81cda9c092
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — isFinite()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Number.NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md) · [Number.POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md) · [isNaN()](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/isFinite) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/isfinite/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/isfinite/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-function`
- browser-compat: `javascript.builtins.isFinite`

## Reference text

The **`isFinite()`** function determines whether a value is finite, first converting the value to a number if necessary. A finite number is one that's not [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) or ±[Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity). Because coercion inside the `isFinite()` function can be [surprising](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md), you may prefer to use [Number.isFinite()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isFinite).

[MDN InteractiveExample — JavaScript Demo: isFinite()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/isFinite)

```js interactive-example
function div(x) {
  if (isFinite(1000 / x)) {
    return "Number is NOT Infinity.";
  }
  return "Number is Infinity!";
}

console.log(div(0));
// Expected output: "Number is Infinity!""

console.log(div(1));
// Expected output: "Number is NOT Infinity."
```

## Syntax

```js-nolint
isFinite(value)
```

### Parameters

- `value`
  - : The value to be tested.

### Return value

`false` if the given value is [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md), [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity), or `-Infinity` after being [converted to a number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md); otherwise, `true`.

## Description

`isFinite()` is a function property of the global object.

When the argument to the `isFinite()` function is not of type [Number](Web-JavaScript-Guide-Data_structures--9be14f31a3.md), the value is first coerced to a number, and the resulting value is then compared against `NaN` and ±Infinity. This is as confusing as the behavior of [isNaN](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md) — for example, `isFinite("1")` is `true`.

[Number.isFinite()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isFinite) is a more reliable way to test whether a value is a finite number value, because it returns `false` for any non-number input.

## Examples

### Using isFinite()

```js
isFinite(Infinity); // false
isFinite(NaN); // false
isFinite(-Infinity); // false

isFinite(0); // true
isFinite(2e64); // true
isFinite(910); // true

// Would've been false with the more robust Number.isFinite():
isFinite(null); // true
isFinite("0"); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/isFinite)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/isFinite)

## See also

- [Number.isFinite()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isFinite)
- [Number.NaN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/NaN)
- [Number.POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md)
- [Number.NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md)
