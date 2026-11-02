---
title: MDN — Immutable
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Immutable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b552b6c3c68310f838c8192d9ef71f6515b7edeec2207aac13d7d3193da5caf3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — Immutable

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [Object](Glossary-Object--3d53027861.md) · [Primitive](Glossary-Primitive--bafe050827.md) · [Object.freeze()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-freeze--5b056f5db9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Immutable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/immutable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/immutable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An **immutable** value is one whose content cannot be changed without creating an entirely new value, in comparison with [mutable values](https://developer.mozilla.org/en-US/docs/Glossary/mutable).

In [JavaScript](Glossary-JavaScript--f7bd363848.md), [primitive values](Glossary-Primitive--bafe050827.md) are immutable — once a primitive value is created, it cannot be changed, although the variable that holds it may be reassigned another value.
By contrast, [objects](Glossary-Object--3d53027861.md) and [arrays](https://developer.mozilla.org/en-US/docs/Glossary/Array) are mutable by default — their properties and elements can be changed without reassigning a new value.

It can be beneficial to use immutable objects for several reasons:

- To improve performance (no planning for the object's future changes)
- To reduce memory use (make [object references](https://developer.mozilla.org/en-US/docs/Glossary/object%20reference) instead of cloning the whole object)
- Thread-safety (multiple threads can reference the same object without interfering with one other)
- Lower developer mental burden (the object's state won't change and its behavior is always consistent)

Note that you can easily prove mutability: an object is mutable as long as it offers one way to change its properties. On the other hand, _immutability_ is hard to prove if there are no language semantics to secure it — it is a matter of developer contract. For example, [Object.freeze()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-freeze--5b056f5db9.md) is a language-level method to make an object immutable in JavaScript.

## See also

- [Immutable object](https://en.wikipedia.org/wiki/Immutable_object) on Wikipedia
- Related glossary terms:
  - [Mutable](https://developer.mozilla.org/en-US/docs/Glossary/Mutable)
