---
title: 'MDN — TypeError: "x" is (not) "y"'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Unexpected_type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a52d2e7130ba8416f778932f24bafbcb40520d350a8252e8719daa0b9ab62c73
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
---

# MDN — TypeError: "x" is (not) "y"

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [Object.create()](Web-JavaScript-Reference-Global_Objects-Object-create--a1ec9877f8.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [null](Web-JavaScript-Reference-Operators-null--50da0e10c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Unexpected_type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/unexpected_type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/unexpected_type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "_x_ is (not) _y_" occurs when there was an
unexpected type. Oftentimes, unexpected [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) or [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md)
values.

## Message

```plain
TypeError: Cannot read properties of undefined (reading 'x') (V8-based)
TypeError: "x" is undefined (Firefox)
TypeError: "undefined" is not an object (Firefox)
TypeError: undefined is not an object (evaluating 'obj.x') (Safari)

TypeError: "x" is not a symbol (V8-based & Firefox)
TypeError: Symbol.keyFor requires that the first argument be a symbol (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

## What went wrong?

There was an unexpected type. This occurs oftentimes with [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) or
[`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) values.

Also, certain methods, such as [Object.create()](Web-JavaScript-Reference-Global_Objects-Object-create--a1ec9877f8.md) or
[Symbol.keyFor()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/keyFor), require a specific type, that must be provided.

## Examples

### Invalid cases

You cannot invoke a method on an `undefined` or `null` variable.

```js example-bad
const foo = undefined;
foo.substring(1); // TypeError: foo is undefined

const foo2 = null;
foo2.substring(1); // TypeError: foo2 is null
```

Certain methods might require a specific type.

```js example-bad
const foo = {};
Symbol.keyFor(foo); // TypeError: foo is not a symbol

const foo2 = "bar";
Object.create(foo2); // TypeError: "foo2" is not an object or null
```

### Fixing the issue

To fix null pointer to `undefined` or `null` values, you can test if the value is `undefined` or `null` first.

```js example-good
if (foo !== undefined && foo !== null) {
  // Now we know that foo is defined, we are good to go.
}
```

Or, if you are confident that `foo` will not be another [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) value like `""` or `0`, or if filtering those cases out is not an issue, you can simply test for its truthiness.

```js example-good
if (foo) {
  // Now we know that foo is truthy, it will necessarily not be null/undefined.
}
```

## See also

- [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)
- [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md)
