---
title: 'MDN — ReferenceError: "x" is not defined'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Not_defined
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 919fc8edd3f53ce4611ed55efe490828b39c9745fdd8f6011810bcb02bfce995
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
---

# MDN — ReferenceError: "x" is not defined

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scope](../glossary/Glossary-Scope--b99b598c9c.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Grammar and types](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Not_defined) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/not_defined/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/not_defined/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "_variable_ is not defined" occurs when there is a
non-existent variable referenced somewhere.

## Message

```plain
ReferenceError: "x" is not defined (V8-based & Firefox)
ReferenceError: Can't find variable: x (Safari)
```

## Error type

[ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError).

## What went wrong?

There is a non-existent variable referenced somewhere. This variable needs to be
declared, or you need to make sure it is available in your current script or [scope](../glossary/Glossary-Scope--b99b598c9c.md).

> [!NOTE]
> When loading a library (such as jQuery), make sure it is
> loaded before you access library variables, such as "$". Put the
> [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element that loads the library before your code that uses
> it.

## Examples

### Variable not declared

```js example-bad
foo.substring(1); // ReferenceError: foo is not defined
```

The "foo" variable isn't defined anywhere. It needs to be some string, so that the
[String.prototype.substring()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/substring) method will work.

```js example-good
const foo = "bar";
foo.substring(1); // "ar"
```

### Wrong scope

A variable needs to be available in the current context of execution. Variables defined
inside a [function](Web-JavaScript-Reference-Functions--89aa07a2e1.md) cannot be
accessed from anywhere outside the function, because the variable is defined only in the
scope of the function

```js example-bad
function numbers() {
  const num1 = 2;
  const num2 = 3;
  return num1 + num2;
}

console.log(num1); // ReferenceError num1 is not defined.
```

However, a function can access all variables and functions defined inside the scope in
which it is defined. In other words, a function defined in the global scope can access
all variables defined in the global scope.

```js example-good
const num1 = 2;
const num2 = 3;

function numbers() {
  return num1 + num2;
}

console.log(numbers()); // 5
```

## See also

- [Scope](../glossary/Glossary-Scope--b99b598c9c.md)
- [Declaring variables in the JavaScript Guide](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
- [Function scope in the JavaScript Guide](Web-JavaScript-Guide-Functions--4bf49778b1.md)
