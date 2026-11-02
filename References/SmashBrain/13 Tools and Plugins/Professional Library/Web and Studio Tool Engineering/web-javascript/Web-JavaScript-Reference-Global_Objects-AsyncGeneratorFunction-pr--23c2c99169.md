---
title: MDN — AsyncGeneratorFunction.prototype.prototype
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction/prototype
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 026c0e7b00a892c78616fea955a65468056f5020a5b2c1931f7769a11ce9e620
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
---

# MDN — AsyncGeneratorFunction.prototype.prototype

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) · [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) · [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md) · [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md) · [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md) · [async function* expression](Web-JavaScript-Reference-Operators-async_function--5839c1d96b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction/prototype) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncgeneratorfunction/prototype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncgeneratorfunction/prototype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-data-property`
- spec-urls: `['https://tc39.es/ecma262/multipage/control-abstraction-objects.html#sec-asyncgeneratorfunction-prototype-prototype', 'https://tc39.es/ecma262/multipage/control-abstraction-objects.html#sec-asyncgeneratorfunction-instances-prototype']`

## Reference text

The **`prototype`** property of `AsyncGeneratorFunction.prototype` is shared by all async generator functions. Its value is [`AsyncGenerator.prototype`](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md). Each async generator function created with the `async function*` syntax or the `AsyncGeneratorFunction()` constructor also has its own `prototype` property, whose prototype is `AsyncGeneratorFunction.prototype.prototype`. When the async generator function is called, its `prototype` property becomes the prototype of the returned async generator object.

## Value

The same object as [`AsyncGenerator.prototype`](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md). `AsyncGeneratorFunction.prototype.prototype` is the technically more accurate name, but `AsyncGenerator.prototype` appeals to the intuition that it's the prototype of async generator objects.

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction/prototype)

The `prototype` property of each `AsyncGeneratorFunction` instance is an empty object with no properties, whose prototype is `AsyncGeneratorFunction.prototype.prototype`. It has the following property attributes:

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction/prototype)

## Description

An async generator function instance has two `prototype` properties. The first one is its own `prototype` property. The second one is the `prototype` property on its prototype, which is `AsyncGeneratorFunction.prototype`. (Remember that every async generator function is an instance of `AsyncGeneratorFunction`, so it has `AsyncGeneratorFunction.prototype` as its prototype.)

```js
async function* genFunc() {}
const AsyncGeneratorFunctionPrototype = Object.getPrototypeOf(genFunc);
console.log(Object.hasOwn(genFunc, "prototype")); // true
console.log(Object.hasOwn(AsyncGeneratorFunctionPrototype, "prototype")); // true
```

When an async generator function is called, the async generator function's `prototype` property becomes the prototype of the returned async generator object.

```js
const gen = genFunc();
const proto = Object.getPrototypeOf;
console.log(proto(gen) === genFunc.prototype); // true
console.log(proto(proto(gen)) === AsyncGeneratorFunctionPrototype.prototype); // true
```

The following diagram illustrates the prototype chain of an async generator function and its instances. Each hollow arrow indicates an inheritance relationship (i.e., a prototype link), and each solid arrow indicates a property relationship. Note that there's no way to access `genFunc` from `gen` — they only have an `instanceof` relationship.

[Source image: The inheritance diagram of async generators and async generator functions](https://mdn.github.io/shared-assets/images/diagrams/javascript/asyncgeneratorfunction/prototype-chain.svg)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction/prototype)

## See also

- [`async function*`](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
- [`async function*` expression](Web-JavaScript-Reference-Operators-async_function--5839c1d96b.md)
- [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md)
- [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md)
- [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md)
- [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md)
