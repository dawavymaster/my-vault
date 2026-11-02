---
title: MDN — Error() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/Error
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37108ab96f00c2d68f5a1a5e09113bb12af3c905d849f9ca23b37cb867a58ed5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 335
---

# MDN — Error() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) · [Error: cause](Web-JavaScript-Reference-Global_Objects-Error-cause--9fee4512c3.md) · [new](Web-JavaScript-Reference-Operators-new--d988be5629.md) · [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/Error) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/error/error/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/error/error/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Error.Error`

## Reference text

The **`Error()`** constructor creates [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) objects.

## Syntax

```js-nolint
new Error()
new Error(message)
new Error(message, options)
new Error(message, fileName)
new Error(message, fileName, lineNumber)

Error()
Error(message)
Error(message, options)
Error(message, fileName)
Error(message, fileName, lineNumber)
```

> [!NOTE]
> `Error()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Both create a new `Error` instance.

### Parameters

- `message` *[optional]*
  - : A human-readable description of the error.
- `options` *[optional]*
  - : An object that has the following properties:
    - `cause` *[optional]*
      - : A value indicating the specific cause of the error, reflected in the [cause](Web-JavaScript-Reference-Global_Objects-Error-cause--9fee4512c3.md) property. When catching and re-throwing an error with a more-specific or useful error message, this property can be used to pass the original error.
- `fileName` *[optional]* [Upstream template: non-standard_inline]
  - : The path to the file that raised this error, reflected in the [fileName](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/fileName) property. Defaults to the name of the file containing the code that called the `Error()` constructor.
- `lineNumber` *[optional]* [Upstream template: non-standard_inline]
  - : The line number within the file on which the error was raised, reflected in the [lineNumber](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/lineNumber) property. Defaults to the line number containing the `Error()` constructor invocation.

## Examples

### Function call or new construction

When `Error` is used like a function, that is without [new](Web-JavaScript-Reference-Operators-new--d988be5629.md), it will return an `Error` object.
Therefore, a mere call to `Error` will produce the same output that constructing an `Error` object via the `new` keyword would.

```js
const x = Error("I was created using a function call!");

// above has the same functionality as following
const y = new Error('I was constructed via the "new" keyword!');
```

### Rethrowing an error with a cause

It is sometimes useful to catch an error and re-throw it with a new message.
In this case you should pass the original error into the constructor for the new `Error`, as shown.

```js
try {
  frameworkThatCanThrow();
} catch (err) {
  throw new Error("New error message", { cause: err });
}
```

For a more detailed example see [Error > Differentiate between similar errors](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md).

### Omitting options argument

JavaScript only tries to read `options.cause` if `options` is an object — this avoids ambiguity with the other non-standard `Error(message, fileName, lineNumber)` signature, which requires the second parameter to be a string. If you omit `options`, pass a primitive value as `options`, or pass an object without the `cause` property, then the created `Error` object will have no `cause` property.

```js
// Omitting options
const error1 = new Error("Error message");
console.log("cause" in error1); // false

// Passing a primitive value
const error2 = new Error("Error message", "");
console.log("cause" in error2); // false

// Passing an object without a cause property
const error3 = new Error("Error message", { details: "http error" });
console.log("cause" in error3); // false
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/Error)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/Error)

## See also

- [Polyfill of `Error` with `cause` support in `core-js`](https://github.com/zloirock/core-js#ecmascript-error)
- [es-shims polyfill of Error `cause`](https://www.npmjs.com/package/error-cause)
- [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md)
- [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch)
- [Error causes](https://v8.dev/features/error-cause) on v8.dev (2021)
