---
title: 'MDN — TypeError: can''t delete non-configurable array element'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Non_configurable_array_element
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9e8c8019cfdc98f2f3293dc06e93c47d1dfcee671757a312394e3fa8f8db257
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 260
---

# MDN — TypeError: can't delete non-configurable array element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Grammar and types](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) · [Array: length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) · [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) · [Object.seal()](Web-JavaScript-Reference-Global_Objects-Object-seal--636e355095.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Non_configurable_array_element) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/non_configurable_array_element/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/non_configurable_array_element/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "can't delete non-configurable array element" occurs when it
was attempted to [shorten the length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md)
of an array, but one of the array's elements is [non-configurable](Web-JavaScript-Guide-Data_structures--9be14f31a3.md).

## Message

```plain
TypeError: Cannot delete property '1' of [object Array] (V8-based)
TypeError: can't delete non-configurable array element (Firefox)
TypeError: Unable to delete property. (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

## What went wrong?

It was attempted to [shorten the length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md)
of an array, but one of the array's elements is [non-configurable](Web-JavaScript-Guide-Data_structures--9be14f31a3.md).
When shortening an array, the elements beyond the new array length will be deleted,
which failed in this situation.

The `configurable` attribute controls whether the property can be deleted
from the object and whether its attributes (other than `writable`) can be
changed.

Usually, properties in an object created by an [array initializer](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) are configurable. However, for example, when using [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md), the property isn't configurable by default.

## Examples

### Non-configurable properties created by Object.defineProperty

The [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) creates non-configurable properties by
default if you haven't specified them as configurable.

```js example-bad
"use strict";
const arr = [];
Object.defineProperty(arr, 0, { value: 0 });
Object.defineProperty(arr, 1, { value: "1" });

arr.length = 1;
// TypeError: can't delete non-configurable array element
```

You will need to set the elements as configurable, if you intend to shorten the array.

```js example-good
"use strict";
const arr = [];
Object.defineProperty(arr, 0, { value: 0, configurable: true });
Object.defineProperty(arr, 1, { value: "1", configurable: true });

arr.length = 1;
```

### Sealed Arrays

The [Object.seal()](Web-JavaScript-Reference-Global_Objects-Object-seal--636e355095.md) function marks all existing elements as
non-configurable.

```js example-bad
"use strict";
const arr = [1, 2, 3];
Object.seal(arr);

arr.length = 1;
// TypeError: can't delete non-configurable array element
```

You either need to remove the [Object.seal()](Web-JavaScript-Reference-Global_Objects-Object-seal--636e355095.md) call, or make a copy of it.
In case of a copy, shortening the copy of the array does not modify the original array
length.

```js example-good
"use strict";
const arr = [1, 2, 3];
Object.seal(arr);

// Copy the initial array to shorten the copy
const copy = Array.from(arr);
copy.length = 1;
// arr.length === 3
```

## See also

- [\[\[Configurable\]\]](Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
- [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md)
- [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md)
- [Object.seal()](Web-JavaScript-Reference-Global_Objects-Object-seal--636e355095.md)
