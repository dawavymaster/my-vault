---
title: 'MDN — TypeError: can''t set prototype: it would cause a prototype chain cycle'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cyclic_prototype
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1efc56f40c71f24a960338c0e147e8576d01ec65b70bc55f3c8b2fffb69555d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — TypeError: can't set prototype: it would cause a prototype chain cycle

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Object prototypes](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--c428a368e6.md) · [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cyclic_prototype) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cyclic_prototype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cyclic_prototype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "TypeError: can't set prototype: it would cause a prototype chain cycle" occurs when an object's prototype is set to an object such that the [prototype chain](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--c428a368e6.md) becomes circular (`a` and `b` both have each other in their prototype chains).

## Message

```plain
TypeError: Cyclic __proto__ value (V8-based)
TypeError: can't set prototype: it would cause a prototype chain cycle (Firefox)
TypeError: cyclic __proto__ value (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

## What went wrong?

A loop, also called a cycle, was introduced in a prototype chain. That means that when walking this prototype chain, the same place would be accessed over and over again, instead of eventually reaching `null`.

This error is thrown at the time of setting the prototype. In an operation like `Object.setPrototypeOf(a, b)`, if `a` already exists in the prototype chain of `b`, this error will be thrown.

## Examples

```js example-bad
const a = {};
Object.setPrototypeOf(a, a);
// TypeError: can't set prototype: it would cause a prototype chain cycle
```

```js example-bad
const a = {};
const b = {};
const c = {};
Object.setPrototypeOf(a, b);
Object.setPrototypeOf(b, c);
Object.setPrototypeOf(c, a);
// TypeError: can't set prototype: it would cause a prototype chain cycle
```

## See also

- [Object Prototypes](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects-Obje--c428a368e6.md)
- [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md)
