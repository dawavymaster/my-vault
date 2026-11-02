---
title: MDN — GeneratorFunction
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e572d688da7c4505a8ecd28c2eb5c78d56f4b300d294f07b3d100970b9b8628b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 264
---

# MDN — GeneratorFunction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md) · [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) · [Function: prototype](Web-JavaScript-Reference-Global_Objects-Function-prototype--431c6692f8.md) · [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/generatorfunction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/generatorfunction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.GeneratorFunction`

## Reference text

The **`GeneratorFunction`** object provides methods for [generator functions](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md). In JavaScript, every generator function is actually a `GeneratorFunction` object.

Note that `GeneratorFunction` is _not_ a global object. It can be obtained with the following code:

```js
const GeneratorFunction = function* () {}.constructor;
```

`GeneratorFunction` is a subclass of [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md).

[MDN InteractiveExample — JavaScript Demo: GeneratorFunction](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction)

```js interactive-example
const GeneratorFunction = function* () {}.constructor;

const foo = new GeneratorFunction(`
  yield 'a';
  yield 'b';
  yield 'c';
`);

let str = "";
for (const val of foo()) {
  str += val;
}

console.log(str);
// Expected output: "abc"
```

## Constructor

- [GeneratorFunction()](Web-JavaScript-Reference-Global_Objects-GeneratorFunction-Generat--ceddd6e361.md)
  - : Creates a new `GeneratorFunction` object.

## Instance properties

_Also inherits instance properties from its parent [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)_.

These properties are defined on `GeneratorFunction.prototype` and shared by all `GeneratorFunction` instances.

- [GeneratorFunction.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `GeneratorFunction` instances, the initial value is the [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction-Generat--ceddd6e361.md) constructor.
- [GeneratorFunction.prototype.prototype](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction/prototype/prototype)
  - : All generator functions share the same [`prototype`](Web-JavaScript-Reference-Global_Objects-Function-prototype--431c6692f8.md) property, which is [`Generator.prototype`](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md). Each generator function created with the `function*` syntax or the `GeneratorFunction()` constructor also has its own `prototype` property, whose prototype is `GeneratorFunction.prototype.prototype`. When the generator function is called, its `prototype` property becomes the prototype of the returned generator object.
- `GeneratorFunction.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"GeneratorFunction"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

These properties are own properties of each `GeneratorFunction` instance.

- [prototype](Web-JavaScript-Reference-Global_Objects-GeneratorFunction-prototy--e28ee1ecfd.md)
  - : Used when the function is used as a constructor with the [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator. It will become the new object's prototype.

## Instance methods

_Inherits instance methods from its parent [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)_.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction)

## See also

- [`function*`](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [`function*` expression](Web-JavaScript-Reference-Operators-function--aad340ad72.md)
- [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)
- [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md)
- [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md)
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
