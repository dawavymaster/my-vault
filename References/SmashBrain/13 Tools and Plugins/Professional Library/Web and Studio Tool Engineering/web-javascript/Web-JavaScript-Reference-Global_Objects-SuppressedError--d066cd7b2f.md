---
title: MDN — SuppressedError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SuppressedError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ecfb8bc2c50947211bdd0292a6dacc12c153e627ed04a54e466dd0444daaeb1f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — SuppressedError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md) · [AggregateError](Web-JavaScript-Reference-Global_Objects-AggregateError--45a7bb96d5.md) · [AsyncDisposableStack](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack--cc0dd54993.md) · [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md) · [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) · [Error: cause](Web-JavaScript-Reference-Global_Objects-Error-cause--9fee4512c3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SuppressedError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/suppressederror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/suppressederror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.SuppressedError`

## Reference text

The **`SuppressedError`** object represents an error generated while handing another error. It is generated during resource disposal using [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md) or [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md).

Compared to [AggregateError](Web-JavaScript-Reference-Global_Objects-AggregateError--45a7bb96d5.md), `SuppressedError` represents an error that happened during the handling of another error, while `AggregateError` represents a list of unrelated errors. It is possible, though, for a `SuppressedError` to contain a chain of suppressed errors (`e.suppressed.suppressed.suppressed...`). It is also semantically different from [cause](Web-JavaScript-Reference-Global_Objects-Error-cause--9fee4512c3.md) because the error is not _caused_ by another error, but _happens when_ handling another error.

`SuppressedError` is a subclass of [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md).

## Constructor

- [SuppressedError()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SuppressedError/SuppressedError)
  - : Creates a new `SuppressedError` object.

## Instance properties

_Also inherits instance properties from its parent [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)_.

These properties are defined on `SuppressedError.prototype` and shared by all `SuppressedError` instances.

- [SuppressedError.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `SuppressedError` instances, the initial value is the [SuppressedError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SuppressedError/SuppressedError) constructor.
- [SuppressedError.prototype.name](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/name)
  - : Represents the name for the type of error. For `SuppressedError.prototype.name`, the initial value is `"SuppressedError"`.

> [!NOTE]
> `SuppressedError` never has the [cause](Web-JavaScript-Reference-Global_Objects-Error-cause--9fee4512c3.md) property, because the semantics of `cause` overlaps with `suppressed`.

These properties are own properties of each `SuppressedError` instance.

- [error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SuppressedError/error)
  - : A reference to the error that results in the suppression.
- [suppressed](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SuppressedError/suppressed)
  - : A reference to the error that is suppressed by `error`.

## Instance methods

_Inherits instance methods from its parent [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)_.

## Examples

### Catching a SuppressedError

A `SuppressedError` is thrown when an error occurs during [resource disposal](Web-JavaScript-Guide-Resource_management--b18dba96bc.md). Throwing an error causes scope cleanup, and each disposer during the cleanup can throw its own error. All these errors are collected into a chain of `SuppressedError` instances, with the original error as the `suppressed` property and the new error thrown by the next disposer as the `error` property.

```js
try {
  using resource1 = {
    [Symbol.dispose]() {
      throw new Error("resource1 disposal failed");
    },
  };
  using resource2 = {
    [Symbol.dispose]() {
      throw new Error("resource2 disposal failed");
    },
  };
  throw new TypeError("Original error");
} catch (e) {
  console.log(e instanceof SuppressedError); // true
  console.log(e.message); // "An error was suppressed during disposal"
  console.log(e.name); // "SuppressedError"
  console.log(e.error); // Error: resource1 disposal failed
  console.log(e.suppressed); // SuppressedError: An error was suppressed during disposal
  console.log(e.suppressed.error); // Error: resource2 disposal failed
  console.log(e.suppressed.suppressed); // TypeError: Original error
}
```

The chain looks like this:

```plain
     SuppressedError --suppressed--> SuppressedError --suppressed--> TypeError
            |                               |
          error                           error
            |                               |
            v                               v
resource1 disposal failed       resource2 disposal failed
 (Disposal happens later)       (Disposal happens earlier)
```

### Creating a SuppressedError

```js
try {
  throw new SuppressedError(
    new Error("New error"),
    new Error("Original error"),
    "Hello",
  );
} catch (e) {
  console.log(e instanceof SuppressedError); // true
  console.log(e.message); // "Hello"
  console.log(e.name); // "SuppressedError"
  console.log(e.error); // Error: "New error"
  console.log(e.suppressed); // Error: "Original error"
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SuppressedError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SuppressedError)

## See also

- [Polyfill of `SuppressedError` in `core-js`](https://github.com/zloirock/core-js#explicit-resource-management)
- [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)
- [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md)
- [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md)
- [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md)
- [AsyncDisposableStack](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack--cc0dd54993.md)
