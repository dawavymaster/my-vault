---
title: MDN — AsyncDisposableStack
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49ef27a0cb83331bfda71e930d3b9582f2630532c01b65e77ffd9e827160933b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — AsyncDisposableStack

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md) · [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Symbol.asyncDispose](Web-JavaScript-Reference-Global_Objects-Symbol-asyncDispose--7ecc013858.md) · [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) · [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncdisposablestack/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncdisposablestack/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.AsyncDisposableStack`

## Reference text

The **`AsyncDisposableStack`** object represents a stack of [async disposers](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md) to run when the stack itself is disposed. Disposer functions are executed in reverse order of registration, with strong error handling guarantees. Calling its `move()` method will transfer responsibility for calling the current registered disposers to a new `AsyncDisposableStack` and prevent registering any additional disposers.

See [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md) for general information about using disposable stacks.

## Constructor

- [AsyncDisposableStack()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/AsyncDisposableStack)
  - : Creates a new `AsyncDisposableStack` object.

## Instance properties

These properties are defined on `AsyncDisposableStack.prototype` and shared by all `AsyncDisposableStack` instances.

- [AsyncDisposableStack.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `AsyncDisposableStack` instances, the initial value is the [AsyncDisposableStack](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/AsyncDisposableStack) constructor.
- [AsyncDisposableStack.prototype.disposed](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/prototype/disposed)
  - : Read-only. Returns `true` if the `AsyncDisposableStack` has been disposed, or `false` if not.
- `AsyncDisposableStack.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"AsyncDisposableStack"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [AsyncDisposableStack.prototype.adopt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/prototype/adopt)
  - : Registers a value that doesn't implement the async disposable protocol to the stack by providing a custom disposer function.
- [AsyncDisposableStack.prototype.disposeAsync()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/prototype/disposeAsync)
  - : Disposes this stack by calling all disposers registered to it in reverse order of registration.
- [AsyncDisposableStack.prototype.defer()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/prototype/defer)
  - : Takes a callback function to be called when the stack is disposed.
- [AsyncDisposableStack.prototype.move()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/prototype/move)
  - : Creates a new `AsyncDisposableStack` instance that contains the same disposers as this stack, and then marks this stack as disposed, without calling any disposers.
- [AsyncDisposableStack.prototype.use()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/prototype/use)
  - : Registers a value that implements the async disposable protocol to the stack.
- [`AsyncDisposableStack.prototype[Symbol.asyncDispose]`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/Symbol.asyncDispose)
  - : An alias for the `disposeAsync()` method.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack)

## See also

- [Polyfill of `AsyncDisposableStack` in `core-js`](https://github.com/zloirock/core-js#explicit-resource-management)
- [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md)
- [Symbol.asyncDispose](Web-JavaScript-Reference-Global_Objects-Symbol-asyncDispose--7ecc013858.md)
- [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md)
- [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md)
