---
title: MDN — Error.isError()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/isError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3f75318784e3ded45f63dba965cf28c89d876952e4708ab07b4b7c70f4839d5a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — Error.isError()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) · [Array.isArray()](Web-JavaScript-Reference-Global_Objects-Array-isArray--50c221d0ad.md) · [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) · [Error() constructor](Web-JavaScript-Reference-Global_Objects-Error-Error--195bf88491.md) · [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) · [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/isError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/error/iserror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/error/iserror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Error.isError`

## Reference text

The **`Error.isError()`** static method determines whether the passed value is an [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md).

## Syntax

```js-nolint
Error.isError(value)
```

### Parameters

- `value`
  - : The value to be checked.

### Return value

`true` if `value` is an [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md); otherwise, `false`.

## Description

`Error.isError()` checks if the passed value is an [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md). It does so by performing a _branded check_ for a private field initialized by the [Error()](Web-JavaScript-Reference-Global_Objects-Error-Error--195bf88491.md) constructor.
This is the same mechanism used by [Array.isArray()](Web-JavaScript-Reference-Global_Objects-Array-isArray--50c221d0ad.md), which is in turn similar to the mechanism used by the [`in`](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) operator.

It is a more robust alternative to [`instanceof Error`](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) because it avoids false positives and false negatives:

- `Error.isError()` rejects values that aren't actual `Error` instances, even if they have `Error.prototype` in their prototype chain — `instanceof Error` would accept these as it does check the prototype chain.
- `Error.isError()` accepts `Error` objects constructed in another realm — `instanceof Error` returns `false` for these because the identity of the `Error` constructor is different across realms.

`Error.isError()` returns `true` for [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) instances. This is because, although `DOMException` is not specified as a real subclass of `Error` (the `Error` constructor is not the prototype of the `DOMException` constructor), `DOMException` still behaves like `Error` for all branded checking purposes.

## Examples

### Using Error.isError()

```js
// all following calls return true
Error.isError(new Error());
Error.isError(new TypeError());
Error.isError(new DOMException());
try {
  1 + 1n;
} catch (e) {
  console.log(Error.isError(e)); // The operation threw a TypeError, so this returns true
}

// all following calls return false
Error.isError();
Error.isError({});
Error.isError(null);
Error.isError(undefined);
Error.isError(17);
Error.isError("Error");
Error.isError(true);
Error.isError(false);
// This is not an error, because the object does not have the private field
// initialized by the Error constructor
Error.isError({ __proto__: Error.prototype });
```

### instanceof vs. Error.isError()

When checking for `Error` instance, `Error.isError()` is preferred over `instanceof` because it works across realms.

```js
const iframe = document.createElement("iframe");
document.body.appendChild(iframe);
const xError = window.frames[window.frames.length - 1].Error;
const error = new xError();

// Correctly checking for Error
Error.isError(error); // true
// The prototype of error is xError.prototype, which is a
// different object from Error.prototype
error instanceof Error; // false
```

### Normalizing caught errors

You can use `Error.isError()` to detect if the caught value is an error and normalize it to an error object.

```js
try {
  throw "Oops; this is not an Error object";
} catch (e) {
  if (!Error.isError(e)) {
    e = new Error(e);
  }
  console.error(e.message);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/isError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/isError)

## See also

- [Polyfill of `Error.isError` in `core-js`](https://github.com/zloirock/core-js#erroriserror)
- [es-shims polyfill of `Error.isError`](https://www.npmjs.com/package/error.iserror)
- [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)
