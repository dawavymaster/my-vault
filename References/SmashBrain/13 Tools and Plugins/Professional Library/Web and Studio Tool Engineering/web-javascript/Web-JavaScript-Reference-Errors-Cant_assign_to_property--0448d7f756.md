---
title: 'MDN — TypeError: can''t assign to property "x" on "y": not an object'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_assign_to_property
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d37e6b3d9c75c7c02432d498f065356cac7721a138ac7d8fb64511e99a9ad9f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — TypeError: can't assign to property "x" on "y": not an object

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Primitive](../glossary/Glossary-Primitive--bafe050827.md) · [Property (JavaScript)](../glossary/Glossary-Property-JavaScript--98e2748d31.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_assign_to_property) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_assign_to_property/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_assign_to_property/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript strict mode exception "can't assign to property" occurs when attempting
to create a property on [primitive](../glossary/Glossary-Primitive--bafe050827.md) value
such as a [symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md), a [string](https://developer.mozilla.org/en-US/docs/Glossary/String), a [number](https://developer.mozilla.org/en-US/docs/Glossary/Number) or a [boolean](https://developer.mozilla.org/en-US/docs/Glossary/Boolean). [Primitive](../glossary/Glossary-Primitive--bafe050827.md) values cannot hold any [property](../glossary/Glossary-Property-JavaScript--98e2748d31.md).

## Message

```plain
TypeError: Cannot create property 'x' on number '1' (V8-based)
TypeError: can't assign to property "x" on 1: not an object (Firefox)
TypeError: Attempted to assign to readonly property. (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

## What went wrong?

In [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md), a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is raised when attempting to
create a property on [primitive](../glossary/Glossary-Primitive--bafe050827.md) value such
as a [symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md), a [string](https://developer.mozilla.org/en-US/docs/Glossary/String), a [number](https://developer.mozilla.org/en-US/docs/Glossary/Number) or a [boolean](https://developer.mozilla.org/en-US/docs/Glossary/Boolean). [Primitive](../glossary/Glossary-Primitive--bafe050827.md) values cannot hold any [property](../glossary/Glossary-Property-JavaScript--98e2748d31.md).

The problem might be that an unexpected value is flowing at an unexpected place, or
that an object variant of a [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) or a [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) is expected.

## Examples

### Invalid cases

```js example-bad
"use strict";

const foo = "my string";
// The following line does nothing if not in strict mode.
foo.bar = {}; // TypeError: can't assign to property "bar" on "my string": not an object
```

### Fixing the issue

Either fix the code to prevent the [primitive](../glossary/Glossary-Primitive--bafe050827.md) from being used in such places, or fix the issue by creating the object equivalent [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md).

```js example-good
"use strict";

const foo = new String("my string");
foo.bar = {};
```

## See also

- [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)
- [primitive](../glossary/Glossary-Primitive--bafe050827.md)
