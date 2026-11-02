---
title: MDN — Intl.NumberFormat.prototype.format()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/format
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad16d638d90b51e816a157dd215d550d86b9e2aa2ba77bc007646972c5e7f2c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 407
---

# MDN — Intl.NumberFormat.prototype.format()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) · [Intl.NumberFormat() constructor](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-NumberF--505bd90db0.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/format) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/numberformat/format/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/numberformat/format/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.NumberFormat.format`

## Reference text

The **`format()`** method of [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) instances formats a number according to the [locale and formatting options](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-NumberF--505bd90db0.md) of this `Intl.NumberFormat` object.

[MDN InteractiveExample — JavaScript Demo: Intl.NumberFormat.prototype.format()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/format)

```js interactive-example
const amount = 654321.987;

const options1 = { style: "currency", currency: "RUB" };
const numberFormat1 = new Intl.NumberFormat("ru-RU", options1);

console.log(numberFormat1.format(amount));
// Expected output: "654 321,99 ₽"

const options2 = { style: "currency", currency: "USD" };
const numberFormat2 = new Intl.NumberFormat("en-US", options2);

console.log(numberFormat2.format(amount));
// Expected output: "$654,321.99"
```

## Syntax

```js-nolint
format(number)
```

### Parameters

- `number`
  - : A [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md), or string, to format. Strings are parsed in the same way as in [number conversion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), except that `format()` will use the exact value that the string represents, avoiding loss of precision during implicitly conversion to a number.

> [!NOTE]
> Older versions of the specification parsed strings as a [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md).
> Check the compatibility table for your browser.

### Return value

A string representing the given `number` formatted according to the locale and formatting options of this [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) object.

> [!NOTE]
> Most of the time, the formatting returned by `format()` is consistent. However, the output may vary between implementations, even within the same locale — output variations are by design and allowed by the specification. It may also not be what you expect. For example, the string may use non-breaking spaces or be surrounded by bidirectional control characters. You should not compare the results of `format()` to hardcoded constants.

## Description

[Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) values in JavaScript suffer from loss of precision if they are too big or too small, making the text representation inaccurate.
If you are performing calculations with integers larger than [Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md) you should use a [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) instead, which will format correctly:

```js
new Intl.NumberFormat("en-US").format(1234567891234567891); // 1,234,567,891,234,568,000
new Intl.NumberFormat("en-US").format(1234567891234567891n); // 1,234,567,891,234,567,891
```

You can also pass through very large strings to be formatted as an arbitrary-precision decimal string (if you're performing calculations on the data you will still need to work with `BigInt`):

```js
new Intl.NumberFormat("en-US").format("1234567891234567891"); // 1,234,567,891,234,567,891
```

## Examples

### Using format

Use the `format` getter function for formatting a single currency value.
The code below shows how to format the roubles currency for a Russian locale:

```js
const options = { style: "currency", currency: "RUB" };
const numberFormat = new Intl.NumberFormat("ru-RU", options);
console.log(numberFormat.format(654321.987));
// "654 321,99 ₽"
```

### Using format with map

Use the `format` getter function for formatting all numbers in an array.
Note that the function is bound to the [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md) from which it was obtained, so it can be passed directly to [Array.prototype.map](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/map).
This is considered a historical artifact, as part of a convention which is no longer followed for new features, but is preserved to maintain compatibility with existing programs.

```js
const a = [123456.789, 987654.321, 456789.123];
const numberFormat = new Intl.NumberFormat("es-ES");
const formatted = a.map((n) => numberFormat.format(n));
console.log(formatted.join("; "));
// "123.456,789; 987.654,321; 456.789,123"
```

### Using format with a string

Using a string we can specify numbers that are larger than [Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md) without losing precision.

```js
const numberFormat = new Intl.NumberFormat("en-US");

// Here the value is converted to a Number
console.log(numberFormat.format(987654321987654321));
// 987,654,321,987,654,300

// Here we use a string and don't lose precision
console.log(numberFormat.format("987654321987654321"));
// 987,654,321,987,654,321
```

We can also use the general "E" exponent syntax for decimal strings: `#.#E#`.
The code below creates a [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md), coerces it to a string with the suffix `E-6`, and then formats it.

```js
const numberFormat = new Intl.NumberFormat("en-US");
const bigNum = 1000000000000000110000n;
console.log(numberFormat.format(bigNum));
// "1,000,000,000,000,000,110,000"

// Format as a string using the `E` syntax:
console.log(numberFormat.format(`${bigNum}E-6`));
// "1,000,000,000,000,000.11"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/format)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/format)

## See also

- [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md)
- [Number.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/prototype/toLocaleString)
