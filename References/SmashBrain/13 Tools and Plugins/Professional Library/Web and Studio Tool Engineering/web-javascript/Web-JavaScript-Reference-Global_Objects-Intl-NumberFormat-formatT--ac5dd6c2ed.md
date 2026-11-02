---
title: MDN — Intl.NumberFormat.prototype.formatToParts()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatToParts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 752eb066efa431b047411a4cbe0e8dfad6712eec89da1fbd5f6498fd0f31d84b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 552
---

# MDN — Intl.NumberFormat.prototype.formatToParts()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) · [Intl.NumberFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-format--069aefd80a.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatToParts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/numberformat/formattoparts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/numberformat/formattoparts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.NumberFormat.formatToParts`

## Reference text

The **`formatToParts()`** method of [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) instances returns an array of objects representing each part of the formatted string that would be returned by [format()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-format--069aefd80a.md). It is useful for building custom strings from the locale-specific tokens.

[MDN InteractiveExample — JavaScript Demo: Intl.NumberFormat.prototype.formatToParts()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatToParts)

```js interactive-example
const amount = 654321.987;
const options = { style: "currency", currency: "USD" };
const numberFormat = new Intl.NumberFormat("en-US", options);

const parts = numberFormat.formatToParts(amount);
const partValues = parts.map((p) => p.value);

console.log(partValues);
// Expected output: "["$", "654", ",", "321", ".", "99"]"
```

## Syntax

```js-nolint
formatToParts(number)
```

### Parameters

- `number`
  - : A [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md), or string, to format. Strings are parsed in the same way as in [number conversion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), except that `formatToParts()` will use the exact value that the string represents, avoiding loss of precision during implicitly conversion to a number.

### Return value

An [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects containing the formatted number in parts. Each object has two properties, `type` and `value`, each containing a string. The string concatenation of `value`, in the order provided, will result in the same string as [format()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-format--069aefd80a.md). The `type` may be one of the following:

- `literal`
  - : Any string that's a part of the format pattern; for example `" "`. Note that common tokens like the decimal separator or the plus/minus signs have their own token types.
- `integer`
  - : The integral part of the number, or a segment of it if using grouping (controlled by `options.useGrouping`).
- `group`
  - : The group separator string, such as `","`. Only present when using grouping (controlled by `options.useGrouping`).
- `decimal`
  - : The decimal separator string, such as `"."`. Only present when `fraction` is present.
- `fraction`
  - : The fractional part of the number.
- `compact`
  - : The compact exponent, such as `"M"` or `"thousands"`. Only present when `options.notation` is `"compact"`. The form (`"short"` or `"long"`) can be controlled via `options.compactDisplay`.
- `exponentSeparator`
  - : The exponent separator, such as `"E"`. Only present when `options.notation` is `"scientific"` or `"engineering"`.
- `exponentMinusSign`
  - : The exponent minus sign string, such as `"-"`. Only present when `options.notation` is `"scientific"` or `"engineering"` and the exponent is negative.
- `exponentInteger`
  - : The exponent's integer value. Only present when `options.notation` is `"scientific"` or `"engineering"`.
- `nan`
  - : A string representing [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md), such as `"NaN"`. This is the sole token representing the number itself when the number is `NaN`.
- `infinity`
  - : A string representing [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) or `-Infinity`, such as `"∞"`. This is the sole token representing the number itself when the number is `Infinity` or `-Infinity`.
- `plusSign`
  - : The plus sign, such as `"+"`.
- `minusSign`
  - : The minus sign, such as `"-"`.
- `percentSign`
  - : The percent sign, such as `"%"`. Only present when `options.style` is `"percent"`.
- `unit`
  - : The unit string, such as `"l"` or `"litres"`. Only present when `options.style` is `"unit"`. The form (`"short"`, `"narrow"`, or `"long"`) can be controlled via `options.unitDisplay`.
- `currency`
  - : The currency string, such as `"$"`, `"€"`, `"Dollar"`, or `"Euro"`. Only present when `options.style` is `"currency"`. The form (`"code"`, `"symbol"`, `"narrowSymbol"`, or `"name"`) can be controlled via `options.currencyDisplay`.
- `unknown`
  - : Reserved for any token that's not recognized as one of the above; should be rarely encountered.

## Examples

### Using formatToParts()

The `format()` method outputs localized, opaque strings that cannot be manipulated directly:

```js
const number = 3500;

const formatter = new Intl.NumberFormat("de-DE", {
  style: "currency",
  currency: "EUR",
});

formatter.format(number);
// "3.500,00 €"
```

However, in many user interfaces you may want to customize the formatting of this string, or interleave it with other texts. The `formatToParts()` method produces the same information in parts:

```js
formatter.formatToParts(number);

// return value:
[
  { type: "integer", value: "3" },
  { type: "group", value: "." },
  { type: "integer", value: "500" },
  { type: "decimal", value: "," },
  { type: "fraction", value: "00" },
  { type: "literal", value: " " },
  { type: "currency", value: "€" },
];
```

Now the information is available separately and it can be formatted and concatenated again in a customized way. For example by using [Array.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/map), [arrow functions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md), a [switch statement](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md), [template literals](Web-JavaScript-Reference-Template_literals--6996f824dc.md), and [Array.prototype.join()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/join), to insert additional markup for certain components.

```js
const numberString = formatter
  .formatToParts(number)
  .map(({ type, value }) => {
    switch (type) {
      case "currency":
        return `<strong>${value}</strong>`;
      default:
        return value;
    }
  })
  .join("");

console.log(numberString);
// "3.500,00 <strong>€</strong>"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatToParts)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/formatToParts)

## See also

- [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md)
- [Intl.NumberFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-format--069aefd80a.md)
