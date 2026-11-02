---
title: MDN — Interface
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Interface
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d9f98ed43686fe4e045f891cf8ddaeeebe070bb6cac903d2fa4579268b17236e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — Interface

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [API](Glossary-API--8158c5fcfb.md) · [Method](Glossary-Method--98e0a4bee4.md) · [TypeScript](Glossary-TypeScript--d6c6c8c736.md) · [HTMLButtonElement](../web-api/Web-API-HTMLButtonElement--784a9da456.md) · [Using classes](../web-javascript/Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md) · [Classes](../web-javascript/Web-JavaScript-Reference-Classes--c65d330ac0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Interface) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/interface/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/interface/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In [object-oriented programming](https://developer.mozilla.org/en-US/docs/Glossary/OOP), an **interface** describes the set of [properties](https://developer.mozilla.org/en-US/docs/Glossary/property) and [methods](Glossary-Method--98e0a4bee4.md) that an object exposes. An object that implements an interface can be handled correctly when passed to functions or constructs designed to interoperate with such interfaces. Usually, an interface is treated as a _contract_: other than the behavior of these properties and methods, objects implementing the same interface may not be related in any way at runtime.

The JavaScript language itself defines some interfaces, such as [iterable](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), [thenable](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), and [disposable](../web-javascript/Web-JavaScript-Reference-Global_Objects-Symbol-dispose--64650b04b0.md), which interoperate with language constructs such as [spreading](../web-javascript/Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md), [`await`](../web-javascript/Web-JavaScript-Reference-Operators-await--a592a78f72.md), and [`using`](../web-javascript/Web-JavaScript-Reference-Statements-using--cd04f8c211.md). Due to the lack of compilation or static type checking, these contracts are not embodied by any language constructs, so MDN also refers to them as "protocols".

In [TypeScript](Glossary-TypeScript--d6c6c8c736.md), the [`interface` declaration](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#interfaces) creates interfaces whose implementation can be enforced at compile-time.

In web standards terminology ([WebIDL](https://developer.mozilla.org/en-US/docs/Glossary/WebIDL) in particular), an interface describes the shape of objects provided by Web [APIs](Glossary-API--8158c5fcfb.md). Unlike the OOP sense, interfaces in WebIDL are actually embodied in the form of a constructor function and a prototype object. For example, the `HTMLButtonElement` interface is exposed as the [HTMLButtonElement](../web-api/Web-API-HTMLButtonElement--784a9da456.md) constructor and the `HTMLButtonElement.prototype` object (which all instances inherit from). This makes WebIDL interfaces behave more similarly to JavaScript [classes](../web-javascript/Web-JavaScript-Reference-Classes--c65d330ac0.md). An interface can inherit from other interfaces, and can include members from [mixins](https://developer.mozilla.org/en-US/docs/Glossary/Mixin).

## See also

- [Using classes](../web-javascript/Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md)
- [WebIDL](https://developer.mozilla.org/en-US/docs/Glossary/WebIDL)
- [Mixin](https://developer.mozilla.org/en-US/docs/Glossary/Mixin)
- [Information contained in a WebIDL file](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Howto/Write_an_api_reference/Information_contained_in_a_WebIDL_file)
- [Interface (object-oriented programming)](https://en.wikipedia.org/wiki/Interface_(object-oriented_programming)) on Wikipedia
- [WebIDL](https://webidl.spec.whatwg.org/) specification
