---
title: MDN — BigInt() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt/BigInt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3151d2cf0adb067153efbad69831e03bcb72120a79fa3c9db7db64035c22b51
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
---

# MDN — BigInt() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [new](Web-JavaScript-Reference-Operators-new--d988be5629.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt/BigInt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/bigint/bigint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/bigint/bigint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.BigInt.BigInt`

## Reference text

The **`BigInt()`** function returns primitive values of type BigInt.

## Syntax

```js-nolint
BigInt(value)
```

> [!NOTE]
> `BigInt()` can only be called without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Attempting to construct it with `new` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

### Parameters

- `value`
  - : The value to be converted to a BigInt value. It may be a string, an integer, a boolean, or another `BigInt`.

### Return value

A [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) value. Number values must be integers and are converted to BigInts. The boolean value `true` becomes `1n`, and `false` becomes `0n`. Strings are parsed as if they are source text for integer literals, which means they can have leading and trailing whitespaces and can be prefixed with `0b`, `0o`, or `0x`.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the parameter is a non-integral number.
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown in one of the following cases:
    - The parameter cannot be converted to a primitive.
    - After conversion to a primitive, the result is [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md), [null](Web-JavaScript-Reference-Operators-null--50da0e10c7.md), or [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md).
- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Thrown if the parameter is a string that cannot be parsed as a `BigInt`.

## Examples

### Using BigInt() to convert a number to a BigInt

`BigInt()` is the only case where a number can be converted to a BigInt without throwing, because it's very explicit. However, only integers are allowed.

```js
BigInt(123); // 123n
BigInt(123.3); // RangeError: The number 123.3 cannot be converted to a BigInt because it is not an integer
```

### Using string values

```js
BigInt("123"); // 123n
BigInt("0b10101"); // 21n, which is 10101 in binary
BigInt("0o123"); // 83n, which is 123 in octal
BigInt("0x123"); // 291n, which is 123 in hexadecimal
BigInt("  123  "); // 123n, leading and trailing whitespaces are allowed
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt/BigInt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt/BigInt)

## See also

- [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md)
