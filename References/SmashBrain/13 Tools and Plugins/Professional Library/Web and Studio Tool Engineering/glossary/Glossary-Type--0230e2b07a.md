---
title: MDN — Type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 94db3eab51bf5d5af9c7f16c0350e2dc094f353af0fe0ed16bceb1ed74b004ca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — Type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [Value](Glossary-Value--1cf2e1a010.md) · [JavaScript data types and data structures](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Inheritance and the prototype chain](../web-javascript/Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) · [typeof](../web-javascript/Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Type** is a characteristic of a [value](Glossary-Value--1cf2e1a010.md) affecting what kind of data it can store, and the structure that the data will adhere to. For example, a [boolean](https://developer.mozilla.org/en-US/docs/Glossary/boolean) [Data Type](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md) can hold only a `true` or `false` value at any given time, whereas a [string](https://developer.mozilla.org/en-US/docs/Glossary/string) has the ability to hold a string or a sequence of characters, a [number](https://developer.mozilla.org/en-US/docs/Glossary/number) can hold numerical values of any kind, and so on.

A value's data type also affects the operations that are valid on that value. For example, a value of type number can be multiplied by another number, but not by a string - even if that string contains _only_ a number, such as the string "2".

Types also provides us with useful knowledge about the comparison between different values. Comparison between structured types is not always an easy assumption, as even if the previous data structure is the same, there could be inherited structures inside of the [Prototype Chain](../web-javascript/Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md).

If you are unsure of the type of a value, you can use the [`typeof`](../web-javascript/Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md) operator.

## See also

- [Data type](https://en.wikipedia.org/wiki/Data_type) on Wikipedia
- [JavaScript data types](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
- Related glossary terms:
  - [JavaScript](Glossary-JavaScript--f7bd363848.md)
  - [string](https://developer.mozilla.org/en-US/docs/Glossary/string)
  - [number](https://developer.mozilla.org/en-US/docs/Glossary/number)
  - [bigint](https://developer.mozilla.org/en-US/docs/Glossary/bigint)
  - [boolean](https://developer.mozilla.org/en-US/docs/Glossary/boolean)
  - [null](https://developer.mozilla.org/en-US/docs/Glossary/null)
  - [undefined](https://developer.mozilla.org/en-US/docs/Glossary/undefined)
  - [symbol](https://developer.mozilla.org/en-US/docs/Glossary/symbol)
