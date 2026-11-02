---
title: MDN — Error
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e46e670ebeb6b41682fd16e4e728fb421ac448e4f11bb898a16532e1fce2b4ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 928
---

# MDN — Error

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: structuredClone() method](../web-api/Web-API-Window-structuredClone--2aa816b89e.md) · [Worker](../web-api/Web-API-Worker--631c914a06.md) · [Worker: postMessage() method](../web-api/Web-API-Worker-postMessage--ae9f29577b.md) · [Control flow and error handling](Web-JavaScript-Guide-Control_flow_and_error_handling--5f7406beaf.md) · [AggregateError](Web-JavaScript-Reference-Global_Objects-AggregateError--45a7bb96d5.md) · [Error() constructor](Web-JavaScript-Reference-Global_Objects-Error-Error--195bf88491.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/error/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/error/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Error`

## Reference text

**`Error`** objects are thrown when runtime errors occur. The `Error` object can also be used as a base object for user-defined exceptions. See below for standard built-in error types.

## Description

Runtime errors result in new `Error` objects being created and thrown.

`Error` is a [serializable object](https://developer.mozilla.org/en-US/docs/Glossary/serializable%20object), so it can be cloned with [structuredClone()](../web-api/Web-API-Window-structuredClone--2aa816b89e.md) or copied between [Workers](../web-api/Web-API-Worker--631c914a06.md) using [postMessage()](../web-api/Web-API-Worker-postMessage--ae9f29577b.md).

### Error types

Besides the generic `Error` constructor, there are other core error constructors in JavaScript. For client-side exceptions, see [Exception handling statements](Web-JavaScript-Guide-Control_flow_and_error_handling--5f7406beaf.md).

- [EvalError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/EvalError)
  - : Creates an instance representing an error that occurs regarding the global function [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md).
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Creates an instance representing an error that occurs when a numeric variable or parameter is outside its valid range.
- [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError)
  - : Creates an instance representing an error that occurs when de-referencing an invalid reference.
- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Creates an instance representing a syntax error.
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Creates an instance representing an error that occurs when a variable or parameter is not of a valid type.
- [URIError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/URIError)
  - : Creates an instance representing an error that occurs when [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md) or [decodeURI()](Web-JavaScript-Reference-Global_Objects-decodeURI--403a121960.md) are passed invalid parameters.
- [AggregateError](Web-JavaScript-Reference-Global_Objects-AggregateError--45a7bb96d5.md)
  - : Creates an instance representing several errors wrapped in a single error when multiple errors need to be reported by an operation, for example by [Promise.any()](Web-JavaScript-Reference-Global_Objects-Promise-any--40bb297d47.md).
- [InternalError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/InternalError) [Upstream template: non-standard_inline]
  - : Creates an instance representing an error that occurs when an internal error in the JavaScript engine is thrown. E.g. "too much recursion".

## Constructor

- [Error()](Web-JavaScript-Reference-Global_Objects-Error-Error--195bf88491.md)
  - : Creates a new `Error` object.

## Static properties

- [Error.stackTraceLimit](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/stackTraceLimit) [Upstream template: non-standard_inline]
  - : A non-standard numerical property that limits how many stack frames to include in an error stack trace.

## Static methods

- [Error.captureStackTrace()](Web-JavaScript-Reference-Global_Objects-Error-captureStackTrace--c86a1df736.md)
  - : A non-standard function that creates the [stack](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/stack) property on the provided object.
- [Error.isError()](Web-JavaScript-Reference-Global_Objects-Error-isError--8b04d12c37.md)
  - : Returns `true` if the argument is an error, or `false` otherwise.
- `Error.prepareStackTrace()` [Upstream template: non-standard_inline] *[optional]*
  - : A non-standard function that, if provided by user code, is called by the JavaScript engine for thrown exceptions, allowing the user to provide custom formatting for stack traces. See the [V8 Stack Trace API](https://v8.dev/docs/stack-trace-api#customizing-stack-traces) docs.

## Instance properties

These properties are defined on `Error.prototype` and shared by all `Error` instances.

- [Error.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Error` instances, the initial value is the [Error](Web-JavaScript-Reference-Global_Objects-Error-Error--195bf88491.md) constructor.
- [Error.prototype.name](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/prototype/name)
  - : Represents the name for the type of error. For `Error.prototype.name`, the initial value is `"Error"`. Subclasses like [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) and [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError) provide their own `name` properties.
- [Error.prototype.stack](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/prototype/stack) [Upstream template: non-standard_inline]
  - : A non-standard property for a stack trace.

These properties are own properties of each `Error` instance.

- [cause](Web-JavaScript-Reference-Global_Objects-Error-cause--9fee4512c3.md)
  - : Error cause indicating the reason why the current error is thrown — usually another caught error. For user-created `Error` objects, this is the value provided as the `cause` property of the constructor's second argument.
- [columnNumber](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/columnNumber) [Upstream template: non-standard_inline]
  - : A non-standard Mozilla property for the column number in the line that raised this error.
- [fileName](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/fileName) [Upstream template: non-standard_inline]
  - : A non-standard Mozilla property for the path to the file that raised this error.
- [lineNumber](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/lineNumber) [Upstream template: non-standard_inline]
  - : A non-standard Mozilla property for the line number in the file that raised this error.
- [message](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/message)
  - : Error message. For user-created `Error` objects, this is the string provided as the constructor's first argument.

## Instance methods

- [Error.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/prototype/toString)
  - : Returns a string representing the specified object. Overrides the [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString) method.

## Examples

### Throwing a generic error

Usually you create an `Error` object with the intention of raising it using the [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md) keyword.
You can handle the error using the [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch) construct:

```js
try {
  throw new Error("Whoops!");
} catch (e) {
  console.error(`${e.name}: ${e.message}`);
}
```

### Handling a specific error type

You can choose to handle only specific error types by testing the error type with the [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) keyword:

```js
try {
  foo.bar();
} catch (e) {
  if (e instanceof EvalError) {
    console.error(`${e.name}: ${e.message}`);
  } else if (e instanceof RangeError) {
    console.error(`${e.name}: ${e.message}`);
  }
  // etc.
  else {
    // If none of our cases matched leave the Error unhandled
    throw e;
  }
}
```

### Differentiate between similar errors

Sometimes a block of code can fail for reasons that require different handling, but which throw very similar errors (i.e., with the same type and message).

If you don't have control over the original errors that are thrown, one option is to catch them and throw new `Error` objects that have more specific messages.
The original error should be passed to the new `Error` in the constructor's [`options`](Web-JavaScript-Reference-Global_Objects-Error-Error--195bf88491.md) parameter as its `cause` property. This ensures that the original error and stack trace are available to higher-level try/catch blocks.

The example below shows this for two methods that would otherwise fail with similar errors (`doFailSomeWay()` and `doFailAnotherWay()`):

```js
function doWork() {
  try {
    doFailSomeWay();
  } catch (err) {
    throw new Error("Failed in some way", { cause: err });
  }
  try {
    doFailAnotherWay();
  } catch (err) {
    throw new Error("Failed in another way", { cause: err });
  }
}

try {
  doWork();
} catch (err) {
  switch (err.message) {
    case "Failed in some way":
      handleFailSomeWay(err.cause);
      break;
    case "Failed in another way":
      handleFailAnotherWay(err.cause);
      break;
  }
}
```

> [!NOTE]
> If you are making a library, you should prefer to use error cause to discriminate between different errors emitted — rather than asking your consumers to parse the error message. See the [error cause page](Web-JavaScript-Reference-Global_Objects-Error-cause--9fee4512c3.md) for an example.

[Custom error types](#custom_error_types) can also use the `cause` property, provided the subclasses' constructor passes the `options` parameter when calling `super()`. The `Error()` base class constructor will read `options.cause` and define the `cause` property on the new error instance.

```js
class MyError extends Error {
  constructor(message, options) {
    // Need to pass `options` as the second parameter to install the "cause" property.
    super(message, options);
  }
}

console.log(new MyError("test", { cause: new Error("cause") }).cause);
// Error: cause
```

### Custom error types

You might want to define your own error types deriving from `Error` to be able to `throw new MyError()` and use `instanceof MyError` to check the kind of error in the exception handler. This results in cleaner and more consistent error handling code.

See ["What's a good way to extend Error in JavaScript?"](https://stackoverflow.com/questions/1382107/whats-a-good-way-to-extend-error-in-javascript) on Stack Overflow for an in-depth discussion.

> [!WARNING]
> Builtin subclassing cannot be reliably transpiled to pre-ES6 code, because there's no way to construct the base class with a particular `new.target` without [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md). You need [additional configuration](https://github.com/loganfsmyth/babel-plugin-transform-builtin-extend) or manually call [Object.setPrototypeOf(this, CustomError.prototype)](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md) at the end of the constructor; otherwise, the constructed instance will not be a `CustomError` instance. See [the TypeScript FAQ](https://github.com/microsoft/TypeScript/wiki/FAQ#why-doesnt-extending-built-ins-like-error-array-and-map-work) for more information.

> [!NOTE]
> Some browsers include the `CustomError` constructor in the stack trace when using ES2015 classes.

```js
class CustomError extends Error {
  constructor(foo = "bar", ...params) {
    // Pass remaining arguments (including vendor specific ones) to parent constructor
    super(...params);

    // Maintains proper stack trace for where our error was thrown (non-standard)
    if (Error.captureStackTrace) {
      Error.captureStackTrace(this, CustomError);
    }

    this.name = "CustomError";
    // Custom debugging information
    this.foo = foo;
    this.date = new Date();
  }
}

try {
  throw new CustomError("baz", "bazMessage");
} catch (e) {
  console.error(e.name); // CustomError
  console.error(e.foo); // baz
  console.error(e.message); // bazMessage
  console.error(e.stack); // stack trace
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)

## See also

- [Polyfill of `Error` with `cause` support in `core-js`](https://github.com/zloirock/core-js#ecmascript-error)
- [es-shims polyfill of Error `cause`](https://www.npmjs.com/package/error-cause)
- [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md)
- [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch)
- [Stack trace API](https://v8.dev/docs/stack-trace-api) in the V8 docs
