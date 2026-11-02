---
title: 'MDN — SyntaxError: use of super property/member accesses only valid within
  methods or eval code within methods'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Bad_super_prop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c04301a3a78b2a339fe5bfa5bed6a5be96c3455853d99df2812db24775e866ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — SyntaxError: use of super property/member accesses only valid within methods or eval code within methods

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) · [Public class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md) · [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) · [Method definitions](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md) · [Object initializer](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md) · [super](Web-JavaScript-Reference-Operators-super--6affcd72ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Bad_super_prop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/bad_super_prop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/bad_super_prop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "use of super property/member accesses only valid within methods or eval code within methods" occurs when the [super.x](Web-JavaScript-Reference-Operators-super--6affcd72ae.md) or `super[x]` syntax is used outside of a [method](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md).

## Message

```plain
SyntaxError: 'super' keyword unexpected here (V8-based)
SyntaxError: use of super property accesses only valid within methods or eval code within methods (Firefox)
SyntaxError: super is not valid in this context. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

The `super.x` syntax is used to access properties on the prototype of the current object. It can be used in methods of both [object literals](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md) and [classes](Web-JavaScript-Reference-Classes--c65d330ac0.md), [field initializers](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md), and [static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md), but not in other contexts.

## Examples

### Invalid cases

You can't use `super.x` outside of a method in an object:

```js example-bad
const obj = {
  __proto__: { x: 1 },
  x: super.x, // SyntaxError: use of super property accesses only valid within methods or eval code within methods
};
```

You can't use `super.x` in a function, even if that function has the effect of being a method:

```js example-bad
function getX() {
  return super.x; // SyntaxError: use of super property accesses only valid within methods or eval code within methods
}

const obj = {
  getX,
  getX2: function () {
    return super.x; // SyntaxError: use of super property accesses only valid within methods or eval code within methods
  },
};

class Derived extends Base {
  getX = () => super.x;
}
```

### Valid cases

You can use `super.x` in a method:

```js example-good
class Base {
  x = 1;
}

class Derived extends Base {
  getX() {
    return super.x;
  }
}
```

You can use `super.x` in a field initializer:

```js example-good
class Derived extends Base {
  x = super.x;
}
```

You can use `super.x` in object methods too:

```js example-good
const obj = {
  __proto__: { x: 1 },
  getX() {
    return super.x;
  },
};
```

## See also

- [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md)
- [super](Web-JavaScript-Reference-Operators-super--6affcd72ae.md)
