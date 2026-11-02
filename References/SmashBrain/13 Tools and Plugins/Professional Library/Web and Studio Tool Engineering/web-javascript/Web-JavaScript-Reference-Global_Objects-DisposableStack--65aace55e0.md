---
title: MDN — DisposableStack
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 443dfef92e1b1970a3df8374838d2157970a7d69fbfd8e09035e4dee1351ec85
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 457
---

# MDN — DisposableStack

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md) · [AsyncDisposableStack](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack--cc0dd54993.md) · [DisposableStack.prototype.adopt()](Web-JavaScript-Reference-Global_Objects-DisposableStack-adopt--3fc7ab31cc.md) · [DisposableStack.prototype.use()](Web-JavaScript-Reference-Global_Objects-DisposableStack-use--8804083ee6.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Symbol.dispose](Web-JavaScript-Reference-Global_Objects-Symbol-dispose--64650b04b0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/disposablestack/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/disposablestack/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.DisposableStack`

## Reference text

The **`DisposableStack`** object represents a stack of [disposers](Web-JavaScript-Reference-Statements-using--cd04f8c211.md) to run when the stack itself is disposed. Disposer functions are executed in reverse order of registration, with strong error handling guarantees. Calling its `move()` method will transfer responsibility for calling the current registered disposers to a new `DisposableStack` and prevent registering any additional disposers.

## Description

A `DisposableStack` is not exactly a "stack" in terms of its interface. It has several methods for pushing disposers to it, but it has no way to pop one disposer off. Rather, _all_ disposers are popped and executed one-by-one when the stack is disposed.

You register [disposable resources](Web-JavaScript-Guide-Resource_management--b18dba96bc.md) to the `DisposableStack` using its [use()](Web-JavaScript-Reference-Global_Objects-DisposableStack-use--8804083ee6.md), [adopt()](Web-JavaScript-Reference-Global_Objects-DisposableStack-adopt--3fc7ab31cc.md), or [defer()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/defer) methods.

```js
using disposer = new DisposableStack();
const reader = disposer.use(stream.getReader());
```

Then, when the `disposer` goes out of scope, all resources registered to it are disposed in reverse order of registration, unless they have been moved out with `move()`.

It is good practice to _not_ extract the resource acquisition expression to a separate statement, no matter how long the expression is. You should always wrap the `use()` or `adopt()` call around the resource acquisition expression to ensure that the resource is registered to the stack immediately.

```js example-bad
using disposer = new DisposableStack();
const reader = stream.getReader();
disposer.use(reader);
```

Functionally, these two code snippets are equivalent. However, the first one is less error-prone because the resource is declared and registered in a single line. If someone puts more code between the second and third lines of the second snippet, an error could occur, causing the resource to leak.

## Constructor

- [DisposableStack()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/DisposableStack)
  - : Creates a new `DisposableStack` object.

## Instance properties

These properties are defined on `DisposableStack.prototype` and shared by all `DisposableStack` instances.

- [DisposableStack.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `DisposableStack` instances, the initial value is the [DisposableStack](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/DisposableStack) constructor.
- [DisposableStack.prototype.disposed](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/prototype/disposed)
  - : Read-only. Returns `true` if the `DisposableStack` has been disposed, or `false` if not.
- `DisposableStack.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"DisposableStack"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [DisposableStack.prototype.adopt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/prototype/adopt)
  - : Registers a value that doesn't implement the disposable protocol to the stack by providing a custom disposer function.
- [DisposableStack.prototype.defer()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/prototype/defer)
  - : Takes a callback function to be called when the stack is disposed.
- [DisposableStack.prototype.dispose()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/prototype/dispose)
  - : Disposes this stack by calling all disposers registered to it in reverse order of registration.
- [DisposableStack.prototype.move()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/prototype/move)
  - : Creates a new `DisposableStack` instance that contains the same disposers as this stack, and then marks this stack as disposed, without calling any disposers.
- [DisposableStack.prototype.use()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/prototype/use)
  - : Registers a value that implements the disposable protocol to the stack.
- [`DisposableStack.prototype[Symbol.dispose]`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack/Symbol.dispose)
  - : An alias for the `dispose()` method.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DisposableStack)

## See also

- [Polyfill of `DisposableStack` in `core-js`](https://github.com/zloirock/core-js#explicit-resource-management)
- [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md)
- [Symbol.dispose](Web-JavaScript-Reference-Global_Objects-Symbol-dispose--64650b04b0.md)
- [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md)
- [AsyncDisposableStack](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack--cc0dd54993.md)
