---
title: MDN — Method
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Method
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 60bccc55abfda2e6ac1b5841416bd6474fd2cd0524fbfd20e12c0c3b5deb9efa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — Method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Function](Glossary-Function--85371a7081.md) · [Object](Glossary-Object--3d53027861.md) · [JavaScript reference](../web-javascript/Web-JavaScript-Reference--e79955d7b9.md) · [Arrow function expressions](../web-javascript/Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [Method definitions](../web-javascript/Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md) · [Function.prototype.bind()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-bind--1308aa3bc0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Method) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/method/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/method/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **method** is a [function](Glossary-Function--85371a7081.md) which is a [property](https://developer.mozilla.org/en-US/docs/Glossary/property) of an [object](Glossary-Object--3d53027861.md). There are two kinds of methods: _instance methods_ which are built-in tasks performed by an object instance, or _[static methods](https://developer.mozilla.org/en-US/docs/Glossary/static%20method)_ which are tasks that are called directly on an object constructor.

> [!NOTE]
> In JavaScript functions themselves are objects, so, in that context, a method is actually an [object reference](https://developer.mozilla.org/en-US/docs/Glossary/object%20reference) to a function.

When `F` is said to be a _method_ of `O`, it often means that `F` uses `O` as its [`this`](../web-javascript/Web-JavaScript-Reference-Operators-this--623ce96d45.md) binding. Function properties that do not have different behaviors based on their `this` value (or those that don't have a dynamic `this` binding at all — like [bound functions](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-bind--1308aa3bc0.md) and [arrow functions](../web-javascript/Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md)) may not be universally recognized as methods.

## See also

- [Method (computer programming)](https://en.wikipedia.org/wiki/Method_(computer_programming)) in Wikipedia
- [Defining a method in JavaScript](../web-javascript/Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md) (comparison of the traditional syntax and the new shorthand)
- [List of JavaScript built-in methods](../web-javascript/Web-JavaScript-Reference--e79955d7b9.md)
- Related glossary terms:
  - [function](Glossary-Function--85371a7081.md)
  - [object](Glossary-Object--3d53027861.md)
  - [property](https://developer.mozilla.org/en-US/docs/Glossary/property)
  - [static method](https://developer.mozilla.org/en-US/docs/Glossary/static%20method)
