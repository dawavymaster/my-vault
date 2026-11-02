---
title: MDN — Intl.NumberFormat.prototype.formatRangeToParts()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatRangeToParts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c55155ec38627595306f038ea82a122dcf688f43c17a202db5c83f3d20ffe05a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 355
---

# MDN — Intl.NumberFormat.prototype.formatRangeToParts()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) · [Intl.NumberFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-format--069aefd80a.md) · [Intl.NumberFormat.prototype.formatRange()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-formatR--836783fc5f.md) · [Intl.NumberFormat.prototype.formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-formatT--ac5dd6c2ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatRangeToParts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/numberformat/formatrangetoparts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/numberformat/formatrangetoparts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.NumberFormat.formatRangeToParts`

## Reference text

The **`formatRangeToParts()`** method of [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) instances returns an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects containing the locale-specific tokens from which it is possible to build custom strings while preserving the locale-specific parts. This makes it possible to provide locale-aware custom formatting ranges of number strings.

## Syntax

```js-nolint
formatRangeToParts(startRange, endRange)
```

### Parameters

- `startRange`
  - : A [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md), or string, to format. Strings are parsed in the same way as in [number conversion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), except that `formatRangeToParts()` will use the exact value that the string represents, avoiding loss of precision during implicitly conversion to a number.
- `endRange`
  - : A [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md), or string, to format.

### Return value

An [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects containing the formatted range in parts. Each object has three properties, `type`, `value`, and `source`, each containing a string. The string concatenation of `value`, in the order provided, will result in the same string as [formatRange()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-formatR--836783fc5f.md). The `type` may have the same values as [formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-formatT--ac5dd6c2ed.md), or the additional value `"approximatelySign"` (see below). The `source` can be one of the following:

- `startRange`
  - : The token is a part of the start number.
- `endRange`
  - : The token is a part of the end number.
- `shared`
  - : The token is shared between the start and end; for example, the currency symbol. All literals that are part of the range pattern itself, such as the `"–"` separator, are also marked as `shared`.

If the start and end numbers are formatted to the same string, then the output has the same list of tokens as calling [formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-formatT--ac5dd6c2ed.md) on the start number, with all tokens marked as `source: "shared"`. In addition, the first token may be an "approximately equals" symbol (e.g., "~") with `type: "approximatelySign"`. The insertion of this symbol only depends on the locale settings, and is inserted even when `startRange === endRange`.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if either `startRange` or `endRange` is `NaN` or an inconvertible string.
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if either `startRange` or `endRange` is undefined.

## Examples

### Using formatRangeToParts()

The `formatRange()` method outputs localized, opaque strings that cannot be manipulated directly:

```js
const startRange = 3500;
const endRange = 9500;

const formatter = new Intl.NumberFormat("de-DE", {
  style: "currency",
  currency: "EUR",
});

console.log(formatter.formatRange(startRange, endRange));
// "3.500,00–9.500,00 €"
```

However, in many user interfaces you may want to customize the formatting of this string, or interleave it with other texts. The `formatRangeToParts()` method produces the same information in parts:

```js
console.log(formatter.formatRangeToParts(startRange, endRange));

// return value:
[
  { type: "integer", value: "3", source: "startRange" },
  { type: "group", value: ".", source: "startRange" },
  { type: "integer", value: "500", source: "startRange" },
  { type: "decimal", value: ",", source: "startRange" },
  { type: "fraction", value: "00", source: "startRange" },
  { type: "literal", value: "–", source: "shared" },
  { type: "integer", value: "9", source: "endRange" },
  { type: "group", value: ".", source: "endRange" },
  { type: "integer", value: "500", source: "endRange" },
  { type: "decimal", value: ",", source: "endRange" },
  { type: "fraction", value: "00", source: "endRange" },
  { type: "literal", value: " ", source: "shared" },
  { type: "currency", value: "€", source: "shared" },
];
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatRangeToParts)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatRangeToParts)

## See also

- [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md)
- [Intl.NumberFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-format--069aefd80a.md)
