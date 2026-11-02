---
title: MDN — IIFE
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/IIFE
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 124262a5f3824f0615134e0b1797d9b9b0322eccc1828c3bfd4b379c5865ab3c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
---

# MDN — IIFE

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Function](Glossary-Function--85371a7081.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [Scope](Glossary-Scope--b99b598c9c.md) · [Comma operator (,)](../web-javascript/Web-JavaScript-Reference-Operators-Comma_operator--292c2a3446.md) · [Grouping operator ( )](../web-javascript/Web-JavaScript-Reference-Operators-Grouping--ce973b9f2b.md) · [async function expression](../web-javascript/Web-JavaScript-Reference-Operators-async_function--2250bead35.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/IIFE) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/iife/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/iife/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An **IIFE** (Immediately Invoked Function Expression) is an idiom in which a [JavaScript](Glossary-JavaScript--f7bd363848.md) [function](Glossary-Function--85371a7081.md) runs as soon as it is defined. It is also known as a _self-executing anonymous function_. The name IIFE is promoted by Ben Alman in [his blog](https://benalman.com/news/2010/11/immediately-invoked-function-expression/#iife).

```js
// standard IIFE
(function () {
  // statements…
})();

// arrow function variant
(() => {
  // statements…
})();

// async IIFE
(async () => {
  // statements…
})();
```

It contains two major parts:

1. A [function _expression_](../web-javascript/Web-JavaScript-Reference-Operators-function--a458c48745.md). This usually needs to be [enclosed in parentheses](../web-javascript/Web-JavaScript-Reference-Operators-Grouping--ce973b9f2b.md) in order to be parsed correctly.
2. Immediately _calling_ the function expression. Arguments may be provided, though IIFEs without arguments are more common.

IIFEs are a common pattern used to execute arbitrarily many statements in their own scope (and possibly return a value), in a location that requires a single expression. They are similar to, but much more powerful than, the [comma operator](../web-javascript/Web-JavaScript-Reference-Operators-Comma_operator--292c2a3446.md), which can only execute multiple expressions and, therefore, does not provide a way to use local variables or control flow statements.

Use cases of IIFEs include:

- Avoiding polluting the global namespace by creating a new [scope](Glossary-Scope--b99b598c9c.md).
- Creating a new async context to use [await](../web-javascript/Web-JavaScript-Reference-Operators-await--a592a78f72.md) in a non-async context.
- Computing values with complex logic, such as using multiple statements as a single expression.

For code examples, see the [`function` expression](../web-javascript/Web-JavaScript-Reference-Operators-function--a458c48745.md) and [`async function` expression](../web-javascript/Web-JavaScript-Reference-Operators-async_function--2250bead35.md) reference pages.

## See also

- [IIFE](https://en.wikipedia.org/wiki/Immediately-invoked_function_expression) (Wikipedia)
- [Comma operator](../web-javascript/Web-JavaScript-Reference-Operators-Comma_operator--292c2a3446.md)
- Related glossary terms:
  - [Function](Glossary-Function--85371a7081.md)
