---
title: 'MDN — SyntaxError: function statement requires a name'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Unnamed_function_statement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4a35e8c46ff2a379b0c2b500e5935be2d49a0f9b04278e04740c18e887e8ea83
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 334
---

# MDN — SyntaxError: function statement requires a name

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Method definitions](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md) · [function expression](Web-JavaScript-Reference-Operators-function--a458c48745.md) · [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md) · [Labeled statement](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Unnamed_function_statement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/unnamed_function_statement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/unnamed_function_statement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "function statement requires a name" occurs
when there is a [function statement](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
in the code that requires a name.

## Message

```plain
SyntaxError: Function statements require a function name (V8-based)
SyntaxError: function statement requires a name (Firefox)
SyntaxError: Function statements must have a name. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

There is a [function statement](Web-JavaScript-Reference-Statements-function--10e92f578e.md) in the code that requires a name.
You'll need to check how functions are defined and if you need to provide a name for it, or if the function in question needs to be a function expression, an [IIFE](../glossary/Glossary-IIFE--6942520cf1.md), or if the function code is placed correctly in this context at all.

## Examples

### Statements vs. expressions

A _[function statement](Web-JavaScript-Reference-Statements-function--10e92f578e.md)_ (or _function declaration_) requires a name.
This won't work:

```js-nolint example-bad
function () {
  return "Hello world";
}
// SyntaxError: function statement requires a name
```

You can use a [function expression](Web-JavaScript-Reference-Operators-function--a458c48745.md) (assignment) instead:

```js example-good
const greet = function () {
  return "Hello world";
};
```

If your function is intended to be an [IIFE](https://en.wikipedia.org/wiki/Immediately-invoked_function_expression) (Immediately Invoked Function Expression, which is a function that runs as soon as it is defined) you will need to add a few more braces:

```js example-good
(function () {
  // …
})();
```

### Labeled functions

[Labels](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md) are an entirely different feature from function names. You can't use a label as a function name.

```js-nolint example-bad
function Greeter() {
  german: function () {
    return "Moin";
  }
}
// SyntaxError: function statement requires a name
```

In addition, labeled function declarations themselves are a deprecated feature. Use regular function declarations instead.

```js example-good
function Greeter() {
  function german() {
    return "Moin";
  }
}
```

### Object methods

If you intended to create a method of an object, you will need to create an object.
The following syntax without a name after the `function` keyword is valid then.

```js example-good
const greeter = {
  german: function () {
    return "Moin";
  },
};
```

You can also use the [method syntax](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md).

```js
const greeter = {
  german() {
    return "Moin";
  },
};
```

### Callback syntax

Also, check your syntax when using callbacks.
Braces and commas can quickly get confusing.

```js-nolint example-bad
promise.then(
  function () {
    console.log("success");
  });
  function () {
    console.log("error");
}
// SyntaxError: function statement requires a name
```

Correct would be:

```js example-good
promise.then(
  function () {
    console.log("success");
  },
  function () {
    console.log("error");
  },
);
```

## See also

- [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) guide
- [`function`](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [`function` expression](Web-JavaScript-Reference-Operators-function--a458c48745.md)
- [IIFE](../glossary/Glossary-IIFE--6942520cf1.md)
- [Labeled statement](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md)
