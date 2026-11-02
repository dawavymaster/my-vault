---
title: MDN — yield
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d16348f2f8d9c872bc85e0bb34b3149962c38759f1b1e1d9b5894b482e0b983d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 577
---

# MDN — yield

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md) · [Generator.prototype.next()](Web-JavaScript-Reference-Global_Objects-Generator-next--f45ec0d86e.md) · [Generator.prototype.return()](Web-JavaScript-Reference-Global_Objects-Generator-return--a7c8d091f9.md) · [Generator.prototype.throw()](Web-JavaScript-Reference-Global_Objects-Generator-throw--1663f979db.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/yield/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/yield/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.yield`

## Reference text

The **`yield`** operator is used to pause and resume a [generator function](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md).

[MDN InteractiveExample — JavaScript Demo: yield operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield)

```js interactive-example
function* foo(index) {
  while (index < 2) {
    yield index;
    index++;
  }
}

const iterator = foo(0);

console.log(iterator.next().value);
// Expected output: 0

console.log(iterator.next().value);
// Expected output: 1
```

## Syntax

```js-nolint
yield
yield expression
```

### Parameters

- `expression` *[optional]*
  - : The value to yield from the generator function via [the iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). If omitted, `undefined` is yielded.

### Return value

Returns the optional value passed to the generator's `next()` method to resume its execution.

> [!NOTE]
> This means `next()` is asymmetric: it always sends a value to the currently suspended `yield`, but returns the operand of the next `yield`. The argument passed to the first `next()` call cannot be retrieved because there's no currently suspended `yield`.

## Description

The `yield` keyword pauses generator function execution and the value of the expression following the `yield` keyword is returned to the generator's caller. It can be thought of as a generator-based version of the `return` keyword.

`yield` can only be used directly within the generator function that contains it. It cannot be used within nested functions.

Calling a generator function constructs a [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md) object. Each time the generator's [next()](Web-JavaScript-Reference-Global_Objects-Generator-next--f45ec0d86e.md) method is called, the generator resumes execution, and runs until it reaches one of the following:

- A `yield` expression. In this case, the generator pauses, and the `next()` method return an [iterator result](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) object with two properties: `value` and `done`. The `value` property is the value of the expression after the `yield` operator, and `done` is `false`, indicating that the generator function has not fully completed.
- The end of the generator function. In this case, execution of the generator ends, and the `next()` method returns an iterator result object where the `value` is [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) and `done` is `true`.
- A [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md) statement. In this case, execution of the generator ends, and the `next()` method returns an iterator result object where the `value` is the specified return value and `done` is `true`.
- A [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md) statement. In this case, execution of the generator halts entirely, and the `next()` method throws the specified exception.

Once paused on a `yield` expression, the generator's code execution remains paused until the generator's `next()` method is called again. If an optional value is passed to the generator's `next()` method, that value becomes the value returned by the generator's current `yield` operation. The first `next()` call does not have a corresponding suspended `yield` operation, so there's no way to get the argument passed to the first `next()` call.

If the generator's [return()](Web-JavaScript-Reference-Global_Objects-Generator-return--a7c8d091f9.md) or [throw()](Web-JavaScript-Reference-Global_Objects-Generator-throw--1663f979db.md) method is called, it acts as if a [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md) or [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md) statement was executed at the paused `yield` expression. You can use [try...catch...finally](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch) within the generator function body to handle these early completions. If the `return()` or `throw()` method is called but there's no suspended `yield` expression (because `next()` has not been called yet, or because the generator has already completed), then the early completions cannot be handled and always terminate the generator.

## Examples

### Using yield

The following code is the declaration of an example generator function.

```js
function* countAppleSales() {
  const saleList = [3, 7, 5];
  for (const sale of saleList) {
    yield sale;
  }
}
```

Once a generator function is defined, it can be used by constructing an iterator as shown.

```js
const appleStore = countAppleSales(); // Generator { }
console.log(appleStore.next()); // { value: 3, done: false }
console.log(appleStore.next()); // { value: 7, done: false }
console.log(appleStore.next()); // { value: 5, done: false }
console.log(appleStore.next()); // { value: undefined, done: true }
```

You can also send a value with `next(value)` into the generator. `step` evaluates as a return value of the `yield` expression — although the value passed to the generator's `next()` method the first time `next()` is called is ignored.

```js
function* counter(value) {
  while (true) {
    const step = yield value++;

    if (step) {
      value += step;
    }
  }
}

const generatorFunc = counter(0);
console.log(generatorFunc.next().value); // 0
console.log(generatorFunc.next().value); // 1
console.log(generatorFunc.next().value); // 2
console.log(generatorFunc.next().value); // 3
console.log(generatorFunc.next(10).value); // 14
console.log(generatorFunc.next().value); // 15
console.log(generatorFunc.next(10).value); // 26
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield)

## See also

- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
- [function*](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [`function*` expression](Web-JavaScript-Reference-Operators-function--aad340ad72.md)
- [yield*](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md)
