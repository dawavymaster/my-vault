---
title: MDN — Number.POSITIVE_INFINITY
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/POSITIVE_INFINITY
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dcd15ffc865d0e87655e5794d0fdbaaa40299af4cf8552d35cd8fb3eb979563d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — Number.POSITIVE_INFINITY

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Number.NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md) · [isFinite()](Web-JavaScript-Reference-Global_Objects-isFinite--c90533ec00.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/POSITIVE_INFINITY) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/positive_infinity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/positive_infinity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-data-property`
- browser-compat: `javascript.builtins.Number.POSITIVE_INFINITY`

## Reference text

The **`Number.POSITIVE_INFINITY`** static data property represents the positive Infinity value.

[MDN InteractiveExample — JavaScript Demo: Number.POSITIVE_INFINITY](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/POSITIVE_INFINITY)

```js interactive-example
function checkNumber(bigNumber) {
  if (bigNumber === Number.POSITIVE_INFINITY) {
    return "Process number as Infinity";
  }
  return bigNumber;
}

console.log(checkNumber(Number.MAX_VALUE));
// Expected output: 1.7976931348623157e+308

console.log(checkNumber(Number.MAX_VALUE * 2));
// Expected output: "Process number as Infinity"
```

## Value

The same as the value of the global [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) property.

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/POSITIVE_INFINITY)

## Description

The `Number.POSITIVE_INFINITY` value behaves slightly differently than mathematical infinity:

- Any positive value, including `POSITIVE_INFINITY`, multiplied by `POSITIVE_INFINITY` is `POSITIVE_INFINITY`.
- Any negative value, including [NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md), multiplied by `POSITIVE_INFINITY` is [NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md).
- Any positive number divided by `POSITIVE_INFINITY` is [positive zero](https://en.wikipedia.org/wiki/Signed_zero) (as defined in [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754)).
- Any negative number divided by `POSITIVE_INFINITY` is [negative zero](https://en.wikipedia.org/wiki/Signed_zero) (as defined in [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754).
- Zero multiplied by `POSITIVE_INFINITY` is [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).
- [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) multiplied by `POSITIVE_INFINITY` is [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).
- `POSITIVE_INFINITY`, divided by any negative value except [NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md), is [NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md).
- `POSITIVE_INFINITY`, divided by any positive value except `POSITIVE_INFINITY`, is `POSITIVE_INFINITY`.
- `POSITIVE_INFINITY`, divided by either [NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md) or `POSITIVE_INFINITY`, is [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).
- `Number.POSITIVE_INFINITY > x` is true for any number _x_ that isn't `POSITIVE_INFINITY`.

You might use the `Number.POSITIVE_INFINITY` property to indicate an error condition that returns a finite number in case of success. Note, however, that [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) would be more appropriate in such a case.

Because `POSITIVE_INFINITY` is a static property of [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), you always use it as `Number.POSITIVE_INFINITY`, rather than as a property of a number value.

## Examples

### Using POSITIVE_INFINITY

In the following example, the variable `bigNumber` is assigned a value that is larger than the maximum value. When the [if](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/if///else) statement executes, `bigNumber` has the value `Infinity`, so `bigNumber` is set to a more manageable value before continuing.

```js
let bigNumber = Number.MAX_VALUE * 2;

if (bigNumber === Number.POSITIVE_INFINITY) {
  bigNumber = returnFinite();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/POSITIVE_INFINITY)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/POSITIVE_INFINITY)

## See also

- [Number.NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md)
- [Number.isFinite()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isFinite)
- [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity)
- [isFinite()](Web-JavaScript-Reference-Global_Objects-isFinite--c90533ec00.md)
