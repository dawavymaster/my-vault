---
title: MDN — Symbol.prototype.toString()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/toString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3366bd648cacc3b312283c109eda2be11a35da6a3f6c61057822eb5197cfeccd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
---

# MDN — Symbol.prototype.toString()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [String() constructor](Web-JavaScript-Reference-Global_Objects-String-String--54b791b6b5.md) · [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/toString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/tostring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/tostring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Symbol.toString`

## Reference text

The **`toString()`** method of [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) values returns a string representing this symbol value.

[MDN InteractiveExample — JavaScript Demo: Symbol.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/toString)

```js interactive-example
console.log(Symbol("desc").toString());
// Expected output: "Symbol(desc)"

console.log(Symbol.iterator.toString());
// Expected output: "Symbol(Symbol.iterator)

console.log(Symbol.for("foo").toString());
// Expected output: "Symbol(foo)"

// console.log(Symbol('foo') + 'bar');
// Expected output: Error: Can't convert symbol to string
```

## Syntax

```js-nolint
toString()
```

### Parameters

None.

### Return value

A string representing the specified symbol value.

## Description

The [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) object overrides the `toString` method of [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md); it does not inherit
[Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString). For `Symbol` values, the `toString` method returns a descriptive string in the form `"Symbol(description)"`, where `description` is the symbol's [description](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/description).

The `toString()` method requires its `this` value to be a `Symbol` primitive or wrapper object. It throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) for other `this` values without attempting to coerce them to symbol values.

Because `Symbol` has a [`[Symbol.toPrimitive]()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/Symbol.toPrimitive) method, that method always takes priority over `toString()` when a `Symbol` object is [coerced to a string](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md). However, because `Symbol.prototype[Symbol.toPrimitive]()` returns a symbol primitive, and symbol primitives throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) when implicitly converted to a string, the `toString()` method is never implicitly called by the language. To stringify a symbol, you must explicitly call its `toString()` method or use the [`String()`](Web-JavaScript-Reference-Global_Objects-String-String--54b791b6b5.md) function.

## Examples

### Using toString()

```js
Symbol("desc").toString(); // "Symbol(desc)"

// well-known symbols
Symbol.iterator.toString(); // "Symbol(Symbol.iterator)"

// global symbols
Symbol.for("foo").toString(); // "Symbol(foo)"
```

### Implicitly calling toString()

The only way to make JavaScript implicitly call `toString()` instead of [`[Symbol.toPrimitive]()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/Symbol.toPrimitive) on a symbol wrapper object is by [deleting](Web-JavaScript-Reference-Operators-delete--952c51b794.md) the `[Symbol.toPrimitive]()` method first.

> [!WARNING]
> You should not do this in practice. Never mutate built-in objects unless you know exactly what you're doing.

```js
delete Symbol.prototype[Symbol.toPrimitive];
console.log(`${Object(Symbol("foo"))}`); // "Symbol(foo)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/toString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/toString)

## See also

- [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString)
