---
title: MDN — Promise.allSettled()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71e4e5a974f9c8ab4076881563491723bf87a266a17c45beaf85e30c0d54ca10
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 410
---

# MDN — Promise.allSettled()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [How to use promises](../learn_web_development/Learn_web_development-Extensions-Async_JS-Promises--daf1059462.md) · [Using promises](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md) · [Promise.allSettledKeyed()](Web-JavaScript-Reference-Global_Objects-Promise-allSettledKeyed--b4fd2ee90b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/allsettled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/allsettled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Promise.allSettled`

## Reference text

The **`Promise.allSettled()`** static method takes an iterable of promises as input and returns a single [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). This returned promise fulfills when all of the input's promises settle (including when an empty iterable is passed), with an array of objects that describe the outcome of each promise.

[MDN InteractiveExample — JavaScript Demo: Promise.allSettled()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled)

```js interactive-example
const promise1 = Promise.resolve(3);
const promise2 = new Promise((resolve, reject) =>
  setTimeout(reject, 100, "foo"),
);
const promises = [promise1, promise2];

Promise.allSettled(promises).then((results) =>
  results.forEach((result) => console.log(result.status)),
);

// Expected output:
// "fulfilled"
// "rejected"
```

## Syntax

```js-nolint
Promise.allSettled(iterable)
```

### Parameters

- `iterable`
  - : An [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) (such as an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)) of promises. These values are [awaited](Web-JavaScript-Reference-Operators-await--a592a78f72.md), so other [thenables](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) are also resolved, while non-thenables are returned as-is.

### Return value

A [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is:

- **Already fulfilled**, if the `iterable` passed is empty.
- **Asynchronously fulfilled**, when all promises in the given `iterable` have settled (either fulfilled or rejected). The fulfillment value is an array of objects, each describing the outcome of one promise in the `iterable`, in the order of the promises passed, regardless of completion order. Each outcome object has the following properties:
  - `status`
    - : A string, either `"fulfilled"` or `"rejected"`, indicating the eventual state of the promise.
  - `value`
    - : Only present if `status` is `"fulfilled"`. The value that the promise was fulfilled with.
  - `reason`
    - : Only present if `status` is `"rejected"`. The reason that the promise was rejected with.

  If the `iterable` passed is non-empty but contains no pending promises, the returned promise is still asynchronously (instead of synchronously) fulfilled.

## Description

The `Promise.allSettled()` method is one of the [promise concurrency](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) methods. `Promise.allSettled()` is typically used when you have multiple asynchronous tasks that are not dependent on one another to complete successfully, or you'd always like to know the result of each promise.

In comparison, the Promise returned by [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md) may be more appropriate if the tasks are dependent on each other, or if you'd like to immediately reject upon any of them rejecting.

## Examples

### Using Promise.allSettled()

```js
Promise.allSettled([
  Promise.resolve(33),
  new Promise((resolve) => setTimeout(() => resolve(66), 0)),
  99,
  Promise.reject(new Error("an error")),
]).then((values) => console.log(values));

// [
//   { status: 'fulfilled', value: 33 },
//   { status: 'fulfilled', value: 66 },
//   { status: 'fulfilled', value: 99 },
//   { status: 'rejected', reason: Error: an error }
// ]
```

You may also destructure the results to have one variable per settling outcome.

```js
const [status1, status2] = await Promise.allSettled([
  Promise.resolve(33),
  new Promise((resolve) => setTimeout(() => resolve(66), 0)),
]);

// status1 = { status: 'fulfilled', value: 33 }
// status2 = { status: 'fulfilled', value: 66 }
```

If you destructure the result, you must keep the result variables in the same order as the input promises; a mismatch may cause subtle bugs. The [Promise.allSettledKeyed()](Web-JavaScript-Reference-Global_Objects-Promise-allSettledKeyed--b4fd2ee90b.md) method avoids this problem by associating each input and output with a key.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled)

## See also

- [Polyfill of `Promise.allSettled` in `core-js`](https://github.com/zloirock/core-js#ecmascript-promise)
- [es-shims polyfill of `Promise.allSettled`](https://www.npmjs.com/package/promise.allsettled)
- [Using promises](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) guide
- [Graceful asynchronous programming with promises](../learn_web_development/Learn_web_development-Extensions-Async_JS-Promises--daf1059462.md)
- [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md)
- [Promise.allSettledKeyed()](Web-JavaScript-Reference-Global_Objects-Promise-allSettledKeyed--b4fd2ee90b.md)
- [Promise.any()](Web-JavaScript-Reference-Global_Objects-Promise-any--40bb297d47.md)
- [Promise.race()](Web-JavaScript-Reference-Global_Objects-Promise-race--9521dd8f0d.md)
