---
title: 'MDN — SyntaxError: applying the ''delete'' operator to an unqualified name
  is deprecated'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Delete_in_strict_mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7df9bcc4621971d0745178932077792648cb272e225193b28bfbfecdb0abf01
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — SyntaxError: applying the 'delete' operator to an unqualified name is deprecated

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Memory management](Web-JavaScript-Guide-Memory_management--5a65ce8083.md) · [TypeError: property "x" is non-configurable and can't be deleted](Web-JavaScript-Reference-Errors-Cant_delete--1ad11b321c.md) · [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md) · [null](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) · [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Delete_in_strict_mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/delete_in_strict_mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/delete_in_strict_mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)-only exception "applying the 'delete' operator to an unqualified name is deprecated" occurs when variables are attempted to be deleted using the [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md) operator.

## Message

```plain
SyntaxError: Delete of an unqualified identifier in strict mode. (V8-based)
SyntaxError: applying the 'delete' operator to an unqualified name is deprecated (Firefox)
SyntaxError: Cannot delete unqualified property 'a' in strict mode. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError) in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md) only.

## What went wrong?

Normal variables in JavaScript can't be deleted using the [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md) operator. In strict mode, an attempt to delete a variable will throw an error and is not allowed.

The `delete` operator can only delete properties on an object. Object properties are "qualified" if they are configurable.

Unlike what common belief suggests, the `delete` operator has **nothing** to do with directly freeing memory. Memory management is done indirectly via breaking references, see the [memory management](Web-JavaScript-Guide-Memory_management--5a65ce8083.md) page and the [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md) operator page for more details.

This error only happens in [strict mode code](Web-JavaScript-Reference-Strict_mode--99e968080d.md). In non-strict code, the operation just returns `false`.

## Examples

### Freeing the contents of a variable

Attempting to delete a plain variable throws an error in strict mode:

```js-nolint example-bad
"use strict";

var x;

// …

delete x;

// SyntaxError: applying the 'delete' operator to an unqualified name
// is deprecated
```

To free the contents of a variable, you can set it to [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md):

```js example-good
"use strict";

var x;

// …

x = null;

// x can be garbage collected
```

## See also

- [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md)
- [Memory management](Web-JavaScript-Guide-Memory_management--5a65ce8083.md)
- [TypeError: property "x" is non-configurable and can't be deleted](Web-JavaScript-Reference-Errors-Cant_delete--1ad11b321c.md)
