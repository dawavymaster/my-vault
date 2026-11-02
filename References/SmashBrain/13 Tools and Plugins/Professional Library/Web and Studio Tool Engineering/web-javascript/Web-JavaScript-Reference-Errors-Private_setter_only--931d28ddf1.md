---
title: 'MDN — TypeError: getting private setter-only property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Private_setter_only
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dff61d5b0ddc73f434c5ef4ff928cbb24100a83a64cb07bf5d85b7fd90c2ca22
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — TypeError: getting private setter-only property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [set](Web-JavaScript-Reference-Functions-set--6ec7912b06.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Private_setter_only) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/private_setter_only/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/private_setter_only/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "getting private setter-only property" occurs when reading the value of a [private element](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) for which only a [setter](Web-JavaScript-Reference-Functions-set--6ec7912b06.md) is defined.

## Message

```plain
TypeError: '#x' was defined without a getter (V8-based)
TypeError: getting private setter-only property (Firefox)
TypeError: Trying to access an undefined private getter (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

## What went wrong?

There is an attempt to get the value of a private element for which only a [setter](Web-JavaScript-Reference-Functions-set--6ec7912b06.md) is specified. Unlike normal objects, where an undefined getter just means the property would always return undefined, for private elements, this is an error.

## Examples

### Private element with no getter

Here, `#name` has no getter, so trying to read it using `this.#name` will throw an error.

```js example-bad
class Person {
  set #name(value) {}

  get name() {
    return this.#name;
  }
}

const person = new Person();
console.log(person.name);
```

It's not usual for a private element to have a setter without a getter. Either add a getter or refactor your program so the setter can be removed too.

## See also

- [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md)
- [`set`](Web-JavaScript-Reference-Functions-set--6ec7912b06.md)
