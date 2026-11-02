---
title: MDN — Function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 128455fa79af6598c0bc3a06958a8523e1225f392500dedd8f9b6eb5644204e8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 488
---

# MDN — Function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [The arguments object](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) · [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md) · [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md) · [Function() constructor](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Function`

## Reference text

The **`Function`** object provides methods for [functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md). In JavaScript, every function is actually a `Function` object.

## Constructor

- [Function()](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md)
  - : Creates a new `Function` object. Calling the constructor directly can create functions dynamically but suffers from security and similar (but far less significant) performance issues to [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md). However, unlike `eval()`, the `Function` constructor creates functions that execute in the global scope only.

## Instance properties

These properties are defined on `Function.prototype` and shared by all `Function` instances.

- [Function.prototype.arguments](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/arguments) *[deprecated]* [Upstream template: non-standard_inline]
  - : Represents the arguments passed to this function. For [strict](Web-JavaScript-Reference-Strict_mode--99e968080d.md), arrow, async, and generator functions, accessing the `arguments` property throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md). Use the [arguments](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) object inside function closures instead.
- [Function.prototype.caller](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/caller) *[deprecated]* [Upstream template: non-standard_inline]
  - : Represents the function that invoked this function. For [strict](Web-JavaScript-Reference-Strict_mode--99e968080d.md), arrow, async, and generator functions, accessing the `caller` property throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- [Function.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Function` instances, the initial value is the [Function](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) constructor.

These properties are own properties of each `Function` instance.

- [displayName](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/displayName) [Upstream template: non-standard_inline] *[optional]*
  - : The display name of the function.
- [length](Web-JavaScript-Reference-Global_Objects-Function-length--0299b6694a.md)
  - : Specifies the number of arguments expected by the function.
- [name](Web-JavaScript-Reference-Global_Objects-Function-name--e9606dc03a.md)
  - : The name of the function.
- [prototype](Web-JavaScript-Reference-Global_Objects-Function-prototype--431c6692f8.md)
  - : Used when the function is used as a constructor with the [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator. It will become the new object's prototype.

## Instance methods

- [Function.prototype.apply()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/apply)
  - : Calls a function with a given `this` value and optional arguments provided as an array (or an [array-like object](Web-JavaScript-Guide-Indexed_collections--2895461269.md)).
- [Function.prototype.bind()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/bind)
  - : Creates a new function that, when called, has its `this` keyword set to a provided value, optionally with a given sequence of arguments preceding any provided when the new function is called.
- [Function.prototype.call()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/call)
  - : Calls a function with a given `this` value and optional arguments.
- [Function.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/toString)
  - : Returns a string representing the source code of the function.
    Overrides the [Object.prototype.toString](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString) method.
- [`Function.prototype[Symbol.hasInstance]()`](Web-JavaScript-Reference-Global_Objects-Function-Symbol-hasInstan--4a71d354cd.md)
  - : Specifies the default procedure for determining if a constructor function recognizes an object as one of the constructor's instances. Called by the [`instanceof`](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) operator.

## Examples

### Difference between Function constructor and function declaration

Functions created with the `Function` constructor do not create closures to their creation contexts; they always are created in the global scope. When running them, they will only be able to access their own local variables and global ones, not the ones from the scope in which the `Function` constructor was created. This is different from using [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) with code for a function expression.

```js
// Create a global property with `var`
var x = 10;

function createFunction1() {
  const x = 20;
  return new Function("return x;"); // this `x` refers to global `x`
}

function createFunction2() {
  const x = 20;
  function f() {
    return x; // this `x` refers to the local `x` above
  }
  return f;
}

const f1 = createFunction1();
console.log(f1()); // 10
const f2 = createFunction2();
console.log(f2()); // 20
```

While this code works in web browsers, `f1()` will produce a `ReferenceError` in Node.js, as `x` will not be found. This is because the top-level scope in Node is not the global scope, and `x` will be local to the module.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function)

## See also

- [`function`](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [`function` expression](Web-JavaScript-Reference-Operators-function--a458c48745.md)
- [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md)
- [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md)
- [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md)
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
