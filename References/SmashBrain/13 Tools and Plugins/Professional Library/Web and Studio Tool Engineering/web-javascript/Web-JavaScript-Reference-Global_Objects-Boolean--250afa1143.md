---
title: MDN — Boolean
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 648cce26ca0908fe98384d2701050670e65ca8f58fdb3e954fcf2a26bfd46013
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 908
---

# MDN — Boolean

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Array.isArray()](Web-JavaScript-Reference-Global_Objects-Array-isArray--50c221d0ad.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Boolean() constructor](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/boolean/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/boolean/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Boolean`

## Reference text

**`Boolean`** values can be one of two values: `true` or `false`, representing the truth value of a logical proposition.

## Description

Boolean values are typically produced by [relational operators](Web-JavaScript-Reference-Operators--acb6be4d83.md), [equality operators](Web-JavaScript-Reference-Operators--acb6be4d83.md), and [logical NOT (`!`)](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md). They can also be produced by functions that represent conditions, such as [Array.isArray()](Web-JavaScript-Reference-Global_Objects-Array-isArray--50c221d0ad.md). Note that [binary logical operators](Web-JavaScript-Reference-Operators--acb6be4d83.md) such as `&&` and `||` return the values of the operands, which may or may not be boolean values.

Boolean values are typically used in conditional testing, such as the condition for [if...else](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/if///else) and [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md) statements, the [conditional operator](Web-JavaScript-Reference-Operators-Conditional_operator--18bfd5f743.md) (`? :`), or the predicate return value of [Array.prototype.filter()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/filter).

You would rarely need to explicitly convert something to a boolean value, as JavaScript does this automatically in boolean contexts, so you can use any value as if it's a boolean, based on its [truthiness](#boolean_coercion). You are also encouraged to use `if (condition)` and `if (!condition)` instead of `if (condition === true)` or `if (condition === false)` in your own code so you can take advantage of this convention. However, making sure that values representing conditions are always booleans can help clarify the intent of your code.

```js
// Do this:
// This always returns a boolean value
const isObject = (obj) => !!obj && typeof obj === "object";

// Or this:
const isObject = (obj) => Boolean(obj) && typeof obj === "object";

// Or this:
const isObject = (obj) => obj !== null && typeof obj === "object";

// Instead of this:
// This may return falsy values that are not equal to false
const isObject = (obj) => obj && typeof obj === "object";
```

### Boolean primitives and Boolean objects

For converting non-boolean values to boolean, use `Boolean` as a function or use the [double NOT](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md) operator. Do not use the `Boolean()` constructor with `new`.

```js example-good
const good = Boolean(expression);
const good2 = !!expression;
```

```js example-bad
const bad = new Boolean(expression); // don't use this!
```

This is because _all_ objects, including a `Boolean` object whose wrapped value is `false`, are [truthy](https://developer.mozilla.org/en-US/docs/Glossary/truthy) and evaluate to `true` in places such as conditional statements. (See also the [boolean coercion](#boolean_coercion) section below.)

```js
if (new Boolean(true)) {
  console.log("This log is printed.");
}

if (new Boolean(false)) {
  console.log("This log is ALSO printed.");
}

const myFalse = new Boolean(false); // myFalse is a Boolean object (not the primitive value false)
const g = Boolean(myFalse); // g is true
const myString = new String("Hello"); // myString is a String object
const s = Boolean(myString); // s is true
```

> [!WARNING]
> You should rarely find yourself using `Boolean` as a constructor.

### Boolean coercion

Many built-in operations that expect booleans first coerce their arguments to booleans. [The operation](https://tc39.es/ecma262/multipage/abstract-operations.html#sec-toboolean) can be summarized as follows:

- Booleans are returned as-is.
- [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) turns into `false`.
- [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) turns into `false`.
- `0`, `-0`, and `NaN` turn into `false`; other numbers turn into `true`.
- `0n` turns into `false`; other [BigInts](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) turn into `true`.
- The empty string `""` turns into `false`; other strings turn into `true`.
- [Symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) turn into `true`.
- All objects become `true`.

> [!NOTE]
> A legacy behavior makes [`document.all`](https://developer.mozilla.org/en-US/docs/Web/API/Document/all) return `false` when used as a boolean, despite it being an object. This property is legacy and non-standard and should not be used.

> [!NOTE]
> Unlike other type conversions like [string coercion](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) or [number coercion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), boolean coercion does not attempt to [convert objects to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) by calling user methods.

In other words, there are only a handful of values that get coerced to `false` — these are called [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) values. All other values are called [truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy) values. A value's truthiness is important when used with logical operators, conditional statements, or any boolean context.

There are two ways to achieve the same effect in JavaScript.

- [Double NOT](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md): `!!x` negates `x` twice, which converts `x` to a boolean using the same algorithm as above.
- The [`Boolean()`](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md) function: `Boolean(x)` uses the same algorithm as above to convert `x`.

Note that truthiness is not the same as being [loosely equal](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) to `true` or `false`.

```js
if ([]) {
  console.log("[] is truthy");
}
if ([] == false) {
  console.log("[] == false");
}
// [] is truthy
// [] == false
```

`[]` is truthy, but it's also loosely equal to `false`. It's truthy, because all objects are truthy. However, when comparing with `false`, which is a primitive, `[]` is also converted to a primitive, which is `""` via [Array.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/toString). Comparing strings and booleans results in both being [converted to numbers](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), and they both become `0`, so `[] == false` is `true`. In general, falsiness and `== false` differ in the following cases:

- `NaN`, `undefined`, and `null` are falsy but not loosely equal to `false`.
- `"0"` (and other string literals that are not `""` but [get coerced to 0](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)) is truthy but loosely equal to `false`.
- Objects are always truthy, but their primitive representation may be loosely equal to `false`.

Truthy values are even more unlikely to be loosely equal to `true`. All values are either truthy or falsy, but most values are loosely equal to neither `true` nor `false`.

## Constructor

- [Boolean()](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md)
  - : Creates `Boolean` objects. When called as a function, it returns primitive values of type Boolean.

## Instance properties

These properties are defined on `Boolean.prototype` and shared by all `Boolean` instances.

- [Boolean.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Boolean` instances, the initial value is the [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md) constructor.

## Instance methods

- [Boolean.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/prototype/toString)
  - : Returns a string of either `true` or `false` depending upon the value of the object. Overrides the [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString) method.
- [Boolean.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/prototype/valueOf)
  - : Returns the primitive value of the `Boolean` object. Overrides the [Object.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/valueOf) method.

## Examples

### Creating false values

```js
const bNoParam = Boolean();
const bZero = Boolean(0);
const bNull = Boolean(null);
const bEmptyString = Boolean("");
const bfalse = Boolean(false);
```

### Creating true values

```js
const btrue = Boolean(true);
const btrueString = Boolean("true");
const bfalseString = Boolean("false");
const bSuLin = Boolean("Su Lin");
const bArrayProto = Boolean([]);
const bObjProto = Boolean({});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean)

## See also

- [Boolean](https://developer.mozilla.org/en-US/docs/Glossary/Boolean)
- [Boolean primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
- [Boolean data type](https://en.wikipedia.org/wiki/Boolean_data_type) on Wikipedia
