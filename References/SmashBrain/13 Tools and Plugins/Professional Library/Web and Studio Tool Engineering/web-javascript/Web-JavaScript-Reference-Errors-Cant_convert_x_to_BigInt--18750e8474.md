---
title: 'MDN — TypeError: can''t convert x to BigInt'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_convert_x_to_BigInt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92c354af28afa824b396403d8c7a0bfcd429380478bb2ccf58af553795564c96
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
---

# MDN — TypeError: can't convert x to BigInt

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [BigInt() constructor](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) · [BigInt.asIntN()](Web-JavaScript-Reference-Global_Objects-BigInt-asIntN--361c734dba.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number() constructor](Web-JavaScript-Reference-Global_Objects-Number-Number--c3be1c7ce0.md) · [String() constructor](Web-JavaScript-Reference-Global_Objects-String-String--54b791b6b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_convert_x_to_BigInt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_convert_x_to_bigint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_convert_x_to_bigint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "x can't be converted to BigInt" occurs when attempting to convert a [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md), [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md), or [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) value to a [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md), or if an operation expecting a BigInt parameter receives a number.

## Message

```plain
TypeError: Cannot convert null to a BigInt (V8-based)
TypeError: can't convert null to BigInt (Firefox)
TypeError: Invalid argument type in ToBigInt operation (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

## What went wrong?

When using the [`BigInt()`](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) function to convert a value to a BigInt, the value would first be converted to a primitive. Then, if it's not one of BigInt, string, number, and boolean, the error is thrown.

Some operations, like [`BigInt.asIntN`](Web-JavaScript-Reference-Global_Objects-BigInt-asIntN--361c734dba.md), require the parameter to be a BigInt. Passing in a number in this case will also throw this error.

## Examples

### Using BigInt() on invalid values

```js example-bad
const a = BigInt(null);
// TypeError: can't convert null to BigInt
const b = BigInt(undefined);
// TypeError: can't convert undefined to BigInt
const c = BigInt(Symbol("1"));
// TypeError: can't convert Symbol("1") to BigInt
```

```js example-good
const a = BigInt(1);
const b = BigInt(true);
const c = BigInt("1");
const d = BigInt(Symbol("1").description);
```

> [!NOTE]
> Simply coercing the value to a string or number using [`String()`](Web-JavaScript-Reference-Global_Objects-String-String--54b791b6b5.md) or [`Number()`](Web-JavaScript-Reference-Global_Objects-Number-Number--c3be1c7ce0.md) before passing it to `BigInt()` is usually not sufficient to avoid all errors. If the string is not a valid integer number string, a [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_BigInt_syntax) is thrown; if the number is not an integer (most notably, [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)), a [RangeError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_be_converted_to_BigInt_because_it_isnt_an_integer) is thrown. If the range of input is unknown, properly validate it before using `BigInt()`.

### Passing a number to a function expecting a BigInt

```js example-bad
const a = BigInt.asIntN(4, 8);
// TypeError: can't convert 8 to BigInt
const b = new BigInt64Array(3).fill(3);
// TypeError: can't convert 3 to BigInt
```

```js example-good
const a = BigInt.asIntN(4, 8n);
const b = new BigInt64Array(3).fill(3n);
```

## See also

- [`BigInt()` constructor](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md)
