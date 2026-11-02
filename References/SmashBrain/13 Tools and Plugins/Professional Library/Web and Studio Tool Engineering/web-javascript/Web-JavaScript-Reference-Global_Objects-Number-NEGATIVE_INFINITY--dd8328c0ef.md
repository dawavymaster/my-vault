---
title: MDN — Number.NEGATIVE_INFINITY
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/NEGATIVE_INFINITY
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b4d5f6bf369ec8008c9d4b59e528fab07bb339ba336681a556c143a001f4834f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — Number.NEGATIVE_INFINITY

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Number.POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md) · [isFinite()](Web-JavaScript-Reference-Global_Objects-isFinite--c90533ec00.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/NEGATIVE_INFINITY) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/negative_infinity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/negative_infinity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-data-property`
- browser-compat: `javascript.builtins.Number.NEGATIVE_INFINITY`

## Reference text

The **`Number.NEGATIVE_INFINITY`** static data property represents the negative Infinity value.

[MDN InteractiveExample — JavaScript Demo: Number.NEGATIVE_INFINITY](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/NEGATIVE_INFINITY)

```js interactive-example
function checkNumber(smallNumber) {
  if (smallNumber === Number.NEGATIVE_INFINITY) {
    return "Process number as -Infinity";
  }
  return smallNumber;
}

console.log(checkNumber(-Number.MAX_VALUE));
// Expected output: -1.7976931348623157e+308

console.log(checkNumber(-Number.MAX_VALUE * 2));
// Expected output: "Process number as -Infinity"
```

## Value

The same as the negative value of the global [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) property.

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/NEGATIVE_INFINITY)

## Description

The `Number.NEGATIVE_INFINITY` value behaves slightly differently than mathematical infinity:

- Any positive value, including [POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md), multiplied by `NEGATIVE_INFINITY` is `NEGATIVE_INFINITY`.
- Any negative value, including `NEGATIVE_INFINITY`, multiplied by `NEGATIVE_INFINITY` is [POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md).
- Any positive value divided by `NEGATIVE_INFINITY` is [negative zero](https://en.wikipedia.org/wiki/Signed_zero) (as defined in [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754)).
- Any negative value divided by `NEGATIVE_INFINITY` is [positive zero](https://en.wikipedia.org/wiki/Signed_zero) (as defined in [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754)).
- Zero multiplied by `NEGATIVE_INFINITY` is [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).
- [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) multiplied by `NEGATIVE_INFINITY` is [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).
- `NEGATIVE_INFINITY`, divided by any negative value except `NEGATIVE_INFINITY`, is [POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md).
- `NEGATIVE_INFINITY`, divided by any positive value except [POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md), is `NEGATIVE_INFINITY`.
- `NEGATIVE_INFINITY`, divided by either `NEGATIVE_INFINITY` or [POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md), is [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).
- `x > Number.NEGATIVE_INFINITY` is true for any number _x_ that isn't `NEGATIVE_INFINITY`.

You might use the `Number.NEGATIVE_INFINITY` property to indicate an error condition that returns a finite number in case of success. Note, however, that [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) would be more appropriate in such a case.

Because `NEGATIVE_INFINITY` is a static property of [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), you always use it as `Number.NEGATIVE_INFINITY`, rather than as a property of a number value.

## Examples

### Using NEGATIVE_INFINITY

In the following example, the variable `smallNumber` is assigned a value that is smaller than the minimum value. When the [if](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/if///else) statement executes, `smallNumber` has the value `-Infinity`, so `smallNumber` is set to a more manageable value before continuing.

```js
let smallNumber = -Number.MAX_VALUE * 2;

if (smallNumber === Number.NEGATIVE_INFINITY) {
  smallNumber = returnFinite();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/NEGATIVE_INFINITY)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/NEGATIVE_INFINITY)

## See also

- [Number.POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md)
- [Number.isFinite()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isFinite)
- [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity)
- [isFinite()](Web-JavaScript-Reference-Global_Objects-isFinite--c90533ec00.md)
