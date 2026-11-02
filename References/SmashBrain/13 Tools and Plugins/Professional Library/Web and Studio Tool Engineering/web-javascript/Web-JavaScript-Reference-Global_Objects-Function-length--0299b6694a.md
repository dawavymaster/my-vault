---
title: 'MDN — Function: length'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/length
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: daca044b539dcd179735b92305695054a795757ca3750d7c93a4d18fd48f5cca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — Function: length

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md) · [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) · [Destructuring](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/length) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/length/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/length/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-data-property`
- browser-compat: `javascript.builtins.Function.length`

## Reference text

The **`length`** data property of a [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) instance indicates the number of parameters expected by the function.

[MDN InteractiveExample — JavaScript Demo: Function: length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/length)

```js interactive-example
function func1() {}

function func2(a, b) {}

console.log(func1.length);
// Expected output: 0

console.log(func2.length);
// Expected output: 2
```

## Value

A number.

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/length)

## Description

A [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) object's `length` property indicates how many arguments the function expects, i.e., the number of formal parameters:

- Only parameters before the first one with a [default value](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md) are counted.
- A [destructuring pattern](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md) counts as a single parameter.
- The [rest parameter](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md) is excluded.

By contrast, [arguments.length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Functions/arguments/length) is local to a function and provides the number of arguments actually passed to the function.

The [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) constructor is itself a `Function` object. Its `length` data property has a value of `1`.

Due to historical reasons, `Function.prototype` is a callable itself. The `length` property of `Function.prototype` has a value of `0`.

## Examples

### Using function length

```js
console.log(Function.length); // 1

console.log((() => {}).length); // 0
console.log(((a) => {}).length); // 1
console.log(((a, b) => {}).length); // 2 etc.

console.log(((...args) => {}).length);
// 0, rest parameter is not counted

console.log(((a, b = 1, c) => {}).length);
// 1, only parameters before the first one with
// a default value are counted

console.log((({ a, b }, [c, d]) => {}).length);
// 2, destructuring patterns each count as
// a single parameter
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/length)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/length)

## See also

- [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)
