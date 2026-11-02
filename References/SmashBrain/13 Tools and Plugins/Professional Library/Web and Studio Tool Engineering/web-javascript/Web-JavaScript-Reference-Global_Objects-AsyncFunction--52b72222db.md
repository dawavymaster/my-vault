---
title: MDN — AsyncFunction
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncFunction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 15aa623ed208b69a7c79dc3aa8707abb8d44dff31fb022c3c1d7a6019481e1a6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — AsyncFunction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [AsyncFunction() constructor](Web-JavaScript-Reference-Global_Objects-AsyncFunction-AsyncFuncti--75a3a200b8.md) · [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) · [Function: prototype](Web-JavaScript-Reference-Global_Objects-Function-prototype--431c6692f8.md) · [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncFunction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncfunction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncfunction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.AsyncFunction`

## Reference text

The **`AsyncFunction`** object provides methods for [async functions](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md). In JavaScript, every async function is actually an `AsyncFunction` object.

Note that `AsyncFunction` is _not_ a global object. It can be obtained with the following code:

```js
const AsyncFunction = async function () {}.constructor;
```

`AsyncFunction` is a subclass of [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md).

## Constructor

- [AsyncFunction()](Web-JavaScript-Reference-Global_Objects-AsyncFunction-AsyncFuncti--75a3a200b8.md)
  - : Creates a new `AsyncFunction` object.

## Instance properties

_Also inherits instance properties from its parent [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)_.

These properties are defined on `AsyncFunction.prototype` and shared by all `AsyncFunction` instances.

- [AsyncFunction.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `AsyncFunction` instances, the initial value is the [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction-AsyncFuncti--75a3a200b8.md) constructor.
- `AsyncFunction.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"AsyncFunction"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

> [!NOTE]
> `AsyncFunction` instances do not have the [`prototype`](Web-JavaScript-Reference-Global_Objects-Function-prototype--431c6692f8.md) property.

## Instance methods

_Inherits instance methods from its parent [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)_.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncFunction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncFunction)

## See also

- [`async function`](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)
- [`async function` expression](Web-JavaScript-Reference-Operators-async_function--2250bead35.md)
- [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)
- [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md)
- [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md)
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
