---
title: MDN — Primitive
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Primitive
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b0ac9a914328848ce0f3e21fc0ec7f4b2d071c91b67589296ad1c2d5e09a91bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — Primitive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [Method](Glossary-Method--98e0a4bee4.md) · [Object](Glossary-Object--3d53027861.md) · [Property (JavaScript)](Glossary-Property-JavaScript--98e2748d31.md) · [JavaScript data types and data structures](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Primitive) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/primitive/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/primitive/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In [JavaScript](Glossary-JavaScript--f7bd363848.md), a **primitive** (primitive value, primitive data type) is data that is not an [object](Glossary-Object--3d53027861.md) and has no [methods](Glossary-Method--98e0a4bee4.md) or [properties](Glossary-Property-JavaScript--98e2748d31.md). There are 7 primitive data types:

- [string](https://developer.mozilla.org/en-US/docs/Glossary/string)
- [number](https://developer.mozilla.org/en-US/docs/Glossary/number)
- [bigint](https://developer.mozilla.org/en-US/docs/Glossary/bigint)
- [boolean](https://developer.mozilla.org/en-US/docs/Glossary/boolean)
- [undefined](https://developer.mozilla.org/en-US/docs/Glossary/undefined)
- [symbol](../web-javascript/Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)
- [null](https://developer.mozilla.org/en-US/docs/Glossary/null)

Most of the time, a primitive value is represented directly at the lowest level of the language implementation.

All primitives are _immutable_; that is, they cannot be altered. It is important not to confuse a primitive itself with a variable assigned a primitive value. The variable may be reassigned to a new value, but the existing value cannot be changed in the ways that objects, arrays, and functions can be altered. The language does not offer utilities to mutate primitive values.

Primitives have no methods but still behave as if they do. When properties are accessed on primitives, JavaScript _auto-boxes_ the value into a wrapper object and accesses the property on that object instead. For example, `"foo".includes("f")` implicitly creates a [`String`](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) wrapper object and calls `String.prototype.includes()` on that object. This auto-boxing behavior is not observable in JavaScript code but is a good mental model of various behaviors — for example, why "mutating" primitives does not work (because `str.foo = 1` is not assigning to the property `foo` of `str` itself, but to an ephemeral wrapper object).

## See also

- [JavaScript data types](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
- [Primitive data type](https://en.wikipedia.org/wiki/Primitive_data_type) (Wikipedia)
- Related glossary terms:
  - [JavaScript](Glossary-JavaScript--f7bd363848.md)
  - [string](https://developer.mozilla.org/en-US/docs/Glossary/string)
  - [number](https://developer.mozilla.org/en-US/docs/Glossary/number)
  - [bigint](https://developer.mozilla.org/en-US/docs/Glossary/bigint)
  - [boolean](https://developer.mozilla.org/en-US/docs/Glossary/boolean)
  - [null](https://developer.mozilla.org/en-US/docs/Glossary/null)
  - [undefined](https://developer.mozilla.org/en-US/docs/Glossary/undefined)
  - [symbol](../web-javascript/Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)
