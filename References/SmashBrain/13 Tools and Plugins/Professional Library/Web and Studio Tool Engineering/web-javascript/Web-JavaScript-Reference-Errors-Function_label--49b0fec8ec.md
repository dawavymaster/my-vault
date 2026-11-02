---
title: 'MDN — SyntaxError: functions cannot be labelled'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Function_label
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 057da6d17319334ff349c2435086b700d3351e40924029f930196cef30d08065
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 359
---

# MDN — SyntaxError: functions cannot be labelled

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [Method definitions](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md) · [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md) · [Labeled statement](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md) · [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Function_label) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/function_label/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/function_label/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

<!-- cSpell:ignore labelled -->

The JavaScript exception "functions cannot be labelled" occurs when a [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md) declaration has a [label](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md) before it.

## Message

```plain
SyntaxError: In non-strict mode code, functions can only be declared at top level, inside a block, or as the body of an if statement. (V8-based)
SyntaxError: In strict mode code, functions can only be declared at top level or inside a block. (V8-based)
SyntaxError: Generators can only be declared at the top level or inside a block. (V8-based)
SyntaxError: Async functions can only be declared at the top level or inside a block. (V8-based)

SyntaxError: functions can only be labelled inside blocks (Firefox)
SyntaxError: functions cannot be labelled (Firefox)
SyntaxError: generator functions cannot be labelled (Firefox)
SyntaxError: async function declarations can't appear in single-statement context (Firefox)

SyntaxError: Unexpected keyword 'function'. Function declarations are only allowed inside block statements or at the top level of a program. (Safari)
SyntaxError: Function declarations are only allowed inside blocks or switch statements in strict mode. (Safari)
SyntaxError: Unexpected token '*'. Cannot use generator function declaration in single-statement context. (Safari)
SyntaxError: Unexpected keyword 'function'. Cannot use async function declaration in single-statement context. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

Function declarations are never supposed to be labeled, because labels should only apply to statements, not declarations. There's no way to actually jump to this label. However, due to some legacy JavaScript syntax rules, the error condition is a bit more complicated than necessary:

- In [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md), function declarations are never allowed to be labeled.
- In non-strict mode, function declarations are allowed to be labeled, but not when the function is the sole statement of an `if` statement (which itself is a deprecated feature).
- Async functions, generator functions, and async generator functions are never allowed to be labeled.

The error message may say something along the lines of "invalid place for a function declaration to appear", because when the parser sees a label, it expects a statement to follow, and a function declaration is not a statement. It depends on whether the error's perspective is that a label cannot be followed by a function, or that a function cannot be preceded by a label.

## Examples

### Misparsed object literal

While it's possible that you actually expect the label to do _something_ along the lines of being a jump target, usually you didn't intend for it to be a label. The most common case is you actually want it to be a property key in an object literal:

```js-nolint example-bad
const createObj = () => {
  greet: function greet() { // SyntaxError: functions cannot be labelled
    console.log("Hello");
  }
};
```

Here, `{...}` is actually not an object literal, but is instead the block body of the [arrow function](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md), so `greet:` becomes a label. To fix this, you need to wrap the object literal in parentheses:

```js-nolint example-good
const createObj = () => ({
  greet: function greet() {
    console.log("Hello");
  },
});
```

You may also want to use the [method syntax](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md) for object literals, which avoids this pitfall:

```js example-good
const createObj = () => ({
  greet() {
    console.log("Hello");
  },
});
```

## See also

- [Labeled statement](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md)
- [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)
- [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md)
