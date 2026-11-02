---
title: MDN — Logical OR assignment (||=)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR_assignment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 10e39d8b1dbf308ac2559b917437a01900cb0d7845287a69c0c59e08a4470478
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 271
---

# MDN — Logical OR assignment (||=)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [Logical OR (||)](Web-JavaScript-Reference-Operators-Logical_OR--e6c0611adb.md) · [Nullish coalescing operator (??)](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md) · [Nullish coalescing assignment (??=)](Web-JavaScript-Reference-Operators-Nullish_coalescing_assignment--829ab4320d.md) · [Operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR_assignment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/logical_or_assignment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/logical_or_assignment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.logical_or_assignment`

## Reference text

The **logical OR assignment (`||=`)** operator only evaluates the right operand and assigns to the left if the left operand is [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md).

[MDN InteractiveExample — JavaScript Demo: Logical OR assignment (||=) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR_assignment)

```js interactive-example
const a = { duration: 50, title: "" };

a.duration ||= 10;
console.log(a.duration);
// Expected output: 50

a.title ||= "title is empty.";
console.log(a.title);
// Expected output: "title is empty."
```

## Syntax

```js-nolint
x ||= y
```

## Description

Logical OR assignment [_short-circuits_](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md), meaning that `x ||= y` is equivalent to `x || (x = y)`, except that the expression `x` is only evaluated once.

No assignment is performed if the left-hand side is not falsy, due to short-circuiting of the [logical OR](Web-JavaScript-Reference-Operators-Logical_OR--e6c0611adb.md) operator. For example, the following does not throw an error, despite `x` being `const`:

```js
const x = 1;
x ||= 2;
```

Neither would the following trigger the setter:

```js
const x = {
  get value() {
    return 1;
  },
  set value(v) {
    console.log("Setter called");
  },
};

x.value ||= 2;
```

In fact, if `x` is not falsy, `y` is not evaluated at all.

```js
const x = 1;
x ||= console.log("y evaluated");
// Logs nothing
```

## Examples

### Setting default content

If the "lyrics" element is empty, display a default value:

```js
document.getElementById("lyrics").textContent ||= "No lyrics.";
```

Here the short-circuit is especially beneficial, since the element will not be updated unnecessarily and won't cause unwanted side-effects such as additional parsing or rendering work, or loss of focus, etc.

Note: Pay attention to the value returned by the API you're checking against. If an empty string is returned (a [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) value), `||=` must be used, so that "No lyrics." is displayed instead of a blank space. However, if the API returns [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) or
[undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) in case of blank content, [`??=`](Web-JavaScript-Reference-Operators-Nullish_coalescing_assignment--829ab4320d.md) should be used instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR_assignment)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR_assignment)

## See also

- [Logical OR (`||`)](Web-JavaScript-Reference-Operators-Logical_OR--e6c0611adb.md)
- [Nullish coalescing operator (`??`)](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md)
- [Bitwise OR assignment (`|=`)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_OR_assignment)
- [Truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy)
- [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md)
