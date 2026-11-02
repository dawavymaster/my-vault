---
title: 'MDN — SyntaxError: invalid assignment left-hand side'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_assignment_left-hand_side
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fad6f65212e5d30471d090f94bde23c894b59b8f9d3f7304741f59f109748225
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 326
---

# MDN — SyntaxError: invalid assignment left-hand side

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md) · [Optional chaining (?.)](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md) · [new](Web-JavaScript-Reference-Operators-new--d988be5629.md) · [super](Web-JavaScript-Reference-Operators-super--6affcd72ae.md) · [this](Web-JavaScript-Reference-Operators-this--623ce96d45.md) · [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_assignment_left-hand_side) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_assignment_left-hand_side/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_assignment_left-hand_side/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "invalid assignment left-hand side" occurs when there was an unexpected assignment somewhere. It may be triggered when a single `=` sign was used instead of `==` or `===`.

## Message

```plain
SyntaxError: Invalid left-hand side in assignment (V8-based)
SyntaxError: invalid assignment left-hand side (Firefox)
SyntaxError: Left side of assignment is not a reference. (Safari)

ReferenceError: Invalid left-hand side in assignment (V8-based)
ReferenceError: cannot assign to function call (Firefox)
ReferenceError: Left side of assignment is not a reference. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError) or [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError), depending on the syntax.

## What went wrong?

There was an unexpected assignment somewhere. This might be due to a mismatch of an [assignment operator](Web-JavaScript-Reference-Operators--acb6be4d83.md) and an [equality operator](Web-JavaScript-Reference-Operators--acb6be4d83.md), for example. While a single `=` sign assigns a value to a variable, the `==` or `===` operators compare a value.

## Examples

### Typical invalid assignments

```js-nolint example-bad
if (Math.PI + 1 = 3 || Math.PI + 1 = 4) {
  console.log("no way!");
}
// SyntaxError: invalid assignment left-hand side

const str = "Hello, "
+= "is it me "
+= "you're looking for?";
// SyntaxError: invalid assignment left-hand side
```

In the `if` statement, you want to use an equality operator (`===`), and for the string concatenation, the plus (`+`) operator is needed.

```js-nolint example-good
if (Math.PI + 1 === 3 || Math.PI + 1 === 4) {
  console.log("no way!");
}

const str = "Hello, "
  + "from the "
  + "other side!";
```

### Assignments producing ReferenceErrors

Invalid assignments don't always produce syntax errors. Sometimes the syntax is almost correct, but at runtime, the left-hand side expression evaluates to a _value_ instead of a _reference_, so the assignment is still invalid. Such errors occur later in execution, when the statement is actually executed.

```js-nolint example-bad
function foo() {
  return { a: 1 };
}
foo() = 1; // ReferenceError: invalid assignment left-hand side
```

Function calls, [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) calls, [`super()`](Web-JavaScript-Reference-Operators-super--6affcd72ae.md), and [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md) are all values instead of references. If you want to use them on the left-hand side, the assignment target needs to be a property of their produced values instead.

```js example-good
function foo() {
  return { a: 1 };
}
foo().a = 1;
```

> [!NOTE]
> In Firefox and Safari, the first example produces a `ReferenceError` in non-strict mode, and a `SyntaxError` in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md). Chrome throws a runtime `ReferenceError` for both strict and non-strict modes.

### Using optional chaining as assignment target

[Optional chaining](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md) is not a valid target of assignment.

```js-nolint example-bad
obj?.foo = 1; // SyntaxError: invalid assignment left-hand side
```

Instead, you have to first guard the nullish case.

```js example-good
if (obj) {
  obj.foo = 1;
}
```

## See also

- [Assignment operators](Web-JavaScript-Reference-Operators--acb6be4d83.md)
- [Equality operators](Web-JavaScript-Reference-Operators--acb6be4d83.md)
