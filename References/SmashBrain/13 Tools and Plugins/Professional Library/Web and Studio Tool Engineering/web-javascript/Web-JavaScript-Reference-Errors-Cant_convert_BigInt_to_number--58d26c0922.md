---
title: 'MDN — TypeError: can''t convert BigInt to number'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_convert_BigInt_to_number
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cc606524036bb0576f7e02358db321aaa9561b24ac144331c5c975b686cdb870
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — TypeError: can't convert BigInt to number

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [Unsigned right shift (>>>)](Web-JavaScript-Reference-Operators-Unsigned_right_shift--7be33acab6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_convert_BigInt_to_number) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_convert_bigint_to_number/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_convert_bigint_to_number/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "can't convert BigInt to number" occurs when an arithmetic operation involves a mix of [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) and [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) values.

## Message

```plain
TypeError: Cannot convert a BigInt value to a number (V8-based)
TypeError: Cannot mix BigInt and other types, use explicit conversions (V8-based)
TypeError: BigInts have no unsigned right shift, use >> instead (V8-based)
TypeError: can't convert BigInt to number (Firefox)
TypeError: Conversion from 'BigInt' to 'number' is not allowed. (Safari)
TypeError: Invalid mix of BigInt and other type in addition/multiplication/…. (Safari)
TypeError: BigInt does not support >>> operator (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

## What went wrong?

The two sides of an arithmetic operator must both be BigInts or both not. If an operation involves a mix of BigInts and numbers, it's ambiguous whether the result should be a BigInt or number, since there may be loss of precision in both cases.

The error also happens when a BigInt is implicitly converted to a number via the [number coercion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) process. For example, if a BigInt is passed to a built-in method that expects a number.

The error can also happen if the [unsigned right shift operator (`>>>`)](Web-JavaScript-Reference-Operators-Unsigned_right_shift--7be33acab6.md) is used between two BigInts. In Firefox, the message is the same: "can't convert BigInt to number".

## Examples

### Mixing numbers and BigInts in operations

```js example-bad
const sum = 1n + 1;
// TypeError: can't convert BigInt to number
```

Instead, explicitly coerce one side to a BigInt or number.

```js example-good
const sum = 1n + BigInt(1);
const sum2 = Number(1n) + 1;
```

### Using unsigned right shift on BigInts

```js example-bad
const a = 4n >>> 2n;
// TypeError: can't convert BigInt to number
```

Use normal right shift instead.

```js example-good
const a = 4n >> 2n;
```

## See also

- [`BigInt`](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md)
