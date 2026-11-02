---
title: 'MDN — SyntaxError: property name __proto__ appears more than once in object
  literal'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Duplicate_proto
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 052377742e482a93655fcb0a5c4d33ad65c2ad89ad0e17e49563df7df907771c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — SyntaxError: property name __proto__ appears more than once in object literal

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) · [Object initializer](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Duplicate_proto) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/duplicate_proto/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/duplicate_proto/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "property name \_\_proto\_\_ appears more than once in object literal" occurs when an [object literal](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md) contains multiple occurrences of the `__proto__` field, which is used to [set the prototype of this new object](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md).

## Message

```plain
SyntaxError: Duplicate __proto__ fields are not allowed in object literals (V8-based)
SyntaxError: property name __proto__ appears more than once in object literal (Firefox)
SyntaxError: Attempted to redefine __proto__ property. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

The `__proto__` key, unlike other property keys, is a special syntax in an object literal. It is used to set the prototype of the object being created and is not allowed to appear more than once in an object literal. Note that this restriction only applies to the `__proto__` prototype setter syntax: if it actually has the effect of creating a property called `__proto__`, then it can appear multiple times. See [prototype setter](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md) for the exact syntax restrictions.

Worth noting that the `__proto__` key in object literals is a special syntax and is not deprecated, unlike the [`Object.prototype.__proto__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/proto) accessor property.

## Examples

### Invalid cases

```js example-bad
const obj = { __proto__: {}, __proto__: { a: 1 } };
```

### Valid cases

```js example-good
// Only setting the prototype once
const obj = { __proto__: { a: 1 } };

// These syntaxes all create a property called "__proto__" and can coexist
// They would overwrite each other and the last one is actually used
const __proto__ = null;
const obj2 = {
  ["__proto__"]: {},
  __proto__,
  __proto__() {},
  get __proto__() {
    return 1;
  },
};
```

## See also

- [Object initializer](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md)
- [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md)
