---
title: MDN — Intl.NumberFormat.prototype.formatRange()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d5ebf1b1f03846c68365e2f63903c0ef740067ea6cf83eb37da7b26f02540c51
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
---

# MDN — Intl.NumberFormat.prototype.formatRange()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/numberformat/formatrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/numberformat/formatrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.NumberFormat.formatRange`

## Reference text

The **`formatRange()`** method of [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) instances formats a range of numbers according to the locale and formatting options of this `Intl.NumberFormat` object.

## Syntax

```js-nolint
formatRange(startRange, endRange)
```

### Parameters

- `startRange`
  - : A [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md), or string, to format. Strings are parsed in the same way as in [number conversion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), except that `formatRange()` will use the exact value that the string represents, avoiding loss of precision during implicitly conversion to a number.
- `endRange`
  - : A [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md), or string, to format.

### Return value

A string representing the given range of numbers formatted according to the locale and formatting options of this [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) object. If the start and end values are formatted to the same string, the output will only contain a single value, possibly prefixed with an "approximately equals" symbol (e.g., "~$3"). The insertion of this symbol only depends on the locale settings, and is inserted even when `startRange === endRange`.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if either `startRange` or `endRange` is `NaN` or an inconvertible string.
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if either `startRange` or `endRange` is undefined.

## Description

The `formatRange` getter function formats a range of numbers into a string according to the locale and formatting options of this [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) object from which it is called.

## Examples

### Using formatRange

Use the `formatRange` getter function for formatting a range of currency values:

```js
const nf = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 0,
});

console.log(nf.formatRange(3, 5)); // "$3 – $5"

// Note: the "approximately equals" symbol is added if
// startRange and endRange round to the same values.
console.log(nf.formatRange(2.9, 3.1)); // "~$3"
```

```js
const nf = new Intl.NumberFormat("es-ES", {
  style: "currency",
  currency: "EUR",
  maximumFractionDigits: 0,
});

console.log(nf.formatRange(3, 5)); // "3-5 €"
console.log(nf.formatRange(2.9, 3.1)); // "~3 €"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatRange)

## See also

- [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md)
- [Number.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/prototype/toLocaleString)
