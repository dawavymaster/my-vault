---
title: MDN — AggregateError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00c0a9c69337e17a0a08b4cfa6573a44af0b50a3e1dd668339961df52d862420
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — AggregateError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Promise.any()](Web-JavaScript-Reference-Global_Objects-Promise-any--40bb297d47.md) · [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/aggregateerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/aggregateerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.AggregateError`

## Reference text

The **`AggregateError`** object represents an error when several errors need to be wrapped in a single error. It is thrown when multiple errors need to be reported by an operation, for example by [Promise.any()](Web-JavaScript-Reference-Global_Objects-Promise-any--40bb297d47.md), when all promises passed to it reject.

Compared to [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md), `AggregateError` represents a list of unrelated errors, while `SuppressedError` represents an error that happened during the handling of another error.

`AggregateError` is a subclass of [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md).

## Constructor

- [AggregateError()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError/AggregateError)
  - : Creates a new `AggregateError` object.

## Instance properties

_Also inherits instance properties from its parent [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)_.

These properties are defined on `AggregateError.prototype` and shared by all `AggregateError` instances.

- [AggregateError.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `AggregateError` instances, the initial value is the [AggregateError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError/AggregateError) constructor.
- [AggregateError.prototype.name](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/name)
  - : Represents the name for the type of error. For `AggregateError.prototype.name`, the initial value is `"AggregateError"`.

These properties are own properties of each `AggregateError` instance.

- [errors](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError/errors)
  - : An array representing the errors that were aggregated.

## Instance methods

_Inherits instance methods from its parent [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)_.

## Examples

### Catching an AggregateError

```js
Promise.any([Promise.reject(new Error("some error"))]).catch((e) => {
  console.log(e instanceof AggregateError); // true
  console.log(e.message); // "All Promises rejected"
  console.log(e.name); // "AggregateError"
  console.log(e.errors); // [ Error: "some error" ]
});
```

### Creating an AggregateError

```js
try {
  throw new AggregateError([new Error("some error")], "Hello");
} catch (e) {
  console.log(e instanceof AggregateError); // true
  console.log(e.message); // "Hello"
  console.log(e.name); // "AggregateError"
  console.log(e.errors); // [ Error: "some error" ]
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError)

## See also

- [Polyfill of `AggregateError` in `core-js`](https://github.com/zloirock/core-js#ecmascript-promise)
- [es-shims polyfill of `AggregateError`](https://www.npmjs.com/package/es-aggregate-error)
- [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)
- [Promise.any](Web-JavaScript-Reference-Global_Objects-Promise-any--40bb297d47.md)
