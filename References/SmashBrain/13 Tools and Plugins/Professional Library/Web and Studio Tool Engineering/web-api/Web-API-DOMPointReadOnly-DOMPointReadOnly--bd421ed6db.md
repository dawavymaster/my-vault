---
title: 'MDN — DOMPointReadOnly: DOMPointReadOnly() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/DOMPointReadOnly
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64a38e276f78203da5aa4fbd7cafd94a472479ac8e55a6ee0d39bd801edbee65
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — DOMPointReadOnly: DOMPointReadOnly() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/DOMPointReadOnly) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompointreadonly/dompointreadonly/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompointreadonly/dompointreadonly/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.DOMPointReadOnly.DOMPointReadOnly`

## Reference text

*[worker availability: see upstream page]*

The **`DOMPointReadOnly()`**
constructor returns a new [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) object representing a point
in 2D or 3D space, optionally with perspective, whose values cannot be altered by
script code.

## Syntax

```js-nolint
new DOMPointReadOnly()
new DOMPointReadOnly(x)
new DOMPointReadOnly(x, y)
new DOMPointReadOnly(x, y, z)
new DOMPointReadOnly(x, y, z, w)
```

### Parameters

- `x` *[optional]*
  - : The value of the horizontal coordinate, x, as a floating point number. The default
    value is 0.
- `y` *[optional]*
  - : The value of the vertical coordinate, y, as a floating point number. The default
    value is 0.
- `z` *[optional]*
  - : The value of the depth coordinate, z, as a floating point number. The default value
    is 0.
- `w` *[optional]*
  - : The value of the perspective, w, as a floating point number. The default is 1.

> [!NOTE]
> Each of these values is what's called an _unrestricted_
> number. In addition to any finite floating-point value, you may use special values
> such as ±[Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) and [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md).

### Return value

A new [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) object representing the specified location in
space.

## Examples

The following code demonstrates creating both 2D and 3D points.

```js
const point2D = new DOMPointReadOnly(50, 25);
const point3D = new DOMPointReadOnly(50, 0, 10);
const perspectivePoint3D = new DOMPointReadOnly(50, 50, 25, 0.5);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/DOMPointReadOnly)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadOnly/DOMPointReadOnly)
