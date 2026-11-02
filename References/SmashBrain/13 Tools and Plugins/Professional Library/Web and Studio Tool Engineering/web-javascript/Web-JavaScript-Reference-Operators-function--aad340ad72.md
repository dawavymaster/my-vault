---
title: MDN — function* expression
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/function*
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ac774b9997d48f2d74c7a52b1665acbf4de485448afbeef5c1c3fef8201bb6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 311
---

# MDN — function* expression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md) · [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) · [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/function*) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/function_star_/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/function_star_/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.generator_function`

## Reference text

The **`function*`** keyword can be used to define a generator function inside an expression.

You can also define generator functions using the [`function*` declaration](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md).

[MDN InteractiveExample — JavaScript Demo: function* expression](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/function*)

```js interactive-example
const foo = function* () {
  yield "a";
  yield "b";
  yield "c";
};

let str = "";
for (const val of foo()) {
  str += val;
}

console.log(str);
// Expected output: "abc"
```

## Syntax

```js-nolint
function* (param0) {
  statements
}
function* (param0, param1) {
  statements
}
function* (param0, param1, /* …, */ paramN) {
  statements
}

function* name(param0) {
  statements
}
function* name(param0, param1) {
  statements
}
function* name(param0, param1, /* …, */ paramN) {
  statements
}
```

> [!NOTE]
> An [expression statement](Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md) cannot begin with the keyword `function` to avoid ambiguity with a [`function*` declaration](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md). The `function` keyword only begins an expression when it appears in a context that cannot accept statements.

### Parameters

- `name` *[optional]*
  - : The function name. Can be omitted, in which case the function is _anonymous_. The name is only local to the function body.
- `paramN` *[optional]*
  - : The name of a formal parameter for the function. For the parameters' syntax, see the [Functions reference](Web-JavaScript-Guide-Functions--4bf49778b1.md).
- `statements` *[optional]*
  - : The statements which comprise the body of the function.

## Description

A `function*` expression is very similar to, and has almost the same syntax as, a [`function*` declaration](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md). The main difference between a `function*` expression and a `function*` declaration is the _function name_, which can be omitted in `function*` expressions to create _anonymous_ functions. A `function*` expression can be used as an [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) (Immediately Invoked Function Expression) which runs as soon as it is defined, allowing you to create an ad-hoc [iterable iterator object](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). See also the chapter about [functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) for more information.

## Examples

### Using function\* expression

The following example defines an unnamed generator function and assigns it to `x`. The function yields the square of its argument:

```js
const x = function* (y) {
  yield y * y;
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/function*)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/function*)

## See also

- [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [function*](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
- [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)
- [yield*](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md)
