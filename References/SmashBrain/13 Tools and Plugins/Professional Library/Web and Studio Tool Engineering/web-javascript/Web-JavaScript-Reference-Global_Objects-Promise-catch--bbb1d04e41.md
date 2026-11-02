---
title: MDN — Promise.prototype.catch()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/catch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87f035e772826eae2e35228c83979c20ab002f2b9d79d3b9337f6268eef94593
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 459
---

# MDN — Promise.prototype.catch()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: rejectionhandled event](../web-api/Web-API-Window-rejectionhandled_event--fa40acfe81.md) · [Window: unhandledrejection event](../web-api/Web-API-Window-unhandledrejection_event--c6344442b7.md) · [Using promises](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) · [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) · [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [Promise.prototype.finally()](Web-JavaScript-Reference-Global_Objects-Promise-finally--15372ae3b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/catch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/catch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/catch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Promise.catch`

## Reference text

The **`catch()`** method of [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) instances schedules a function to be called when the promise is rejected. It immediately returns another [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) object, allowing you to [chain](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) calls to other promise methods. It is a shortcut for [then(undefined, onRejected)](Web-JavaScript-Reference-Global_Objects-Promise-then--98a4b0ed2d.md).

[MDN InteractiveExample — JavaScript Demo: Promise.prototype.catch()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/catch)

```js interactive-example
const promise = new Promise((resolve, reject) => {
  throw new Error("Uh-oh!");
});

promise.catch((error) => {
  console.error(error);
});
// Expected output: Error: Uh-oh!
```

## Syntax

```js-nolint
promiseInstance.catch(onRejected)
```

### Parameters

- `onRejected`
  - : A function to asynchronously execute when this promise becomes rejected. Its return value becomes the fulfillment value of the promise returned by `catch()`. The function is called with the following arguments:
    - `reason`
      - : The value that the promise was rejected with.

### Return value

Returns a new [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). This new promise is always pending when returned, regardless of the current promise's status. If `onRejected` is called, the returned promise will resolve based on the return value of this call, or reject with the thrown error from this call. If the current promise fulfills, `onRejected` is not called and the returned promise fulfills to the same value.

## Description

The `catch` method is used for error handling in promise composition. Since it returns a [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), it [can be chained](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) in the same way as its sister method, [then()](Web-JavaScript-Reference-Global_Objects-Promise-then--98a4b0ed2d.md).

If a promise becomes rejected, and there are no rejection handlers to call (a handler can be attached through any of [then()](Web-JavaScript-Reference-Global_Objects-Promise-then--98a4b0ed2d.md), `catch()`, or [finally()](Web-JavaScript-Reference-Global_Objects-Promise-finally--15372ae3b8.md)), then the rejection event is surfaced by the host. In the browser, this results in an [`unhandledrejection`](../web-api/Web-API-Window-unhandledrejection_event--c6344442b7.md) event. If a handler is attached to a rejected promise whose rejection has already caused an unhandled rejection event, then another [`rejectionhandled`](../web-api/Web-API-Window-rejectionhandled_event--fa40acfe81.md) event is fired.

`catch()` internally calls `then()` on the object upon which it was called, passing `undefined` and `onRejected` as arguments. The value of that call is directly returned. This is observable if you wrap the methods.

```js
// overriding original Promise.prototype.then/catch just to add some logs
((Promise) => {
  const originalThen = Promise.prototype.then;
  const originalCatch = Promise.prototype.catch;

  Promise.prototype.then = function (...args) {
    console.log("Called .then on %o with arguments: %o", this, args);
    return originalThen.apply(this, args);
  };
  Promise.prototype.catch = function (...args) {
    console.error("Called .catch on %o with arguments: %o", this, args);
    return originalCatch.apply(this, args);
  };
})(Promise);

// calling catch on an already resolved promise
Promise.resolve().catch(function XXX() {});

// Logs:
// Called .catch on Promise{} with arguments: Arguments{1} [0: function XXX()]
// Called .then on Promise{} with arguments: Arguments{2} [0: undefined, 1: function XXX()]
```

This means that passing `undefined` still causes the returned promise to be rejected, and you have to pass a function to prevent the final promise from being rejected.

Because `catch()` just calls `then()`, it supports subclassing.

> [!NOTE]
> The examples below are throwing instances of [`Error`](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md). As with synchronous [`throw`](Web-JavaScript-Reference-Statements-throw--196c6c821b.md) statements, this is considered a good practice; otherwise, the part doing the catching would have to perform checks to see if the argument was a string or an error, and you might lose valuable information such as stack traces.

## Examples

### Using and chaining the catch() method

```js
const p1 = new Promise((resolve, reject) => {
  resolve("Success");
});

p1.then((value) => {
  console.log(value); // "Success!"
  throw new Error("oh, no!");
})
  .catch((e) => {
    console.error(e.message); // "oh, no!"
  })
  .then(
    () => console.log("after a catch the chain is restored"), // "after a catch the chain is restored"
    () => console.log("Not fired due to the catch"),
  );

// The following behaves the same as above
p1.then((value) => {
  console.log(value); // "Success!"
  return Promise.reject(new Error("oh, no!"));
})
  .catch((e) => {
    console.error(e); // Error: oh, no!
  })
  .then(
    () => console.log("after a catch the chain is restored"), // "after a catch the chain is restored"
    () => console.log("Not fired due to the catch"),
  );
```

### Gotchas when throwing errors

Throwing an error will call the `catch()` method most of the time:

```js
const p1 = new Promise((resolve, reject) => {
  throw new Error("Uh-oh!");
});

p1.catch((e) => {
  console.error(e); // "Uh-oh!"
});
```

Errors thrown inside asynchronous functions will act like uncaught errors:

```js
const p2 = new Promise((resolve, reject) => {
  setTimeout(() => {
    throw new Error("Uncaught Exception!");
  }, 1000);
});

p2.catch((e) => {
  console.error(e); // This is never called
});
```

Errors thrown after `resolve` is called will be silenced:

```js
const p3 = new Promise((resolve, reject) => {
  resolve();
  throw new Error("Silenced Exception!");
});

p3.catch((e) => {
  console.error(e); // This is never called
});
```

### catch() is not called if the promise is fulfilled

```js
// Create a promise which would not call onReject
const p1 = Promise.resolve("calling next");

const p2 = p1.catch((reason) => {
  // This is never called
  console.error("catch p1!");
  console.error(reason);
});

p2.then(
  (value) => {
    console.log("next promise's onFulfilled");
    console.log(value); // calling next
  },
  (reason) => {
    console.log("next promise's onRejected");
    console.log(reason);
  },
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/catch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/catch)

## See also

- [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [Promise.prototype.then()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/prototype/then)
- [Promise.prototype.finally()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/prototype/finally)
