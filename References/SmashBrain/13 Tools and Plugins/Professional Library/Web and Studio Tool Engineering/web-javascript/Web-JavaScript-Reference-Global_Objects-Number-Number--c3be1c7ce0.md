---
title: MDN — Number() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/Number
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f0ab4876b9fca74795b454623d8af25fb37a5a4a63dbad6c49304748a08fd61
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 231
---

# MDN — Number() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Number.isSafeInteger()](Web-JavaScript-Reference-Global_Objects-Number-isSafeInteger--8fbb09dbfa.md) · [new](Web-JavaScript-Reference-Operators-new--d988be5629.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/Number) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/number/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/number/number/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Number.Number`

## Reference text

The **`Number()`** constructor creates [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) objects. When called as a function, it returns primitive values of type Number.

## Syntax

```js-nolint
new Number(value)
Number(value)
```

> [!NOTE]
> `Number()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md), but with different effects. See [Return value](#return_value).

### Parameters

- `value`
  - : The numeric value of the object being created.

### Return value

When `Number()` is called as a function (without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md)), it returns `value` [coerced to a number primitive](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md). Specially, [BigInts](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) values are converted to numbers instead of throwing. If `value` is absent, it becomes `0`.

When `Number()` is called as a constructor (with `new`), it uses the coercion process above and returns a wrapping [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) object, which is **not** a primitive.

> [!WARNING]
> You should rarely find yourself using `Number` as a constructor.

## Examples

### Creating Number objects

```js
const a = new Number("123"); // a === 123 is false
const b = Number("123"); // b === 123 is true
a instanceof Number; // is true
b instanceof Number; // is false
typeof a; // "object"
typeof b; // "number"
```

### Using Number() to convert a BigInt to a number

`Number()` is the only case where a BigInt can be converted to a number without throwing, because it's very explicit.

```js example-bad
+1n; // TypeError: Cannot convert a BigInt value to a number
0 + 1n; // TypeError: Cannot mix BigInt and other types, use explicit conversions
```

```js example-good
Number(1n); // 1
```

Note that this may result in loss of precision, if the BigInt is too large to be [safely represented](Web-JavaScript-Reference-Global_Objects-Number-isSafeInteger--8fbb09dbfa.md).

```js
BigInt(Number(2n ** 54n + 1n)) === 2n ** 54n + 1n; // false
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/Number)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/Number)

## See also

- [Polyfill of modern `Number` behavior (with support binary and octal literals) in `core-js`](https://github.com/zloirock/core-js#ecmascript-number)
- [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)
- [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md)
- [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md)
