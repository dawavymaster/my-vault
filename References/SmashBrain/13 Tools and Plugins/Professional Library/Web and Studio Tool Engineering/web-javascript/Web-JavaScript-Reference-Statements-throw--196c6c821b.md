---
title: MDN — throw
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/throw
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fec132307c85e33e7ca44f032e5e5ba0ba09911211eb441f5e62ec7031152b58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 337
---

# MDN — throw

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) · [Control flow and error handling](Web-JavaScript-Guide-Control_flow_and_error_handling--5f7406beaf.md) · [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) · [Promise() constructor](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/throw) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/throw/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/throw/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.throw`

## Reference text

The **`throw`** statement throws a user-defined exception. Execution of the current function will stop (the statements after `throw` won't be executed), and control will be passed to the first [`catch`](Web-JavaScript-Reference-Statements-try-catch--146f024942.md) block in the call stack. If no `catch` block exists among caller functions, the program will terminate.

[MDN InteractiveExample — JavaScript Demo: throw statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/throw)

```js interactive-example
function getRectArea(width, height) {
  if (isNaN(width) || isNaN(height)) {
    throw new Error("Parameter is not a number!");
  }
}

try {
  getRectArea(3, "A");
} catch (e) {
  console.error(e);
  // Expected output: Error: Parameter is not a number!
}
```

## Syntax

```js-nolint
throw expression;
```

- `expression`
  - : The expression to throw.

## Description

The `throw` statement is valid in all contexts where statements can be used. Its execution generates an exception that penetrates through the call stack. For more information on error bubbling and handling, see [Control flow and error handling](Web-JavaScript-Guide-Control_flow_and_error_handling--5f7406beaf.md).

The `throw` keyword can be followed by any kind of expression, for example:

```js
throw error; // Throws a previously defined value (e.g. within a catch block)
throw new Error("Required"); // Throws a new Error object
```

In practice, the exception you throw should _always_ be an [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) object or an instance of an `Error` subclass, such as [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md). This is because code that catches the error may expect certain properties, such as [message](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/message), to be present on the caught value. For example, web APIs typically throw [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) instances, which inherit from `Error.prototype`.

### Automatic semicolon insertion

The syntax forbids line terminators between the `throw` keyword and the expression to be thrown.

```js-nolint example-bad
throw
new Error();
```

The code above is transformed by [automatic semicolon insertion (ASI)](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) into:

```js-nolint
throw;
new Error();
```

This is invalid code, because unlike [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md), `throw` must be followed by an expression.

To avoid this problem (to prevent ASI), you could use parentheses:

```js-nolint
throw (
  new Error()
);
```

## Examples

### Throwing a user-defined error

This example defines a function that throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the input is not of the expected type.

```js
function isNumeric(x) {
  return ["number", "bigint"].includes(typeof x);
}

function sum(...values) {
  if (!values.every(isNumeric)) {
    throw new TypeError("Can only add numbers");
  }
  return values.reduce((a, b) => a + b);
}

console.log(sum(1, 2, 3)); // 6
try {
  sum("1", "2");
} catch (e) {
  console.error(e); // TypeError: Can only add numbers
}
```

### Throwing an existing object

This example calls a callback-based async function, and throws an error if the callback receives an error.

```js
readFile("foo.txt", (err, data) => {
  if (err) {
    throw err;
  }
  console.log(data);
});
```

Errors thrown this way are not catchable by the caller and will cause the program to crash unless (a) the `readFile` function itself catches the error, or (b) the program is running in a context that catches top-level errors. You can handle errors more naturally by using the [Promise()](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) constructor.

```js
function readFilePromise(path) {
  return new Promise((resolve, reject) => {
    readFile(path, (err, data) => {
      if (err) {
        reject(err);
      }
      resolve(data);
    });
  });
}

try {
  const data = await readFilePromise("foo.txt");
  console.log(data);
} catch (err) {
  console.error(err);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/throw)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/throw)

## See also

- [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch)
- [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)
