---
title: MDN — Object() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/Object
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5f6fed8e7fc8d865f4241c8da6c477056b795196531880a0d77d30936eda2d06
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 311
---

# MDN — Object() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [BigInt() constructor](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Symbol() constructor](Web-JavaScript-Reference-Global_Objects-Symbol-Symbol--8747605646.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/Object) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/object/object/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/object/object/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Object.Object`

## Reference text

The **`Object()`** constructor turns the input into an object. Its behavior depends on the input's type.

## Syntax

```js-nolint
new Object()
new Object(value)

Object()
Object(value)
```

> [!NOTE]
> `Object()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md), but sometimes with different effects. See [Return value](#return_value).

### Parameters

- `value` *[optional]*
  - : Any value.

### Return value

When the `Object()` constructor itself is called or constructed, its return value is an object:

- If the value is [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) or [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md), it creates and returns an empty object.
- If the value is an object already, it returns the value.
- Otherwise, it returns an object of a type that corresponds to the given value. For example, passing a [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) primitive returns a `BigInt` wrapper object.

When `Object()` is constructed but [`new.target`](Web-JavaScript-Reference-Operators-new-target--1e1d9b15d5.md) is not the `Object` constructor itself, the behavior is slightly different — it initializes a new object with `new.target.prototype` as its prototype. Any argument value is ignored. This may happen, for example, when `Object()` is implicitly called via [`super()`](Web-JavaScript-Reference-Operators-super--6affcd72ae.md) in the constructor of a class that [extends `Object`](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md). In this case, even if you pass a number to `super()`, the `this` value inside the constructor does not become a [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) instance.

## Examples

### Creating a new Object

```js
const o = new Object();
o.foo = 42;

console.log(o);
// { foo: 42 }
```

### Using Object given undefined and null types

The following examples store an empty `Object` object in `o`:

```js
const o = new Object();
```

```js
const o = new Object(undefined);
```

```js
const o = new Object(null);
```

### Obtaining wrapper objects for BigInt and Symbol

The [BigInt()](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) and [Symbol()](Web-JavaScript-Reference-Global_Objects-Symbol-Symbol--8747605646.md) constructors throw an error when called with `new`, to prevent the common mistake of creating a wrapper object instead of the primitive value. The only way to create a wrapper object for these types is to call `Object()` with them:

```js
const numberObj = new Number(1);
console.log(typeof numberObj); // "object"

const bigintObj = Object(1n);
console.log(typeof bigintObj); // "object"

const symbolObj = Object(Symbol("foo"));
console.log(typeof symbolObj); // "object"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/Object)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/Object)

## See also

- [Object initializer](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md)
