---
title: MDN — Number.isNaN()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isNaN
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7a29cacf64b36eb6ebb694b79f429bac5dd15f4fb610c7a28ea9f07e64c52119
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 276
---

# MDN — Number.isNaN()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [isNaN()](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md) · [Equality (==)](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) · [Strict equality (===)](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isNaN) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/isnan/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/isnan/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Number.isNaN`

## Reference text

The **`Number.isNaN()`** static method determines whether the passed value is the number value [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md), and returns `false` if the input is not of the Number type. It is a more robust version of the original, global [isNaN()](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md) function.

[MDN InteractiveExample — JavaScript Demo: Number.isNaN()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isNaN)

```js interactive-example
function typeOfNaN(x) {
  if (Number.isNaN(x)) {
    return "Number NaN";
  }
  if (isNaN(x)) {
    return "NaN";
  }
}

console.log(typeOfNaN("100F"));
// Expected output: "NaN"

console.log(typeOfNaN(NaN));
// Expected output: "Number NaN"
```

## Syntax

```js-nolint
Number.isNaN(value)
```

### Parameters

- `value`
  - : The value to be tested for [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).

### Return value

The boolean value `true` if the given value is a number with value [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md). Otherwise, `false`.

## Description

The function `Number.isNaN()` provides a convenient way to check for equality with `NaN`. Note that you cannot test for equality with `NaN` using either the [`==`](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) or [`===`](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md) operators, because unlike all other value comparisons in JavaScript, these evaluate to `false` whenever one operand is [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md), even if the other operand is also [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).

Since `x !== x` is only true for `NaN` among all possible JavaScript values, `Number.isNaN(x)` can also be replaced with a test for `x !== x`, despite the latter being less readable.

As opposed to the global [isNaN()](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md) function, the `Number.isNaN()` method doesn't force-convert the parameter to a number. This makes it safe to pass values that would normally convert to [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) but aren't actually the same value as [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md). This also means that only values of the Number type that are also [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) return `true`.

## Examples

### Using isNaN()

```js
Number.isNaN(NaN); // true
Number.isNaN(Number.NaN); // true
Number.isNaN(0 / 0); // true
Number.isNaN(37); // false
```

### Difference between Number.isNaN() and global isNaN()

`Number.isNaN()` doesn't attempt to convert the parameter to a number, so non-numbers always return `false`. The following are all `false`:

```js
Number.isNaN("NaN");
Number.isNaN(undefined);
Number.isNaN({});
Number.isNaN("blabla");
Number.isNaN(true);
Number.isNaN(null);
Number.isNaN("37");
Number.isNaN("37.37");
Number.isNaN("");
Number.isNaN(" ");
```

The global [isNaN()](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md) coerces its parameter to a number:

```js
isNaN("NaN"); // true
isNaN(undefined); // true
isNaN({}); // true
isNaN("blabla"); // true
isNaN(true); // false, this is coerced to 1
isNaN(null); // false, this is coerced to 0
isNaN("37"); // false, this is coerced to 37
isNaN("37.37"); // false, this is coerced to 37.37
isNaN(""); // false, this is coerced to 0
isNaN(" "); // false, this is coerced to 0
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isNaN)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isNaN)

## See also

- [Polyfill of `Number.isNaN` in `core-js`](https://github.com/zloirock/core-js#ecmascript-number)
- [es-shims polyfill of `Number.isNaN`](https://www.npmjs.com/package/number.isnan)
- [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)
- [isNaN()](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md)
