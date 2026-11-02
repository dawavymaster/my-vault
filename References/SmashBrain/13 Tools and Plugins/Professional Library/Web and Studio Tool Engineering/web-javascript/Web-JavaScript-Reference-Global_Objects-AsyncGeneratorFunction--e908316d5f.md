---
title: MDN — AsyncGeneratorFunction
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f072f6aa88ddc13e38c5b4b8d891dea4299bf217c5c04fb3902a18417b9792ac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 276
---

# MDN — AsyncGeneratorFunction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md) · [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md) · [AsyncGeneratorFunction() constructor](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction-As--17a8eb46ed.md) · [AsyncGeneratorFunction.prototype.prototype](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction-pr--23c2c99169.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncgeneratorfunction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncgeneratorfunction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.AsyncGeneratorFunction`

## Reference text

The **`AsyncGeneratorFunction`** object provides methods for [async generator functions](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md). In JavaScript, every async generator function is actually an `AsyncGeneratorFunction` object.

Note that `AsyncGeneratorFunction` is _not_ a global object. It can be obtained with the following code:

```js
const AsyncGeneratorFunction = async function* () {}.constructor;
```

`AsyncGeneratorFunction` is a subclass of [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md).

[MDN InteractiveExample — JavaScript Demo: AsyncGeneratorFunction](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction)

```js interactive-example
const AsyncGeneratorFunction = async function* () {}.constructor;

const foo = new AsyncGeneratorFunction(`
  yield await Promise.resolve('a');
  yield await Promise.resolve('b');
  yield await Promise.resolve('c');
`);

let str = "";

async function generate() {
  for await (const val of foo()) {
    str += val;
  }
  console.log(str);
}

generate();
// Expected output: "abc"
```

## Constructor

- [AsyncGeneratorFunction()](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction-As--17a8eb46ed.md)
  - : Creates a new `AsyncGeneratorFunction` object.

## Instance properties

_Also inherits instance properties from its parent [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)_.

These properties are defined on `AsyncGeneratorFunction.prototype` and shared by all `AsyncGeneratorFunction` instances.

- [AsyncGeneratorFunction.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `AsyncGeneratorFunction` instances, the initial value is the [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction-As--17a8eb46ed.md) constructor.
- `AsyncGeneratorFunction.prototype.prototype`
  - : All async generator functions share the same [`prototype`](Web-JavaScript-Reference-Global_Objects-Function-prototype--431c6692f8.md) property, which is [`AsyncGenerator.prototype`](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md). Each async generator function created with the `async function*` syntax or the `AsyncGeneratorFunction()` constructor also has its own `prototype` property, whose prototype is `AsyncGeneratorFunction.prototype.prototype`. When the async generator function is called, its `prototype` property becomes the prototype of the returned async generator object.
- `AsyncGeneratorFunction.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"AsyncGeneratorFunction"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

These properties are own properties of each `AsyncGeneratorFunction` instance.

- [prototype](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction-pr--23c2c99169.md)
  - : Used when the function is used as a constructor with the [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator. It will become the new object's prototype.

## Instance methods

_Inherits instance methods from its parent [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)_.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction)

## See also

- [`async function*`](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
- [`async function*` expression](Web-JavaScript-Reference-Operators-async_function--5839c1d96b.md)
- [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)
- [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md)
- [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md)
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
