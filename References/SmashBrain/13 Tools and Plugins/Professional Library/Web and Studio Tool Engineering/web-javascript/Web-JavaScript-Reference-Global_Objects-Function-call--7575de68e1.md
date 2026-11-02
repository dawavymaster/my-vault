---
title: MDN — Function.prototype.call()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/call
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5beec087445020d70997fbb33a306aa925a443c01383b5f14eda9c62a49cfc8b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 587
---

# MDN — Function.prototype.call()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Advanced JavaScript objects](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects--9d504bb454.md) · [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) · [The arguments object](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) · [Function.prototype.apply()](Web-JavaScript-Reference-Global_Objects-Function-apply--d5cae233a8.md) · [Function.prototype.bind()](Web-JavaScript-Reference-Global_Objects-Function-bind--1308aa3bc0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/call) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/call/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/call/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Function.call`

## Reference text

The **`call()`** method of [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) instances calls this function with a given `this` value and arguments provided individually.

[MDN InteractiveExample — JavaScript Demo: Function.prototype.call()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/call)

```js interactive-example
function Product(name, price) {
  this.name = name;
  this.price = price;
}

function Food(name, price) {
  Product.call(this, name, price);
  this.category = "food";
}

console.log(new Food("cheese", 5).name);
// Expected output: "cheese"
```

## Syntax

```js-nolint
call(thisArg)
call(thisArg, arg1)
call(thisArg, arg1, arg2)
call(thisArg, arg1, arg2, /* …, */ argN)
```

### Parameters

- `thisArg`
  - : The value to use as `this` when calling `func`. If the function is not in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md), [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) and [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) will be replaced with the global object, and primitive values will be converted to objects.
- `arg1`, …, `argN` *[optional]*
  - : Arguments for the function.

### Return value

The result of calling the function with the specified `this` value and arguments.

## Description

> [!NOTE]
> This function is almost identical to [apply()](Web-JavaScript-Reference-Global_Objects-Function-apply--d5cae233a8.md), except that the function arguments are passed to `call()` individually as a list, while for `apply()` they are combined in one object, typically an array — for example, `func.call(this, "eat", "bananas")` vs. `func.apply(this, ["eat", "bananas"])`.

Normally, when calling a function, the value of [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md) inside the function is the object that the function was accessed on. With `call()`, you can assign an arbitrary value as `this` when calling an existing function, without first attaching the function to the object as a property. This allows you to use methods of one object as generic utility functions.

> [!WARNING]
> Do not use `call()` to chain constructors (for example, to implement inheritance). This invokes the constructor function as a plain function, which means [`new.target`](Web-JavaScript-Reference-Operators-new-target--1e1d9b15d5.md) is `undefined`, and classes throw an error because they can't be called without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Use [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md) or [`extends`](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) instead.

## Examples

### Using call() to invoke a function and specifying the this value

In the example below, when we call `greet`, the value of `this` will be bound to object `obj`, even when `greet` is not a method of `obj`.

```js
function greet() {
  console.log(this.animal, "typically sleep between", this.sleepDuration);
}

const obj = {
  animal: "cats",
  sleepDuration: "12 and 16 hours",
};

greet.call(obj); // cats typically sleep between 12 and 16 hours
```

### Using call() to invoke a function without specifying the first argument

If the first `thisArg` parameter is omitted, it defaults to `undefined`. In non-strict mode, the `this` value is then substituted with [globalThis](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md) (which is akin to the global object).

```js
globalThis.globProp = "foo";

function display() {
  console.log(`globProp value is ${this.globProp}`);
}

display.call(); // Logs "globProp value is foo"
```

In strict mode, the value of `this` is not substituted, so it stays as `undefined`.

```js
"use strict";

globalThis.globProp = "foo";

function display() {
  console.log(`globProp value is ${this.globProp}`);
}

display.call(); // throws TypeError: Cannot read the property of 'globProp' of undefined
```

### Transforming methods to utility functions

`call()` is almost equivalent to a normal function call, except that `this` is passed as a normal parameter instead of as the value that the function was accessed on. This is similar to how general-purpose utility functions work: instead of calling `array.map(callback)`, you use `map(array, callback)`, which allows you to use `map` with array-like objects that are not arrays (for example, [`arguments`](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md)) without mutating `Object.prototype`.

Take [Array.prototype.slice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/slice), for example, which you want to use for converting an array-like object to a real array. You could create a shortcut like this:

```js
const slice = Array.prototype.slice;

// …

slice.call(arguments);
```

Note that you can't save `slice.call` and call it as a plain function, because the `call()` method also reads its `this` value, which is the function it should call. In this case, you can use [bind()](Web-JavaScript-Reference-Global_Objects-Function-bind--1308aa3bc0.md) to bind the value of `this` for `call()`. In the following piece of code, `slice()` is a bound version of `Function.prototype.call()`, with the `this` value bound to [Array.prototype.slice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/slice). This means that additional `call()` calls can be eliminated:

```js
// Same as "slice" in the previous example
const unboundSlice = Array.prototype.slice;
const slice = Function.prototype.call.bind(unboundSlice);

// …

slice(arguments);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/call)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/call)

## See also

- [Function.prototype.bind()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/bind)
- [Function.prototype.apply()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/apply)
- [Reflect.apply()](Web-JavaScript-Reference-Global_Objects-Reflect-apply--33145f3a9f.md)
- [Spread syntax (`...`)](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md)
- [Introduction to Object-Oriented JavaScript](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects--9d504bb454.md)
