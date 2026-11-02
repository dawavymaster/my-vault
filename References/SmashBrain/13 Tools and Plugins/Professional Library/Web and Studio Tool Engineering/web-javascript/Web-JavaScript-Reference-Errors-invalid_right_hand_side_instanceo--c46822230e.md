---
title: 'MDN — TypeError: invalid ''instanceof'' operand ''x'''
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/invalid_right_hand_side_instanceof_operand
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ca9505d379cbfa788b80230ef6c2b920027dfb45fc787c8d9af61348ba1e1be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — TypeError: invalid 'instanceof' operand 'x'

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [Function: prototype](Web-JavaScript-Reference-Global_Objects-Function-prototype--431c6692f8.md) · [Symbol.hasInstance](Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) · [typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/invalid_right_hand_side_instanceof_operand) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_right_hand_side_instanceof_operand/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_right_hand_side_instanceof_operand/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "invalid 'instanceof' operand" occurs when the right-hand side
operands of the [`instanceof` operator](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)
isn't used with a constructor object, i.e., an object which has a `prototype` property and is callable.

## Message

```plain
TypeError: Right-hand side of 'instanceof' is not an object (V8-based)
TypeError: invalid 'instanceof' operand "x" (Firefox)
TypeError: Right hand side of instanceof is not an object (Safari)

TypeError: Right-hand side of 'instanceof' is not callable (V8-based)
TypeError: x is not a function (Firefox)
TypeError: x is not a function. (evaluating 'x instanceof y') (Safari)

TypeError: Function has non-object prototype 'undefined' in instanceof check (V8-based)
TypeError: 'prototype' property of x is not an object (Firefox)
TypeError: instanceof called on an object with an invalid prototype property. (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

## What went wrong?

The [`instanceof` operator](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) expects
the right-hand-side operands to be a constructor object,
i.e., an object which has a `prototype` property and is callable. It can also be an object with a [`Symbol.hasInstance`](Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md) method. This error can occur if:

- The right-hand side operand is not an object.
- The right-hand side operand is not a callable and it has no `Symbol.hasInstance` method.
- The right-hand side operand is a callable, but its [`prototype`](Web-JavaScript-Reference-Global_Objects-Function-prototype--431c6692f8.md) property is not an object. (For example, [arrow functions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) do not have a `prototype` property.)

## Examples

### instanceof vs. typeof

```js example-bad
"test" instanceof ""; // TypeError: invalid 'instanceof' operand ""
42 instanceof 0; // TypeError: invalid 'instanceof' operand 0

function Foo() {}
const f = Foo(); // Foo() is called and returns undefined
const x = new Foo();

x instanceof f; // TypeError: invalid 'instanceof' operand f
x instanceof x; // TypeError: x is not a function
```

To fix these errors, you will either need to replace
the [`instanceof` operator](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)
with the [`typeof` operator](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md),
or to make sure you use the function name, instead of the result of its evaluation.

```js example-good
typeof "test" === "string"; // true
typeof 42 === "number"; // true

function Foo() {}
const f = Foo; // Do not call Foo.
const x = new Foo();

x instanceof f; // true
x instanceof Foo; // true
```

## See also

- [`instanceof`](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)
- [`typeof`](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md)
