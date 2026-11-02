---
title: MDN — Promise.allSettledKeyed()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettledKeyed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e80ed2adc43a1f52a2e541a98a6b9167a778641039d31e1b1001269e1afca26f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 405
upstream_status:
- experimental
---

# MDN — Promise.allSettledKeyed()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) · [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [Promise.allKeyed()](Web-JavaScript-Reference-Global_Objects-Promise-allKeyed--6fc36a354b.md) · [Promise.allSettled()](Web-JavaScript-Reference-Global_Objects-Promise-allSettled--9d6a2ff041.md) · [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettledKeyed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/allsettledkeyed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/allsettledkeyed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Promise.allSettledKeyed`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettledKeyed)

The **`Promise.allSettledKeyed()`** static method is like [Promise.allSettled()](Web-JavaScript-Reference-Global_Objects-Promise-allSettled--9d6a2ff041.md), except that instead of using arrays/iterables as input/output, it uses objects. It takes an object where each own key is associated with a promise, and returns a single [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). This returned promise fulfills when all of the input's promises settle, with an object of the same keys mapped to objects that describe the outcome of the corresponding promise.

Compared to [Promise.allSettled()](Web-JavaScript-Reference-Global_Objects-Promise-allSettled--9d6a2ff041.md), `Promise.allSettledKeyed()` allows you to associate results with semantically meaningful keys, instead of arbitrary array ordering which can be difficult to maintain.

## Syntax

```js-nolint
Promise.allSettledKeyed(object)
```

### Parameters

- `object`
  - : An object. All of its [own enumerable properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md), whether the key is a string or a symbol, should have [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) values. These values are [awaited](Web-JavaScript-Reference-Operators-await--a592a78f72.md), so other [thenables](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) are also resolved, while non-thenables are returned as-is.

### Return value

A [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is:

- **Already fulfilled**, if the `object` passed has no own enumerable properties.
- **Asynchronously fulfilled**, when all promises in the given `object` have settled (either fulfilled or rejected). The fulfillment value is an object, with the same keys in the same order as the given `object`, and each property's value being an object describing the outcome of the corresponding promise in `object`, regardless of completion order. Each outcome object has the following properties:
  - `status`
    - : A string, either `"fulfilled"` or `"rejected"`, indicating the eventual state of the promise.
  - `value`
    - : Only present if `status` is `"fulfilled"`. The value that the promise was fulfilled with.
  - `reason`
    - : Only present if `status` is `"rejected"`. The reason that the promise was rejected with.

  If the `object` passed is non-empty but contains no pending promises, the returned promise is still asynchronously (instead of synchronously) fulfilled.

## Description

The `Promise.allSettledKeyed()` method is one of the [promise concurrency](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) methods. It performs the same kind of task as [Promise.allSettled()](Web-JavaScript-Reference-Global_Objects-Promise-allSettled--9d6a2ff041.md). `Promise.allSettledKeyed()` is preferred when you don't already have an array of promises and/or you are immediately destructuring the results; see [Promise.allKeyed()](Web-JavaScript-Reference-Global_Objects-Promise-allKeyed--6fc36a354b.md) for more description.

## Examples

### Using Promise.allSettledKeyed()

The `Promise.allSettledKeyed()` method takes an object and processes all of its own enumerable properties.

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

const result = await Promise.allSettledKeyed(promises);
console.log(result);
// {
//   a: { status: "fulfilled", value: "a" },
//   [sym]: { status: "fulfilled", value: "symbol" },
//   nested: { status: "fulfilled", value: { b: <Promise> } },
// }
```

For more examples related to concurrency behavior common to `Promise.allSettled()` and `Promise.allSettledKeyed()`, see [Promise.allSettled()](Web-JavaScript-Reference-Global_Objects-Promise-allSettled--9d6a2ff041.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettledKeyed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettledKeyed)

## See also

- [Polyfill of `Promise.allSettledKeyed` in `core-js`](https://core-js.io/docs/features/proposals/await-dictionary)
- [es-shims polyfill of `Promise.allSettledKeyed`](https://www.npmjs.com/package/promise.allsettledkeyed)
- [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [Promise.allKeyed()](Web-JavaScript-Reference-Global_Objects-Promise-allKeyed--6fc36a354b.md)
- [Promise.allSettled()](Web-JavaScript-Reference-Global_Objects-Promise-allSettled--9d6a2ff041.md)
