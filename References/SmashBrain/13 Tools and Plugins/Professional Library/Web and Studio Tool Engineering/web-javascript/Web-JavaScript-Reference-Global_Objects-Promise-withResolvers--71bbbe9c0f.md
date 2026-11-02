---
title: MDN — Promise.withResolvers()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/withResolvers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea3200fb73ee946a841f6bcc87117f69aa729cd3534284dc987157024944d78e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 437
---

# MDN — Promise.withResolvers()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using promises](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) · [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [Promise() constructor](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) · [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md) · [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/withResolvers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/withresolvers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/withresolvers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Promise.withResolvers`

## Reference text

The **`Promise.withResolvers()`** static method returns an object containing a new [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) object and two functions to resolve or reject it, corresponding to the two parameters passed to the executor of the [Promise()](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) constructor.

## Syntax

```js-nolint
Promise.withResolvers()
```

### Parameters

None.

### Return value

A plain object containing the following properties:

- `promise`
  - : A [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) object.
- `resolve`
  - : A function that resolves the promise. For its semantics, see the [Promise()](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) constructor reference.
- `reject`
  - : A function that rejects the promise. For its semantics, see the [Promise()](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) constructor reference.

## Description

`Promise.withResolvers()` is exactly equivalent to the following code:

```js
let resolve, reject;
const promise = new Promise((res, rej) => {
  resolve = res;
  reject = rej;
});
```

Except that it is more concise and does not require the use of [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md).

The key difference when using `Promise.withResolvers()` is that the resolution and rejection functions now live in the same scope as the promise itself, instead of being created and used once within the executor. This may enable some more advanced use cases, such as when reusing them for recurring events, particularly with streams and queues. This also generally results in less nesting than wrapping a lot of logic within the executor.

`Promise.withResolvers()` is generic and supports subclassing, which means it can be called on subclasses of `Promise`, and the result will contain a promise of the subclass type. To do so, the subclass's constructor must implement the same signature as the [`Promise()`](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) constructor — accepting a single `executor` function that can be called with the `resolve` and `reject` callbacks as parameters.

## Examples

### Transforming a stream to an async iterable

The use case of `Promise.withResolvers()` is when you have a promise that should be resolved or rejected by some event listener that cannot be wrapped inside the promise executor. The following example transforms a Node.js [readable stream](https://nodejs.org/api/stream.html#class-streamreadable) to an [async iterable](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md). Each `promise` here represents a single batch of data available, and each time the current batch is read, a new promise is created for the next batch. Note how the event listeners are only attached once, but actually call a different version of the `resolve` and `reject` functions each time.

```js
async function* readableToAsyncIterable(stream) {
  let { promise, resolve, reject } = Promise.withResolvers();
  stream.on("error", (error) => reject(error));
  stream.on("end", () => resolve());
  stream.on("readable", () => resolve());

  while (stream.readable) {
    await promise;
    let chunk;
    while ((chunk = stream.read())) {
      yield chunk;
    }
    ({ promise, resolve, reject } = Promise.withResolvers());
  }
}
```

### Calling withResolvers() on a non-Promise constructor

`Promise.withResolvers()` is a generic method. It can be called on any constructor that implements the same signature as the `Promise()` constructor. For example, we can call it on a constructor that passes `console.log` as the `resolve` and `reject` functions to `executor`:

```js
class NotPromise {
  constructor(executor) {
    // The "resolve" and "reject" functions behave nothing like the native
    // promise's, but Promise.withResolvers() just returns them, as is.
    executor(
      (value) => console.log("Resolved", value),
      (reason) => console.log("Rejected", reason),
    );
  }

  static withResolvers = Promise.withResolvers;
}

const { promise, resolve, reject } = NotPromise.withResolvers();
resolve("hello");
// Logs: Resolved hello
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/withResolvers)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/withResolvers)

## See also

- [Polyfill of `Promise.withResolvers` in `core-js`](https://github.com/zloirock/core-js#promisewithresolvers)
- [es-shims polyfill of `Promise.withResolvers`](https://www.npmjs.com/package/promise.withresolvers)
- [Using promises](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) guide
- [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [`Promise()` constructor](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md)
