---
title: MDN — yield*
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield*
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a1d00ee60487d9e5d206f00010f5eae224a5084711882368ed3438a92f54fca4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 501
---

# MDN — yield*

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The arguments object](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) · [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md) · [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md) · [Generator.prototype.return()](Web-JavaScript-Reference-Global_Objects-Generator-return--a7c8d091f9.md) · [Generator.prototype.throw()](Web-JavaScript-Reference-Global_Objects-Generator-throw--1663f979db.md) · [Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield*) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/yield_star_/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/yield_star_/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.yield_star`

## Reference text

The **`yield*`** operator can be used within generator (sync or async) functions to delegate to another [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) object, such as a [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md). Inside async generator functions, it can additionally be used to delegate to another async iterable object, such as an [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md).

[MDN InteractiveExample — JavaScript Demo: yield* operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield*)

```js interactive-example
function* func1() {
  yield 42;
}

function* func2() {
  yield* func1();
}

const iterator = func2();

console.log(iterator.next().value);
// Expected output: 42
```

## Syntax

```js-nolint
yield* expression
```

### Parameters

- `expression` *[optional]*
  - : An iterable object.

### Return value

Returns the value returned by that iterator when it's closed (when `done` is `true`).

## Description

The `yield*` expression iterates over the operand and yields each value returned by it. It delegates iteration of the current generator to an underlying iterator — which we will refer to as "generator" and "iterator", respectively. `yield*` first gets the iterator from the operand by calling the latter's [`[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md) method. Then, each time the `next()` method of the generator is called, `yield*` calls the iterator's `next()` method, passing the argument received by the generator's `next()` method (always `undefined` for the first call), and yielding the same result object as what's returned from the iterator's `next()` method. If the iterator result has `done: true`, then the `yield*` expression stops executing and returns the `value` of that result.

The `yield*` operator forwards the current generator's [throw()](Web-JavaScript-Reference-Global_Objects-Generator-throw--1663f979db.md) and [return()](Web-JavaScript-Reference-Global_Objects-Generator-return--a7c8d091f9.md) methods to the underlying iterator as well. If the current generator is prematurely closed through one of these methods, the underlying iterator will be notified. If the generator's `throw()`/`return()` method is called, the `throw()`/`return()` method of the underlying iterator is called with the same argument. The return value of `throw()`/`return()` is handled like the `next()` method's result, and if the method throws, the exception is propagated from the `yield*` expression.

If the underlying iterator doesn't have a `return()` method, the `yield*` expression turns into a [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md) statement, just like calling `return()` on a suspended [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md) expression.

If the underlying iterator doesn't have a `throw()` method, this causes `yield*` to throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) – but before throwing the error, the underlying iterator's `return()` method is called if one exists.

## Examples

### Delegating to another generator

In following code, values yielded by `g1()` are returned from
`next()` calls just like those which are yielded by `g2()`.

```js
function* g1() {
  yield 2;
  yield 3;
  yield 4;
}

function* g2() {
  yield 1;
  yield* g1();
  yield 5;
}

const gen = g2();

console.log(gen.next()); // {value: 1, done: false}
console.log(gen.next()); // {value: 2, done: false}
console.log(gen.next()); // {value: 3, done: false}
console.log(gen.next()); // {value: 4, done: false}
console.log(gen.next()); // {value: 5, done: false}
console.log(gen.next()); // {value: undefined, done: true}
```

### Other Iterable objects

Besides generator objects, `yield*` can also `yield` other kinds
of iterables (e.g., arrays, strings, or [arguments](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md)
objects).

```js
function* g3(...args) {
  yield* [1, 2];
  yield* "34";
  yield* args;
}

const gen = g3(5, 6);

console.log(gen.next()); // {value: 1, done: false}
console.log(gen.next()); // {value: 2, done: false}
console.log(gen.next()); // {value: "3", done: false}
console.log(gen.next()); // {value: "4", done: false}
console.log(gen.next()); // {value: 5, done: false}
console.log(gen.next()); // {value: 6, done: false}
console.log(gen.next()); // {value: undefined, done: true}
```

### The value of yield\* expression itself

`yield*` is an expression, not a statement, so it evaluates to a value.

```js
function* g4() {
  yield* [1, 2, 3];
  return "foo";
}

function* g5() {
  const g4ReturnValue = yield* g4();
  console.log(g4ReturnValue); // 'foo'
  return g4ReturnValue;
}

const gen = g5();

console.log(gen.next()); // {value: 1, done: false}
console.log(gen.next()); // {value: 2, done: false}
console.log(gen.next()); // {value: 3, done: false} done is false because g5 generator isn't finished, only g4
console.log(gen.next()); // {value: 'foo', done: true}
```

### Use with async generators

```js
async function* g1() {
  await Promise.resolve(0);
  yield "foo";
}

function* g2() {
  yield "bar";
}

async function* g3() {
  // Can use yield* on both async and sync iterators
  yield* g1();
  yield* g2();
}

const gen = g3();

console.log(await gen.next()); // {value: "foo", done: false}
console.log(await gen.next()); // {value: "bar", done: false}
console.log(await gen.next()); // {done: true}
```

### Method forwarding

The `next()`, `throw()`, and `return()` methods of the current generator are all forwarded to the underlying iterator.

```js
const iterable = {
  [Symbol.iterator]() {
    let count = 0;
    return {
      next(v) {
        console.log("next called with", v);
        count++;
        return { value: count, done: false };
      },
      return(v) {
        console.log("return called with", v);
        return { value: "iterable return value", done: true };
      },
      throw(v) {
        console.log("throw called with", v);
        return { value: "iterable thrown value", done: true };
      },
    };
  },
};

function* gf() {
  yield* iterable;
  return "gf return value";
}

const gen = gf();
console.log(gen.next(10));
// next called with undefined; the argument of the first next() call is always ignored
// { value: 1, done: false }
console.log(gen.next(20));
// next called with 20
// { value: 2, done: false }
console.log(gen.return(30));
// return called with 30
// { value: 'iterable return value', done: true }
console.log(gen.next(40));
// { value: undefined, done: true }; gen is already closed

const gen2 = gf();
console.log(gen2.next(10));
// next called with undefined
// { value: 1, done: false }
console.log(gen2.throw(50));
// throw called with 50
// { value: 'gf return value', done: true }
console.log(gen.next(60));
// { value: undefined, done: true }; gen is already closed
```

If the `return()`/`throw()` method of the underlying iterator returns `done: false`, the current generator continues executing and `yield*` continues to delegate to the underlying iterator.

```js
const iterable = {
  [Symbol.iterator]() {
    let count = 0;
    return {
      next(v) {
        console.log("next called with", v);
        count++;
        return { value: count, done: false };
      },
      return(v) {
        console.log("return called with", v);
        return { value: "iterable return value", done: false };
      },
    };
  },
};

function* gf() {
  yield* iterable;
  return "gf return value";
}

const gen = gf();
console.log(gen.next(10));
// next called with undefined
// { value: 1, done: false }
console.log(gen.return(20));
// return called with 20
// { value: 'iterable return value', done: false }
console.log(gen.next(30));
// { value: 2, done: false }; gen is not closed
```

If the underlying iterator doesn't have a `throw()` method and the generator's `throw()` is called, `yield*` throws an error.

```js
const iterable = {
  [Symbol.iterator]() {
    let count = 0;
    return {
      next(v) {
        count++;
        return { value: count, done: false };
      },
    };
  },
};

function* gf() {
  yield* iterable;
  return "gf return value";
}

const gen = gf();
gen.next(); // First next() starts the yield* expression
gen.throw(20); // TypeError: The iterator does not provide a 'throw' method.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield*)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield*)

## See also

- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
- [function*](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [`function*` expression](Web-JavaScript-Reference-Operators-function--aad340ad72.md)
- [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)
