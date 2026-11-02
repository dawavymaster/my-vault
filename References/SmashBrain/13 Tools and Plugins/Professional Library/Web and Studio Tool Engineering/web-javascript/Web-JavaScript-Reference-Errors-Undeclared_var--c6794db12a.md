---
title: 'MDN — ReferenceError: assignment to undeclared variable "x"'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Undeclared_var
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f61397287b7581c11d68d504955b1491ad624b4bccc2826d692a14f63d83411
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — ReferenceError: assignment to undeclared variable "x"

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md) · [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md) · [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md) · [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Undeclared_var) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/undeclared_var/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/undeclared_var/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)-only exception "Assignment to undeclared variable" occurs when the value has been assigned to an undeclared variable.

## Message

```plain
ReferenceError: x is not defined (V8-based)
ReferenceError: assignment to undeclared variable x (Firefox)
ReferenceError: Can't find variable: x (Safari)
```

## Error type

[ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError) in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md) only.

## What went wrong?

You have an assignment of the form `x = ...`, but `x` has not been previously declared with the `var`, `let`, or `const` keyword.
This error occurs in [strict mode code](Web-JavaScript-Reference-Strict_mode--99e968080d.md) only.
In non-strict code, assignment to an undeclared variable implicitly creates a property on the global scope.

## Examples

### Invalid cases

In this case, the variable "bar" is an undeclared variable.

```js example-bad
function foo() {
  "use strict";
  bar = true;
}
foo(); // ReferenceError: assignment to undeclared variable bar
```

### Valid cases

To make "bar" a declared variable, you can add a [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md), [`const`](Web-JavaScript-Reference-Statements-var--473f77edc4.md), or [`var`](Web-JavaScript-Reference-Statements-var--473f77edc4.md) keyword in front of it.

```js example-good
function foo() {
  "use strict";
  const bar = true;
}
foo();
```

## See also

- [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)
- [`var`](Web-JavaScript-Reference-Statements-var--473f77edc4.md)
- [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md)
- [`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
