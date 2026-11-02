---
title: MDN — Promise.prototype.finally()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/finally
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3430e3ac8f96f19e135c190ea84847a4db56ec0326616b6cec158cbb30715f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 567
---

# MDN — Promise.prototype.finally()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using promises](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) · [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [PromiseSymbol.species](Web-JavaScript-Reference-Global_Objects-Promise-Symbol-species--ea62379b5c.md) · [Promise.prototype.catch()](Web-JavaScript-Reference-Global_Objects-Promise-catch--bbb1d04e41.md) · [Promise.resolve()](Web-JavaScript-Reference-Global_Objects-Promise-resolve--853532dca1.md) · [Promise.prototype.then()](Web-JavaScript-Reference-Global_Objects-Promise-then--98a4b0ed2d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/finally) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/finally/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/finally/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Promise.finally`

## Reference text

The **`finally()`** method of [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) instances schedules a function to be called when the promise is settled (either fulfilled or rejected). It immediately returns another [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) object, allowing you to [chain](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) calls to other promise methods.

Like the [`finally`](Web-JavaScript-Reference-Statements-try-catch--146f024942.md) block, this method is usually intended for cleanup actions, regardless of the promise's outcome. It lets you avoid duplicating code in both the promise's [then()](Web-JavaScript-Reference-Global_Objects-Promise-then--98a4b0ed2d.md) and [catch()](Web-JavaScript-Reference-Global_Objects-Promise-catch--bbb1d04e41.md) handlers.

[MDN InteractiveExample — JavaScript Demo: Promise.prototype.finally()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/finally)

```js interactive-example
function checkMail() {
  return new Promise((resolve, reject) => {
    if (Math.random() > 0.5) {
      resolve("Mail has arrived");
    } else {
      reject(new Error("Failed to arrive"));
    }
  });
}

checkMail()
  .then((mail) => {
    console.log(mail);
  })
  .catch((err) => {
    console.error(err);
  })
  .finally(() => {
    console.log("Experiment completed");
  });
```

## Syntax

```js-nolint
promiseInstance.finally(onFinally)
```

### Parameters

- `onFinally`
  - : A function to asynchronously execute when this promise becomes settled. If the function returns a promise, the resulting promise will wait for that promise to settle before continuing. If the returned promise is rejected, the resulting promise is rejected with the same reason. Any other returned value, or the fulfilled value of the returned promise, is ignored.

### Return value

Returns a new [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) immediately. This new promise is always pending when returned, regardless of the current promise's status. If `onFinally` throws an error or returns a rejected promise, the new promise will reject with that value. Otherwise, the new promise will settle with the same state as the current promise.

## Description

The `finally()` method can be useful if you want to do some processing or cleanup once the promise is settled, regardless of its outcome.

The `finally()` method is very similar to calling [then(onFinally, onFinally)](Web-JavaScript-Reference-Global_Objects-Promise-then--98a4b0ed2d.md). However, there are a couple of differences:

- When creating a function inline, you can pass it once, instead of being forced to either declare it twice, or create a variable for it.
- The `onFinally` callback does not receive any argument. This use case is for precisely when you _do not care_ about the rejection reason or the fulfillment value, and so there's no need to provide it.
- A `finally()` call is usually transparent and reflects the eventual state of the original promise. So for example:
  - Unlike `Promise.resolve(2).then(() => 77, () => 77)`, which returns a promise eventually fulfilled with the value `77`, `Promise.resolve(2).finally(() => 77)` returns a promise eventually fulfilled with the value `2`.
  - Similarly, unlike `Promise.reject(3).then(() => 88, () => 88)`, which returns a promise eventually fulfilled with the value `88`, `Promise.reject(3).finally(() => 88)` returns a promise eventually rejected with the reason `3`.

> [!NOTE]
> A `throw` (or returning a rejected promise) in the `finally` callback still rejects the returned promise. For example, both `Promise.reject(3).finally(() => { throw 99; })` and `Promise.reject(3).finally(() => Promise.reject(99))` reject the returned promise with the reason `99`.

Like [catch()](Web-JavaScript-Reference-Global_Objects-Promise-catch--bbb1d04e41.md), `finally()` internally calls the `then` method on the object upon which it was called. If `onFinally` is not a function, `then()` is called with `onFinally` as both arguments — which, for [Promise.prototype.then()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/prototype/then), means that no useful handler is attached. Otherwise, `then()` is called with two internally created functions, which behave like the following:

> [!WARNING]
> This is only for demonstration purposes and is not a polyfill.

```js
promise.then(
  (value) => Promise.resolve(onFinally()).then(() => value),
  (reason) =>
    Promise.resolve(onFinally()).then(() => {
      throw reason;
    }),
);
```

Because `finally()` calls `then()`, it supports subclassing. Moreover, notice the [Promise.resolve()](Web-JavaScript-Reference-Global_Objects-Promise-resolve--853532dca1.md) call above — in reality, `onFinally()`'s return value is resolved using the same algorithm as `Promise.resolve()`, but the actual constructor used to construct the resolved promise will be the subclass. `finally()` gets this constructor through [`promise.constructor[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-Promise-Symbol-species--ea62379b5c.md).

## Examples

### Using finally()

```js
let isLoading = true;

fetch(myRequest)
  .then((response) => {
    const contentType = response.headers.get("content-type");
    if (contentType && contentType.includes("application/json")) {
      return response.json();
    }
    throw new TypeError("Oops, we haven't got JSON!");
  })
  .then((json) => {
    /* process your JSON further */
  })
  .catch((error) => {
    console.error(error); // this line can also throw, e.g. when console = {}
  })
  .finally(() => {
    isLoading = false;
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/finally)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/finally)

## See also

- [Polyfill of `Promise.prototype.finally` in `core-js`](https://github.com/zloirock/core-js#ecmascript-promise)
- [es-shims polyfill of `Promise.prototype.finally`](https://www.npmjs.com/package/promise.prototype.finally)
- [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [Promise.prototype.then()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/prototype/then)
- [Promise.prototype.catch()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/prototype/catch)
