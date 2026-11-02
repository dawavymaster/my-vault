---
title: 'MDN — TypeError: property "x" is non-configurable and can''t be deleted'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_delete
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d52c49c28fe7cf4ca5b60bfaadb5f4a151a9e5547eb720224946faa8ab14c7c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — TypeError: property "x" is non-configurable and can't be deleted

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) · [Object.freeze()](Web-JavaScript-Reference-Global_Objects-Object-freeze--5b056f5db9.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md) · [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_delete) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_delete/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_delete/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "property is non-configurable and can't be deleted" occurs
when it was attempted to delete a property, but that property is [non-configurable](Web-JavaScript-Guide-Data_structures--9be14f31a3.md).

## Message

```plain
TypeError: Cannot delete property 'x' of #<Object> (V8-based)
TypeError: property "x" is non-configurable and can't be deleted (Firefox)
TypeError: Unable to delete property. (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) in strict mode only.

## What went wrong?

It was attempted to delete a property, but that property is [non-configurable](Web-JavaScript-Guide-Data_structures--9be14f31a3.md). The
`configurable` attribute controls whether the property can be deleted from
the object and whether its attributes (other than `writable`) can be changed.

This error happens only in [strict mode code](Web-JavaScript-Reference-Strict_mode--99e968080d.md). In
non-strict code, the operation returns `false`.

## Examples

### Attempting to delete non-configurable properties

Non-configurable properties are not super common, but they can be created using
[Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) or [Object.freeze()](Web-JavaScript-Reference-Global_Objects-Object-freeze--5b056f5db9.md).

```js example-bad
"use strict";
const obj = Object.freeze({ name: "Elsa", score: 157 });
delete obj.score; // TypeError
```

```js example-bad
"use strict";
const obj = {};
Object.defineProperty(obj, "foo", { value: 2, configurable: false });
delete obj.foo; // TypeError
```

```js example-bad
"use strict";
const frozenArray = Object.freeze([0, 1, 2]);
frozenArray.pop(); // TypeError
```

There are also a few non-configurable properties built into JavaScript. Maybe you tried
to delete a mathematical constant.

```js example-bad
"use strict";
delete Math.PI; // TypeError
```

## See also

- [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md)
- [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md)
- [Object.freeze()](Web-JavaScript-Reference-Global_Objects-Object-freeze--5b056f5db9.md)
