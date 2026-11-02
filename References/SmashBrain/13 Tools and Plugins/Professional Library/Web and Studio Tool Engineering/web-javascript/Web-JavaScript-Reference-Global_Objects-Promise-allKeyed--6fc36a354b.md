---
title: MDN — Promise.allKeyed()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allKeyed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd074db71f1dd49e0d98a574b44b6536b1e04ab8da8028ed24b1c52843f50d9d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 450
upstream_status:
- experimental
---

# MDN — Promise.allKeyed()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) · [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md) · [Promise.allSettledKeyed()](Web-JavaScript-Reference-Global_Objects-Promise-allSettledKeyed--b4fd2ee90b.md) · [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allKeyed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/allkeyed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/allkeyed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Promise.allKeyed`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allKeyed)

The **`Promise.allKeyed()`** static method is like [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md), except that instead of using arrays/iterables as input/output, it uses objects. It takes an object where each own key is associated with a promise, and returns a single [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). This returned promise fulfills when all of the input's promises fulfill, with an object of the same keys mapped to the corresponding fulfillment values. It rejects when any of the input's promises rejects, with this first rejection reason.

Compared to [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md), `Promise.allKeyed()` allows you to associate results with semantically meaningful keys, instead of arbitrary array ordering which can be difficult to maintain.

## Syntax

```js-nolint
Promise.allKeyed(object)
```

### Parameters

- `object`
  - : An object. All of its [own enumerable properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md), whether the key is a string or a symbol, should have [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) values. These values are [awaited](Web-JavaScript-Reference-Operators-await--a592a78f72.md), so other [thenables](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) are also resolved, while non-thenables are returned as-is.

### Return value

A [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is:

- **Already fulfilled**, if the `object` passed has no own enumerable properties.
- **Asynchronously fulfilled**, when all the promises in the given `object` fulfill. The fulfillment value is an object of fulfillment values, with the same keys in the same order as the given `object`, regardless of completion order. If the `object` passed is non-empty but contains no pending promises, the returned promise is still asynchronously (instead of synchronously) fulfilled.
- **Asynchronously rejected**, when any of the promises in the given `object` rejects. The rejection reason is the rejection reason of the first promise that was rejected.

## Description

The `Promise.allKeyed()` method is one of the [promise concurrency](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) methods. It performs the same kind of task as [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md). However, a lot of the times, you don't already have an array of promises and instead just have a few ad-hoc operations to batch up, so you put them in an array and then immediately destructure:

```js
const [resultA, resultB, resultC] = await Promise.all([getA(), getB(), getC()]);
```

The problem with this is that you need to maintain the consistency of ordering on both sides: if you accidentally write `[resultA, resultC, resultB]`, your code will break.

The keyed method mitigates the problem by associating each async operation with a semantic key:

```js
const {
  a: resultA,
  b: resultB,
  c: resultC,
} = await Promise.allKeyed({
  a: getA(),
  b: getB(),
  c: getC(),
});
```

This way, the ordering no longer matters, and any name mismatch is local: accidentally writing `b: resultC` is now much easier to catch!

## Examples

### Using Promise.allKeyed()

The `Promise.allKeyed()` method takes an object and processes all of its own enumerable properties.

```js
function delayed(value, timeout) {
  return new Promise((res) => setTimeout(() => res(value), timeout));
}

const sym = Symbol("example");

const promises = {
  a: delayed("a", 500),
  // Symbol properties are processed
  [sym]: delayed("symbol", 300),
  // Nested properties are not processed; this whole object is treated as
  // an already-resolved value and returned as-is
  nested: {
    b: delayed("b", 100),
  },
};

const result = await Promise.allKeyed(promises);
console.log(result);
// {
//   a: "a",
//   [sym]: "symbol",
//   nested: {
//     b: <Promise>,
//   },
// }
```

For more examples related to concurrency behavior common to `Promise.all()` and `Promise.allKeyed()`, see [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allKeyed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allKeyed)

## See also

- [Polyfill of `Promise.allKeyed` in `core-js`](https://core-js.io/docs/features/proposals/await-dictionary)
- [es-shims polyfill of `Promise.allKeyed`](https://www.npmjs.com/package/promise.allkeyed)
- [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [Promise.allSettledKeyed()](Web-JavaScript-Reference-Global_Objects-Promise-allSettledKeyed--b4fd2ee90b.md)
- [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md)
