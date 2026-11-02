---
title: MDN — AsyncDisposableStack.prototype.disposeAsync()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/disposeAsync
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cd9314190d72f8aa93abc7b112c89ac906d5df1dc5d8f5a4de081621b9138165
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
---

# MDN — AsyncDisposableStack.prototype.disposeAsync()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md) · [AsyncDisposableStack](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack--cc0dd54993.md) · [AsyncDisposableStack.prototype.adopt()](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack-adop--49a6874a61.md) · [AsyncDisposableStack.prototype.use()](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack-use--efbf98d48f.md) · [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/disposeAsync) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncdisposablestack/disposeasync/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncdisposablestack/disposeasync/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.AsyncDisposableStack.disposeAsync`

## Reference text

The **`disposeAsync()`** method of [AsyncDisposableStack](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack--cc0dd54993.md) instances disposes this stack by calling all disposers registered to it in reverse order of registration, awaiting for each one's completion before calling the next one. If the stack is already disposed, this method does nothing.

It performs the same action as `await using disposer = new AsyncDisposableStack()` at scope exit. It can be used if you need to clean up at a point other than scope exit.

## Syntax

```js-nolint
disposeAsync()
```

### Parameters

None.

### Return value

A new [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with `undefined` when all registered disposers have completed in sequence.

### Exceptions

`disposeAsync()` never synchronously throws an error. The returned promise may reject with one of the following errors:

- [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md)
  - : Thrown if multiple disposers in the stack threw an error. If only one error is thrown, it is rethrown as-is. Otherwise, for each additional error, a new [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md) is created, with the original error as the `suppressed` property, and the new error as the `error` property.

## Examples

### Disposing a stack

Here we push three disposers to the stack, using the [use()](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack-use--efbf98d48f.md), [adopt()](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack-adop--49a6874a61.md), and [defer()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/defer) methods. When `disposeAsync()` is called, the disposers are called in reverse order of registration.

Note that usually you don't need to call `disposeAsync()` manually. Declare the stack with [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md), and its [`[Symbol.asyncDispose]()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/Symbol.asyncDispose) method will be automatically called when the stack goes out of scope.

```js
class Resource {
  #doDisposal() {
    // Imagine more meaningful disposal logic here
    return new Promise((resolve) => {
      setTimeout(resolve, 1000);
    });
  }
  async dispose() {
    await this.#doDisposal();
    console.log("Resource disposed");
  }
  async [Symbol.asyncDispose]() {
    await this.#doDisposal();
    console.log("Resource disposed via Symbol.asyncDispose");
  }
}

async function doSomething() {
  const disposer = new AsyncDisposableStack();
  const resource = disposer.use(new Resource());
  const resource2 = disposer.adopt(new Resource(), (resource) =>
    resource.dispose(),
  );
  disposer.defer(() => console.log("Deferred disposer"));
  disposer.disposeAsync();
  // Logs in order:
  // Deferred disposer
  // Resource disposed
  // Resource disposed via Symbol.dispose
}

doSomething();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/disposeAsync)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/disposeAsync)

## See also

- [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md)
- [AsyncDisposableStack](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack--cc0dd54993.md)
- [AsyncDisposableStack.prototype.adopt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/prototype/adopt)
- [AsyncDisposableStack.prototype.defer()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/prototype/defer)
- [AsyncDisposableStack.prototype.use()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/prototype/use)
- [`AsyncDisposableStack.prototype[Symbol.asyncDispose]()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncDisposableStack/Symbol.asyncDispose)
